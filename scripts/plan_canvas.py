#!/usr/bin/env python3
"""Plan Canvas: persistent AG2 plan with a one-line SessionStart resume banner.

The canvas lives at `.ofa/plan-canvas.md`. The Markdown holds a YAML front
matter with status, version, stage, and progress; the body is the human plan.
On every /ofa-plan the canvas is updated. On SessionStart the banner is printed
by the hook.

Commands:
  show            print the canvas
  banner          print one-line resume (used by SessionStart hook)
  update          replace the canvas with new content on stdin
  mark --done i   mark task i done; progress recomputed
  mark --undo i   unmark task i done
  status          set status to draft|approved|in-progress|done

Usage:
  python3 scripts/plan_canvas.py show
  python3 scripts/plan_canvas.py banner
  cat new_plan.md | python3 scripts/plan_canvas.py update
  python3 scripts/plan_canvas.py mark --done 3
  python3 scripts/plan_canvas.py status in-progress
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import sys
from pathlib import Path

ROOT = Path(os.environ.get("OFA_WORK_DIR", ".ofa"))
CANVAS = ROOT / "plan-canvas.md"

TPL = """---
version: 1
status: draft
stage: plan
updated: {now}
progress: 0/0
---

# Plan Canvas

(empty; write the AG2 plan here)

## Tasks

- [ ] (task 1)
"""


def _ensure():
    CANVAS.parent.mkdir(parents=True, exist_ok=True)
    if not CANVAS.exists():
        CANVAS.write_text(TPL.format(now=dt.datetime.now().isoformat(timespec="seconds")), encoding="utf-8")


def _parse_front(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, flags=re.DOTALL)
    if not m:
        return {}, text
    front: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            front[k.strip()] = v.strip()
    return front, m.group(2)


def _render_front(front: dict) -> str:
    out = ["---"]
    for k, v in front.items():
        out.append(f"{k}: {v}")
    out.append("---")
    return "\n".join(out) + "\n"


def _progress(body: str) -> tuple[int, int]:
    done = len(re.findall(r"^\s*-\s*\[x\]", body, flags=re.MULTILINE | re.IGNORECASE))
    total = len(re.findall(r"^\s*-\s*\[.\]", body, flags=re.MULTILINE))
    return done, total


def _save(front: dict, body: str):
    done, total = _progress(body)
    front["progress"] = f"{done}/{total}"
    front["updated"] = dt.datetime.now().isoformat(timespec="seconds")
    CANVAS.write_text(_render_front(front) + body.lstrip("\n"), encoding="utf-8")


def _show() -> int:
    _ensure()
    print(CANVAS.read_text(encoding="utf-8"))
    return 0


def _banner() -> int:
    if not CANVAS.exists():
        return 0
    front, body = _parse_front(CANVAS.read_text(encoding="utf-8"))
    stage = front.get("stage", "?")
    status = front.get("status", "?")
    progress = front.get("progress", "0/0")
    title = next((line[2:].strip() for line in body.splitlines() if line.startswith("# ")), "(untitled)")
    print(f"[OFA] canvas: {status} | stage={stage} | progress={progress} | {title}")
    return 0


def _update() -> int:
    data = sys.stdin.read()
    front, body = _parse_front(data)
    if not front:
        front = {"version": "1", "status": "draft", "stage": "plan"}
    _save(front, body)
    print(f"[OFA] canvas updated: {CANVAS}")
    return 0


def _mark(i: int, done: bool) -> int:
    _ensure()
    front, body = _parse_front(CANVAS.read_text(encoding="utf-8"))
    lines = body.splitlines()
    checkbox_lines = [k for k, line in enumerate(lines) if re.match(r"^\s*-\s*\[.\]", line)]
    if not (1 <= i <= len(checkbox_lines)):
        print(f"no task {i}; have {len(checkbox_lines)}", file=sys.stderr)
        return 1
    k = checkbox_lines[i - 1]
    lines[k] = re.sub(r"\[.\]", "[x]" if done else "[ ]", lines[k], count=1)
    _save(front, "\n".join(lines) + "\n")
    _banner()
    return 0


def _status(s: str) -> int:
    _ensure()
    allowed = {"draft", "approved", "in-progress", "done"}
    if s not in allowed:
        print(f"status must be one of {sorted(allowed)}", file=sys.stderr)
        return 2
    front, body = _parse_front(CANVAS.read_text(encoding="utf-8"))
    front["status"] = s
    _save(front, body)
    _banner()
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("show")
    sp.add_parser("banner")
    sp.add_parser("update")
    m = sp.add_parser("mark")
    m.add_argument("--done", type=int)
    m.add_argument("--undo", type=int)
    s = sp.add_parser("status")
    s.add_argument("value")
    args = ap.parse_args()
    if args.cmd == "show":
        return _show()
    if args.cmd == "banner":
        return _banner()
    if args.cmd == "update":
        return _update()
    if args.cmd == "mark":
        if args.done:
            return _mark(args.done, True)
        if args.undo:
            return _mark(args.undo, False)
        print("use --done i or --undo i", file=sys.stderr)
        return 2
    if args.cmd == "status":
        return _status(args.value)
    return 2


if __name__ == "__main__":
    sys.exit(main())
