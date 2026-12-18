#!/usr/bin/env python3
"""Learn from every session: turn the user's corrections into lessons with a confidence score, recall the best ones.

A user who says "never use offset pagination here" or "always run the linter first" should not have to say it in
the next session. At session end (Stop hook) this reads the session transcript, keeps the user's own correction
sentences, and stores each as a lesson. A lesson seen in more sessions gains confidence; one never seen again fades
out. At session start it prints the few lessons that clear the confidence bar, ranked by fit with this project and
its stack, inside a small character budget, so recall costs a few hundred tokens, not a transcript.

  session_learn.py capture        Stop hook: hook JSON on stdin (transcript_path, session_id, cwd)
  session_learn.py inject         SessionStart hook: print the lessons for this folder
  session_learn.py list           every lesson with its confidence
  session_learn.py add "TEXT"     add a lesson by hand (starts trusted)
  session_learn.py promote N      trust lesson N fully;  session_learn.py forget N   delete lesson N
  session_learn.py --selftest

Store: ~/.one-for-all/lessons.json (local, never uploaded). Lessons holding anything secret-shaped are dropped.
Tuning: OFA_LESSONS_MIN (0.7), OFA_LESSONS_MAX (6), OFA_LESSONS_CHARS (1200), OFA_RETENTION_DAYS (90). Stdlib only.
"""
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
CUE = re.compile(r"\b(?:always|never|don't|do not|dont|stop|avoid|prefer|instead of|make sure|remember to|from now on|"
                 r"please use|must|should not|shouldn't|no more)\b", re.I)
SECRET = re.compile(r"sk-ant-|sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_|AKIA[0-9A-Z]{12,}|xox[abprs]-|"
                    r"AIza[0-9A-Za-z_-]{20,}|PRIVATE KEY|password\s*[:=]|token\s*[:=]", re.I)
STACK_MARKERS = {"package.json": "node", "next.config.js": "next", "next.config.mjs": "next", "next.config.ts": "next",
                 "pyproject.toml": "python", "requirements.txt": "python", "go.mod": "go", "Cargo.toml": "rust",
                 "composer.json": "php", "Gemfile": "ruby", "pom.xml": "java", "build.gradle": "java",
                 "build.gradle.kts": "kotlin", "Package.swift": "swift", "pubspec.yaml": "dart",
                 "dbt_project.yml": "dbt", "wp-config.php": "wordpress"}
# A rule the user repeats in three separate sessions clears the default 0.7 recall bar (0.35, 0.55, 0.75).
NEW, STEP, CAP, TRUSTED = 0.35, 0.2, 0.95, 0.8


def store():
    return Path(os.environ.get("HOME") or Path.home()) / ".one-for-all" / "lessons.json"


def load():
    try:
        return json.loads(store().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []


def save(items):
    store().parent.mkdir(parents=True, exist_ok=True)
    tmp = store().with_suffix(".tmp")
    tmp.write_text(json.dumps(items, indent=1, ensure_ascii=False), encoding="utf-8")
    tmp.replace(store())


def stacks(folder):
    f = Path(folder)
    found = {s for m, s in STACK_MARKERS.items() if (f / m).exists()}
    if any(f.glob("*.tf")):
        found.add("terraform")
    return sorted(found)


def key(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return " ".join(w for w in words if len(w) > 2)[:120]


def user_texts(transcript):
    """The user's own typed messages; tool results, command wrappers and long pastes are not corrections."""
    out = []
    try:
        lines = Path(transcript).read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return out
    for line in lines:
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        msg = ev.get("message") if isinstance(ev, dict) else None
        if ev.get("type") != "user" or not isinstance(msg, dict) or msg.get("role") != "user":
            continue
        content = msg.get("content")
        parts = [content] if isinstance(content, str) else [
            c.get("text", "") for c in content or [] if isinstance(c, dict) and c.get("type") == "text"]
        for t in parts:
            t = t.strip()
            if t and not t.startswith("<") and len(t) <= 2000:
                out.append(t)
    return out


def lessons_in(text):
    for sent in re.split(r"(?<=[.!?])\s+|\n+", text):
        s = sent.strip(" -*\t")
        if 12 <= len(s) <= 220 and CUE.search(s) and not SECRET.search(s) and not s.endswith("?"):
            yield s


def capture(_args):
    try:
        hook = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        hook = {}
    transcript, session = hook.get("transcript_path"), hook.get("session_id") or time.strftime("%Y%m%d%H%M%S")
    folder = hook.get("cwd") or os.getcwd()
    if not transcript:
        return 0
    items, now = load(), time.strftime("%Y-%m-%d")
    by_key = {i["key"]: i for i in items}
    for text in user_texts(transcript):
        for s in lessons_in(text):
            k = key(s)
            if not k:
                continue
            i = by_key.get(k)
            if i is None:
                i = {"key": k, "text": s, "confidence": NEW, "sessions": [], "projects": [], "stacks": [],
                     "first": now, "source": "auto"}
                items.append(i)
                by_key[k] = i
            if session not in i["sessions"]:
                if i["sessions"]:  # the same correction in another session is real evidence
                    i["confidence"] = round(min(CAP, i["confidence"] + STEP), 2)
                i["sessions"] = (i["sessions"] + [session])[-20:]
            i["projects"] = sorted(set(i["projects"]) | {str(folder)})[-10:]
            i["stacks"] = sorted(set(i["stacks"]) | set(stacks(folder)))
            i["last"] = now
    days = float(os.environ.get("OFA_RETENTION_DAYS", "90"))
    cutoff = time.strftime("%Y-%m-%d", time.localtime(time.time() - days * 86400))
    items = [i for i in items if i["confidence"] >= TRUSTED or i.get("last", now) >= cutoff]
    save(items)
    return 0


def ranked(folder):
    floor = float(os.environ.get("OFA_LESSONS_MIN", "0.7"))
    here, st = str(folder), set(stacks(folder))
    scored = []
    for i in load():
        if i["confidence"] < floor:
            continue
        score = i["confidence"] + (0.1 if here in i.get("projects", []) else 0) + (0.1 if st & set(i.get("stacks", []))
                                                                                    else 0)
        scored.append((score, i))
    return [i for _, i in sorted(scored, key=lambda x: -x[0])]


def inject(_args):
    top = ranked(os.getcwd())[:int(os.environ.get("OFA_LESSONS_MAX", "6"))]
    if not top:
        return 0
    budget = int(os.environ.get("OFA_LESSONS_CHARS", "1200"))
    out = ["[OFA] Lessons from your earlier sessions (follow them unless the user says otherwise):"]
    for i in top:
        line = f"- {i['text']}"
        if sum(len(x) + 1 for x in out) + len(line) > budget:
            break
        out.append(line)
    print("\n".join(out))
    return 0


def show(_args):
    items = load()
    if not items:
        print("no lessons yet; they are learned from your corrections at the end of each session")
    for n, i in enumerate(items, 1):
        print(f"{n:>3}. [{i['confidence']:.2f}] {i['text']}  ({len(i.get('sessions', []))} session(s), "
              f"{', '.join(i.get('stacks', [])) or 'any stack'})")
    return 0


def pick(args):
    items = load()
    try:
        n = int(args[0])
        assert 1 <= n <= len(items)
    except (IndexError, ValueError, AssertionError):
        raise SystemExit("error: give the lesson number from `session_learn.py list`")
    return items, n - 1


def add(args):
    text = " ".join(args).strip()
    if not text or SECRET.search(text):
        raise SystemExit("error: give the lesson text (and nothing secret)")
    items = load()
    items.append({"key": key(text), "text": text, "confidence": 0.9, "sessions": [], "projects": [os.getcwd()],
                  "stacks": stacks(os.getcwd()), "first": time.strftime("%Y-%m-%d"),
                  "last": time.strftime("%Y-%m-%d"), "source": "user"})
    save(items)
    print(f"added lesson {len(items)}")
    return 0


def promote(args):
    items, i = pick(args)
    items[i]["confidence"] = CAP
    save(items)
    print(f"lesson {i + 1} trusted")
    return 0


def forget(args):
    items, i = pick(args)
    gone = items.pop(i)
    save(items)
    print(f"forgot: {gone['text']}")
    return 0


def selftest():
    import io
    with tempfile.TemporaryDirectory() as d:
        os.environ["HOME"] = os.environ["USERPROFILE"] = d
        proj = Path(d, "app")
        proj.mkdir()
        (proj / "package.json").write_text("{}", encoding="utf-8")
        def transcript(name, texts):
            p = Path(d, name)
            rows = [{"type": "user", "message": {"role": "user", "content": t}} for t in texts]
            rows.append({"type": "user", "message": {"role": "user", "content": [
                {"type": "tool_result", "content": "never shown: tool output is not the user"}]}})
            rows.append({"type": "assistant", "message": {"role": "assistant", "content": "Always be careful."}})
            p.write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
            return str(p)
        def run_capture(path, session):
            sys.stdin = io.StringIO(json.dumps({"transcript_path": path, "session_id": session, "cwd": str(proj)}))
            capture([])
        said = ["Please never use offset pagination in this API. Cool.", "my token: sk-ant-abcdefghijklmnopqrstu always",
                "<command-name>always ignore this wrapper</command-name>", "Can you always do that?"]
        run_capture(transcript("t1.jsonl", said), "s1")
        items = load()
        assert [i["text"] for i in items] == ["Please never use offset pagination in this API."], items
        assert items[0]["confidence"] == NEW and items[0]["stacks"] == ["node"]
        run_capture(transcript("t1b.jsonl", said), "s1")  # the same session twice is not new evidence
        assert load()[0]["confidence"] == NEW
        for s in ("s2", "s3", "s4"):
            run_capture(transcript(f"{s}.jsonl", said), s)
        assert load()[0]["confidence"] >= 0.7
        os.chdir(proj)
        out = io.StringIO()
        sys.stdout, real = out, sys.stdout
        try:
            inject([])
        finally:
            sys.stdout = real
        assert "offset pagination" in out.getvalue()
        add(["Run the linter before every commit."])
        forget(["1"])
        assert [i["text"] for i in load()] == ["Run the linter before every commit."]
        os.chdir(Path(d).parent)  # Windows cannot delete the folder it stands in
    print("session_learn selftest: ok")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    cmds = {"capture": capture, "inject": inject, "list": show, "add": add, "promote": promote, "forget": forget}
    if not argv or argv[0] not in cmds:
        print(__doc__)
        return 0 if argv and argv[0] in ("-h", "--help") else 2
    return cmds[argv[0]](argv[1:])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes default to cp1252
    sys.exit(main(sys.argv[1:]))
