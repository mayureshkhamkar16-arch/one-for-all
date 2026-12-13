#!/usr/bin/env python3
"""Agent team channel: specialists message each other while they work, in any AI tool.

Parallel agents in one wave cannot see each other's context. Without a channel they guess, duplicate work or
contradict each other, and the conflict only shows at merge time. This bus is a shared, append-only message log
in the project (`.ofa/bus/`), so it works the same in Claude Code, Codex, Gemini CLI, Cursor, Copilot, a chat AI
with code execution, or one model playing every role in turn. Where the tool has native agent messaging (for
example Claude Code agent teams), use that for live chat and post decisions, findings and blockers here too, so
the record survives the session and the merge step can gate on it.

  agent_bus.py post --from A --to B|all|operator [--kind K] [--topic T] [--reply-to ID] [--severity S1..S4] TEXT
  agent_bus.py ask --from A --to B [--timeout 120] QUESTION     post a question and wait for the answer
  agent_bus.py reply --from B ID TEXT                           answer message ID (goes back to its sender)
  agent_bus.py inbox AGENT [--peek]                             unread messages for AGENT (to it or to all)
  agent_bus.py wait AGENT [--timeout 120]                       block until AGENT has an unread message
  agent_bus.py thread ID                                        a message with every reply under it
  agent_bus.py board [--gate]                                   open questions, open blockers, pending handoffs
  agent_bus.py summary                                          one line for session start, silent when empty
  agent_bus.py resolve --from A ID [TEXT]                       close a blocker or question
  agent_bus.py prune [--days N]                                 drop messages older than N days (default 30)
  agent_bus.py --selftest

Kinds: note, question, answer, handoff, finding, blocker, decision, done. `board --gate` exits 1 while a blocker is
open, so the stage gate stops on it like an open S1 or S2 finding. OFA_WORK_DIR moves `.ofa`. Stdlib only.
"""
import json
import os
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
KINDS = ("note", "question", "answer", "handoff", "finding", "blocker", "decision", "done")


def bus_dir():
    return Path(os.environ.get("OFA_WORK_DIR", ".ofa")) / "bus"


class Lock:
    """Exclusive create of a lock file: works on every OS and filesystem, unlike flock or fcntl."""

    def __init__(self, d):
        self.path = d / ".lock"

    def __enter__(self):
        deadline = time.time() + 10
        while True:
            try:
                os.close(os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
                return self
            except FileExistsError:
                try:  # a writer that crashed leaves the lock behind; take it over after 10 seconds
                    if time.time() - self.path.stat().st_mtime > 10:
                        self.path.unlink()
                        continue
                except OSError:
                    continue
                if time.time() > deadline:
                    raise SystemExit("error: agent bus is locked; retry")
                time.sleep(0.02)

    def __exit__(self, *exc):
        try:
            self.path.unlink()
        except OSError:
            pass


def messages():
    f = bus_dir() / "messages.jsonl"
    if not f.is_file():
        return []
    out = []
    for line in f.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            continue  # a torn line from a killed writer is skipped, never fatal
    return out


def post(sender, to, text, kind="note", topic="", reply_to="", severity=""):
    if kind not in KINDS:
        raise SystemExit(f"error: kind must be one of {', '.join(KINDS)}")
    if not sender or not to or not text.strip():
        raise SystemExit("error: post needs --from, --to and text")
    d = bus_dir()
    d.mkdir(parents=True, exist_ok=True)
    with Lock(d):
        # A counter file, not the log, issues ids: pruned ids are never reused, so read marks and replies stay valid.
        counter = d / "last_id"
        try:
            last = int(counter.read_text(encoding="utf-8").strip() or 0)
        except (OSError, ValueError):
            last = max((num(m["id"]) for m in messages()), default=0)
        n = last + 1
        counter.write_text(str(n), encoding="utf-8")
        msg = {"id": f"m{n:04d}", "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "from": sender, "to": to, "kind": kind,
               "topic": topic, "reply_to": reply_to, "severity": severity, "text": text.strip()}
        with open(d / "messages.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(msg, ensure_ascii=False) + "\n")
    return msg


def num(mid):
    try:
        return int(str(mid).lstrip("m"))
    except ValueError:
        return 0


def read_mark(agent):
    f = bus_dir() / "read" / agent
    try:
        return int(f.read_text(encoding="utf-8").strip() or 0)
    except (OSError, ValueError):
        return 0


def set_mark(agent, n):
    f = bus_dir() / "read" / agent
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(str(n), encoding="utf-8")


def unread(agent):
    mark = read_mark(agent)
    return [m for m in messages() if num(m["id"]) > mark and m["from"] != agent and m["to"] in (agent, "all")]


def fmt(m):
    head = f"[{m['id']}] {m['from']} -> {m['to']} {m['kind']}"
    head += f" {m['severity']}" if m.get("severity") else ""
    head += f" re {m['reply_to']}" if m.get("reply_to") else ""
    head += f" ({m['topic']})" if m.get("topic") else ""
    return f"{head}: {m['text']}"


def open_items():
    msgs = messages()
    closed = {m["reply_to"] for m in msgs if m["kind"] in ("answer", "done") and m.get("reply_to")}
    questions = [m for m in msgs if m["kind"] == "question" and m["id"] not in closed]
    blockers = [m for m in msgs if m["kind"] == "blocker" and m["id"] not in closed]
    handoffs = [m for m in msgs if m["kind"] == "handoff" and m["id"] not in closed]
    return questions, blockers, handoffs


def wait_for(pred, timeout):
    end = time.time() + timeout
    while True:
        hit = pred()
        if hit or time.time() >= end:
            return hit
        time.sleep(0.5)


def opt(args, name, default=""):
    if name in args:
        i = args.index(name)
        if i + 1 < len(args):
            val = args[i + 1]
            del args[i:i + 2]
            return val
    return default


def flag(args, name):
    if name in args:
        args.remove(name)
        return True
    return False


def main(argv):
    if "--selftest" in argv:
        return selftest()
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    cmd, args = argv[0], list(argv[1:])
    if cmd == "post":
        # Pull every option before reading the text, or a later flag ends up inside the message.
        sender, to, kind, topic = opt(args, "--from"), opt(args, "--to"), opt(args, "--kind", "note"), opt(args, "--topic")
        reply_to, severity = opt(args, "--reply-to"), opt(args, "--severity")
        reply_to = f"m{int(reply_to):04d}" if reply_to.isdigit() else reply_to
        m = post(sender, to, " ".join(args_text(args)), kind, topic, reply_to, severity)
        print(m["id"])
        return 0
    if cmd == "ask":
        sender, to, timeout = opt(args, "--from"), opt(args, "--to"), float(opt(args, "--timeout", "120"))
        topic = opt(args, "--topic")
        q = post(sender, to, " ".join(args_text(args)), "question", topic)
        ans = wait_for(lambda: [m for m in messages() if m.get("reply_to") == q["id"] and m["kind"] == "answer"],
                       timeout)
        if ans:
            print(fmt(ans[0]))
            return 0
        print(f"no answer yet to {q['id']}; keep working on what does not depend on it, check `inbox {sender}` later")
        return 3
    if cmd in ("reply", "resolve"):
        sender = opt(args, "--from")
        if not args:
            raise SystemExit(f"error: {cmd} needs a message id")
        mid, text = args[0], " ".join(args[1:]) or "resolved"
        mid = f"m{int(mid):04d}" if mid.isdigit() else mid
        orig = next((m for m in messages() if m["id"] == mid), None)
        if not orig:
            raise SystemExit(f"error: no message {mid}")
        m = post(sender, orig["from"], text, "answer" if cmd == "reply" else "done", orig.get("topic", ""), mid)
        print(m["id"])
        return 0
    if cmd == "inbox":
        agent, peek = (args[0] if args else ""), flag(args, "--peek")
        if not agent:
            raise SystemExit("error: inbox needs an agent id")
        msgs = unread(agent)
        for m in msgs:
            print(fmt(m))
        if msgs and not peek:
            set_mark(agent, max(num(m["id"]) for m in msgs))
        if not msgs:
            print(f"no unread messages for {agent}")
        return 0
    if cmd == "wait":
        agent = args[0] if args else ""
        timeout = float(opt(args, "--timeout", "120"))
        msgs = wait_for(lambda: unread(agent), timeout)
        for m in msgs:
            print(fmt(m))
        return 0 if msgs else 3
    if cmd == "thread":
        root = args[0] if args else ""
        msgs = messages()
        ids, out = {root}, []
        for m in msgs:  # replies always come after what they answer, so one pass collects the tree
            if m["id"] in ids or m.get("reply_to") in ids:
                ids.add(m["id"])
                out.append(m)
        for m in out:
            print(("  " if m["id"] != root else "") + fmt(m))
        return 0 if out else 1
    if cmd == "board":
        gate = flag(args, "--gate")
        questions, blockers, handoffs = open_items()
        for title, items in (("OPEN BLOCKERS", blockers), ("OPEN QUESTIONS", questions), ("PENDING HANDOFFS", handoffs)):
            print(f"{title}: {len(items)}")
            for m in items:
                print("  " + fmt(m))
        return 1 if gate and blockers else 0
    if cmd == "summary":
        questions, blockers, handoffs = open_items()
        if questions or blockers or handoffs:
            print(f"[OFA] Agent channel: {len(blockers)} open blocker(s), {len(questions)} open question(s), "
                  f"{len(handoffs)} pending handoff(s). Read: python3 {Path(__file__).resolve()} board")
        return 0
    if cmd == "prune":
        days = float(opt(args, "--days", os.environ.get("OFA_RETENTION_DAYS", "30")))
        cutoff = time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(time.time() - days * 86400))
        d = bus_dir()
        if not (d / "messages.jsonl").is_file():
            return 0
        with Lock(d):
            msgs = messages()
            # Timestamps have one-second resolution, so --days 0 must mean "everything", not "older than this second".
            keep = [m for m in msgs if days > 0 and m["ts"] >= cutoff]
            # Old messages move to an archive file; kept ids never change, so replies and read marks stay valid.
            if len(keep) != len(msgs):
                arch = d / f"archive-{time.strftime('%Y%m%d-%H%M%S')}.jsonl"
                (d / "messages.jsonl").replace(arch)
                with open(d / "messages.jsonl", "w", encoding="utf-8") as f:
                    for m in keep:
                        f.write(json.dumps(m, ensure_ascii=False) + "\n")
        print(f"pruned {len(msgs) - len(keep)} message(s) older than {days:g} days (archived)")
        return 0
    print(__doc__)
    return 2


def args_text(args):
    return [a for a in args if not a.startswith("--")]


def selftest():
    import subprocess
    with tempfile.TemporaryDirectory() as d:
        os.environ["OFA_WORK_DIR"] = str(Path(d, ".ofa"))
        q = post("backend-data-master", "design-master", "Do list rows need a stable id for animation keys?",
                 "question", "api")
        post("security-master", "all", "Auth tokens go in httpOnly cookies only.", "decision", "auth")
        b = post("qa-perf-a11y-master", "operator", "Checkout button has no accessible name.", "blocker",
                 severity="S2")
        assert [m["id"] for m in unread("design-master")] == [q["id"], "m0002"]
        assert unread("security-master") == []  # own broadcast is not unread for the sender
        main(["inbox", "design-master"])
        assert unread("design-master") == []
        main(["reply", "--from", "design-master", q["id"], "Yes: return a uuid per row."])
        assert any(m["reply_to"] == q["id"] for m in unread("backend-data-master"))
        questions, blockers, _ = open_items()
        assert not questions and [m["id"] for m in blockers] == [b["id"]]
        assert main(["board", "--gate"]) == 1
        main(["resolve", "--from", "qa-perf-a11y-master", b["id"], "aria-label added"])
        assert main(["board", "--gate"]) == 0
        # Parallel writers from separate processes never lose or duplicate a message.
        code = ("import sys;sys.path.insert(0,%r);import agent_bus as a\n"
                "for i in range(15): a.post('w'+sys.argv[1],'all','x%%d'%%i)") % str(Path(__file__).resolve().parent)
        procs = [subprocess.Popen([sys.executable, "-c", code, str(k)], env=dict(os.environ)) for k in range(4)]
        for p in procs:
            p.wait()
        ids = [m["id"] for m in messages()]
        assert len(ids) == 5 + 60 and len(set(ids)) == len(ids), (len(ids), len(set(ids)))
        # ask returns the answer when one arrives within the timeout
        import threading

        def answer_latest_question():
            last_q = [m for m in messages() if m["kind"] == "question"][-1]
            post("design-master", "backend-data-master", "Use cursor pagination.", "answer", reply_to=last_q["id"])
        threading.Timer(0.6, answer_latest_question).start()
        assert main(["ask", "--from", "backend-data-master", "--to", "design-master", "--timeout", "5",
                     "Page by cursor or offset?"]) == 0
        # prune archives old messages without reusing ids
        main(["prune", "--days", "0"])
        assert messages() == [] and num(post("a", "b", "after prune")["id"]) > 60
    print("agent_bus selftest: ok")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes default to cp1252
    sys.exit(main(sys.argv[1:]))
