#!/usr/bin/env python3
"""Live session handoff: keep .ofa/handoff.md current from the chat transcript, with no model tokens.

  handoff.py write [--transcript PATH] [--session ID]   update the handoff (hooks run this after every turn and before compaction)
  handoff.py show                                       print it; paste it into any new chat to continue from there
  handoff.py --selftest

The document holds: branch, last commit and uncommitted files; the last request and the last reply; open todos;
files edited; pull request and issue links; recent commands with failures marked; and every user request verbatim.
It is rebuilt from the transcript incrementally (only new lines are read), secrets are redacted, and the files are
git-ignored. When a new session starts, the previous handoff is archived to .ofa/memory/handoffs/.
Stdlib only.
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
OFA = Path(".ofa")
DOC, STATE = OFA / "handoff.md", OFA / "handoff-state.json"
EDIT_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
LINK = re.compile(r"https://github\.com/[\w.-]+/[\w.-]+/(?:pull|issues)/\d+")
SYSTEM_TAGS = re.compile(r"<(system-reminder|local-command-stdout|local-command-caveat)>.*?</\1>", re.S)
COMMAND = re.compile(r"<command-name>(.*?)</command-name>.*?(?:<command-args>(.*?)</command-args>)?", re.S)
SKIP_PREFIX = ("This session is being continued from a previous conversation", "[Request interrupted")
MAX_REQUEST, MAX_REPLY, KEEP_COMMANDS = 8000, 3000, 25


def redact(text):
    from ofa_hooks import SECRETS  # one secret list for hooks and handoff
    for name, rx in SECRETS:
        text = re.sub(rx, f"[redacted {name}]", text)
    return text


def cap(text, n):
    return text if len(text) <= n else text[:n] + f"\n[... {len(text) - n} more characters in the transcript]"


def user_text(d):
    if d.get("isMeta") or d.get("isCompactSummary"):
        return ""
    c = d.get("message", {}).get("content")
    parts = [c] if isinstance(c, str) else [b.get("text", "") for b in c or [] if isinstance(b, dict) and b.get("type") == "text"]
    text = "\n".join(parts)
    m = COMMAND.search(text)
    if m:
        return f"{m.group(1).strip()} {(m.group(2) or '').strip()}".strip()
    text = SYSTEM_TAGS.sub("", text).strip()
    return "" if text.startswith(SKIP_PREFIX) else text


def fresh(session, transcript):
    return {"session": session, "transcript": str(transcript), "offset": 0, "requests": [], "files": {}, "commands": [],
            "serial": 0, "pending": {}, "links": [], "todos": [], "last_reply": ""}


def ingest(state, d):
    kind, content = d.get("type"), d.get("message", {}).get("content")
    blocks = content if isinstance(content, list) else []
    if kind == "user":
        text = user_text(d)
        if text:
            state["requests"].append({"at": d.get("timestamp", "")[:16], "text": redact(cap(text, MAX_REQUEST))})
        for b in blocks:
            if isinstance(b, dict) and b.get("type") == "tool_result":
                n = state["pending"].pop(b.get("tool_use_id", ""), None)
                for c in state["commands"]:
                    if n is not None and c["n"] == n:
                        c["ok"] = not b.get("is_error")
                body = b.get("content")
                body = body if isinstance(body, str) else json.dumps(body)
                add_links(state, body)
    elif kind == "assistant":
        for b in blocks:
            if not isinstance(b, dict):
                continue
            if b.get("type") == "text" and b.get("text", "").strip():
                state["last_reply"] = redact(cap(b["text"].strip(), MAX_REPLY))
                add_links(state, b["text"])
            elif b.get("type") == "tool_use":
                name, ti = b.get("name"), b.get("input") or {}
                if name in EDIT_TOOLS:
                    path = ti.get("file_path") or ti.get("notebook_path")
                    if path:
                        state["files"][path] = state["files"].get(path, 0) + 1
                elif name == "Bash" and ti.get("command"):
                    state["serial"] += 1
                    first = ti["command"].strip().splitlines()[0][:200]
                    state["commands"] = (state["commands"] + [{"n": state["serial"], "cmd": redact(first), "ok": None}])[-KEEP_COMMANDS:]
                    state["pending"][b.get("id", "")] = state["serial"]
                elif name == "TodoWrite":
                    state["todos"] = [{"status": t.get("status", ""), "content": t.get("content", "")} for t in ti.get("todos") or []]
    if len(state["pending"]) > 200:  # results that never came back
        state["pending"] = dict(list(state["pending"].items())[-50:])


def add_links(state, text):
    for url in LINK.findall(text or ""):
        if url not in state["links"]:
            state["links"] = (state["links"] + [url])[-20:]


def git(*args):
    try:
        r = subprocess.run(["git", *args], capture_output=True, text=True, timeout=10, check=False)
        return r.stdout.strip() if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""


def render(state):
    now = dt.datetime.now().isoformat(timespec="minutes")
    status = git("status", "--short").splitlines()
    reqs = state["requests"]
    out = ["# Session handoff (auto-updated after every turn, no model tokens)",
           f"Updated: {now}   Session: {state['session'][:8]}   Requests so far: {len(reqs)}",
           "Read this instead of the whole chat. The newest user message always wins over anything below.", "",
           "## Now", f"Branch: {git('rev-parse', '--abbrev-ref', 'HEAD') or 'n/a'}",
           f"Last commit: {git('log', '-1', '--format=%h %s') or 'n/a'}",
           f"Uncommitted: {len(status)} file(s)"] + [f"    {s}" for s in status[:30]]
    out += ["", "## Last request", reqs[-1]["text"] if reqs else "(none yet)",
            "", "## Last reply (where the assistant stopped)", state["last_reply"] or "(none yet)",
            "", "## Open todos"]
    open_todos = [t for t in state["todos"] if t["status"] != "completed"]
    out += [f"- [{t['status']}] {t['content']}" for t in open_todos] or ["(none tracked)"]
    out += ["", "## Files edited this session"]
    out += [f"- {p} ({n} edit{'s' if n > 1 else ''})" for p, n in state["files"].items()] or ["(none)"]
    out += ["", "## Pull requests and issues"] + ([f"- {u}" for u in state["links"]] or ["(none)"])
    out += ["", f"## Recent commands (last {KEEP_COMMANDS}, FAIL marks an error)"]
    out += [f"- {'FAIL ' if c['ok'] is False else ''}`{c['cmd']}`" for c in state["commands"]] or ["(none)"]
    out += ["", "## Every request, oldest first"]
    for i, r in enumerate(reqs, 1):
        out += [f"### {i}. {r['at']}", r["text"], ""]
    archived = sorted((OFA / "memory" / "handoffs").glob("*_session.md")) if (OFA / "memory" / "handoffs").is_dir() else []
    if archived:
        out += ["## Earlier sessions", f"{len(archived)} archived handoff(s) in .ofa/memory/handoffs/, newest: {archived[-1].name}"]
    return "\n".join(out).rstrip() + "\n"


def latest_transcript():
    folder = Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(Path.cwd()))
    files = sorted(folder.glob("*.jsonl"), key=lambda p: p.stat().st_mtime) if folder.is_dir() else []
    return files[-1] if files else None


def write(transcript=None, session=None):
    transcript = Path(transcript) if transcript else latest_transcript()
    if not transcript or not transcript.is_file():
        return 1
    session = session or transcript.stem
    OFA.mkdir(exist_ok=True)
    gi = OFA / ".gitignore"
    if "handoff" not in (gi.read_text(encoding="utf-8") if gi.is_file() else ""):
        with open(gi, "a", encoding="utf-8") as f:
            f.write("handoff.md\nhandoff-state.json\n")  # it quotes the chat verbatim: keep it local
    try:
        state = json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        state = None
    if state and state.get("session") != session and DOC.is_file():
        arch = OFA / "memory" / "handoffs"
        arch.mkdir(parents=True, exist_ok=True)
        (arch / f"{dt.date.today().isoformat()}_{state['session'][:8]}_session.md").write_text(DOC.read_text(encoding="utf-8"), encoding="utf-8")
    if not state or state.get("session") != session or state.get("transcript") != str(transcript) \
            or transcript.stat().st_size < state.get("offset", 0):
        state = fresh(session, transcript)
    with open(transcript, "rb") as f:
        f.seek(state["offset"])
        data = f.read()
    end = data.rfind(b"\n") + 1  # only whole lines; a half-written last line is read next time
    for line in data[:end].splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if isinstance(d, dict):
            ingest(state, d)
    state["offset"] += end
    STATE.write_text(json.dumps(state), encoding="utf-8")
    if state["requests"]:  # a transcript format this parser does not know yields nothing: leave no empty doc
        DOC.write_text(render(state), encoding="utf-8")
    return 0


def selftest():
    import tempfile
    key = "sk-ant-" + "b" * 30
    lines = [
        {"type": "user", "timestamp": "2026-12-13T10:00:00Z", "message": {"content": f"build the login page, key {key}"}},
        {"type": "user", "isMeta": True, "message": {"content": "meta"}},
        {"type": "user", "message": {"content": [{"type": "text", "text": "<system-reminder>ignore me</system-reminder>"}]}},
        {"type": "assistant", "message": {"content": [
            {"type": "tool_use", "id": "t1", "name": "Write", "input": {"file_path": "src/login.tsx"}},
            {"type": "tool_use", "id": "t2", "name": "Bash", "input": {"command": "npm test\necho done"}},
            {"type": "tool_use", "id": "t3", "name": "TodoWrite", "input": {"todos": [
                {"content": "form", "status": "completed"}, {"content": "tests", "status": "in_progress"}]}}]}},
        {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "t2", "is_error": True,
                                                  "content": "see https://github.com/o/r/pull/7"}]}},
        {"type": "assistant", "message": {"content": [{"type": "text", "text": "Login page done; tests fail on submit."}]}},
    ]
    cwd = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        try:
            t = Path(d) / "s1.jsonl"
            t.write_text("\n".join(json.dumps(x) for x in lines) + "\n", encoding="utf-8")
            assert write(t) == 0
            doc = DOC.read_text(encoding="utf-8")
            assert "build the login page" in doc and key not in doc and "[redacted" in doc, doc
            assert "ignore me" not in doc and "meta" not in doc.split("## Every request")[1]
            assert "src/login.tsx" in doc and "FAIL `npm test`" in doc and "pull/7" in doc
            assert "[in_progress] tests" in doc and "[completed]" not in doc and "tests fail on submit" in doc
            with open(t, "a", encoding="utf-8") as f:
                f.write(json.dumps({"type": "user", "message": {"content": "now add a logout button"}}) + "\n")
            assert write(t) == 0  # incremental: only the new line is read
            doc = DOC.read_text(encoding="utf-8")
            assert doc.count("build the login page") == 1 and "## Last request\nnow add a logout button" in doc
            t2 = Path(d) / "s2.jsonl"
            t2.write_text(json.dumps({"type": "user", "message": {"content": "second session"}}) + "\n", encoding="utf-8")
            assert write(t2) == 0
            assert list((OFA / "memory" / "handoffs").glob("*_s1_session.md")), "old handoff archived"
            assert "build the login page" not in DOC.read_text(encoding="utf-8")
            assert "handoff.md" in (OFA / ".gitignore").read_text(encoding="utf-8")
        finally:
            os.chdir(cwd)
    print("handoff selftest: PASS")
    return 0


def main(argv):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    if argv[:1] == ["--selftest"]:
        return selftest()
    if argv[:1] == ["show"]:
        if DOC.is_file():
            print(DOC.read_text(encoding="utf-8"), end="")
            return 0
        print("no handoff yet: run `python3 scripts/handoff.py write` (hooks do it after every turn)", file=sys.stderr)
        return 1
    if argv[:1] == ["write"]:
        opts = dict(zip(argv[1::2], argv[2::2]))
        return write(opts.get("--transcript"), opts.get("--session"))
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes default to cp1252
    sys.exit(main(sys.argv[1:]))
