#!/usr/bin/env python3
"""Skill picker: for each new task, offer the best options so nobody has to hunt for a skill.

  suggest.py hook            UserPromptSubmit hook (reads the prompt as JSON on stdin)
  suggest.py "<task>"        print the options for a task
  suggest.py --selftest

Options come from the router (specialist agents), the skill library and the slash commands. With the
preference suggest=ask (default) the assistant shows them and lets the user pick; suggest=show lists
them and goes ahead with option 1; suggest=off is silent. Follow-ups ("yes", "go", "2") and repeats of
the same task within 30 minutes stay silent. Stdlib only.
"""
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import library  # noqa: E402
import prefs  # noqa: E402

STATE = Path(".ofa") / "suggest.json"
FOLLOW_UP = re.compile(r"^\s*(yes|no|ok|okay|sure|go|go ahead|continue|next|done|thanks|thank you|auto|\d+)\b[\s.!]*$", re.I)

# The pasted install line names its own skill, and Claude Code passes its own notices through the same hook.
NOT_A_TASK = re.compile(r"^\s*(install this skill\b|\[SYSTEM NOTIFICATION|<(task-notification|side-sessions-event|ci-monitor-event)\b)", re.I)


def commands(text, top=2):
    ws = library.words(text)
    scored = []
    for f in sorted((HERE.parent / "commands").glob("ofa-*.md")):
        m = re.search(r"^description:\s*(.*)$", f.read_text(encoding="utf-8"), re.M)
        desc = m.group(1) if m else ""
        hits = len(ws & library.words(f.stem.replace("-", " ") + " " + desc))
        if hits >= 2:
            scored.append((hits, f.stem, desc))
    scored.sort(key=lambda x: (-x[0], x[1]))
    return [(name, desc) for _, name, desc in scored[:top]]


def options(text):
    try:
        import route
        plan = route.plan(text)
        agents = [s for s in plan["specialists"] if s not in ("one-for-all", "security-master", "qa-perf-a11y-master")]
        mode = plan["mode"]
    except Exception:  # the picker must never break a prompt
        agents, mode = [], "BUILD"
    lib = library.search(text, top=3)
    opts = []
    if agents or lib:
        extra = (" with playbooks " + ", ".join(h["name"] for h in lib[:2])) if lib else ""
        opts.append(f"Full one-for-all flow ({mode.lower()}): {', '.join(agents[:3]) or 'core team'}{extra}, all gates per your preferences")
    for h in lib:
        opts.append(f"Just the playbook {h['path']}: {h['description']}")
    for name, desc in commands(text):
        opts.append(f"/{name}: {desc}")
    return opts[:5]


def seen_recently(key):
    try:
        data = json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    now = time.time()
    fresh = data.get("key") == key and now - data.get("at", 0) < 1800
    try:
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps({"key": key, "at": now}), encoding="utf-8")
    except OSError:
        pass
    return fresh


def message(text, mode):
    opts = options(text)
    if len(opts) < 2:
        return ""
    lines = ["[OFA skill picker] Options for this task:"] + [f"  {i}. {o}" for i, o in enumerate(opts, 1)]
    if mode == "ask":
        lines.append("Before starting, show these options to the user and let them pick (use your question tool if you "
                     "have one, otherwise a short numbered list). Option 1 is the default if they say 'auto' or just go. "
                     "They can name any other skill or agent too. To stop these prompts they can say 'no skill suggestions'.")
    else:
        lines.append("Say in one line which option you are using (default 1) and go ahead; the user can redirect.")
    return "\n".join(lines)


def hook():
    try:
        prompt = json.load(sys.stdin).get("prompt", "")
    except (ValueError, AttributeError):
        return 0
    mode = prefs.effective().get("suggest", "ask")
    if mode == "off" or not prompt or prompt.lstrip().startswith("/") or FOLLOW_UP.match(prompt) or NOT_A_TASK.match(prompt) \
            or len(prompt.split()) < 5:
        return 0
    opts = options(prompt)
    key = hashlib.sha1("|".join(opts[:3]).encode()).hexdigest()
    if len(opts) < 2 or seen_recently(key):
        return 0
    print(message(prompt, mode))
    return 0


def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        os.environ["OFA_PREFS_HOME"] = d
        cwd = os.getcwd()
        os.chdir(d)
        try:
            assert FOLLOW_UP.match("yes") and FOLLOW_UP.match("2") and not FOLLOW_UP.match("yes build the login page")
            assert seen_recently("a") is False and seen_recently("a") is True and seen_recently("b") is False
            msg = message("design a landing page for my coffee brand and make it fast", "ask")
            assert msg.startswith("[OFA skill picker]") and "1. Full one-for-all flow" in msg, msg
        finally:
            os.chdir(cwd)
    print("suggest selftest: PASS")
    return 0


def main(argv):
    if argv and argv[0] == "hook":
        return hook()
    if argv and argv[0] == "--selftest":
        return selftest()
    if not argv:
        print(__doc__, file=sys.stderr)
        return 2
    print(message(" ".join(argv), "show") or "no strong options for that task; one-for-all will route it")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes default to cp1252
    sys.exit(main(sys.argv[1:]))
