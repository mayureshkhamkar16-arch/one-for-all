#!/usr/bin/env python3
"""PostToolUse hook: append a cost/context line per tool call to .ofa/usage.jsonl.

Best-effort telemetry so a session can report where tokens and context went. Reads the
PostToolUse event JSON on stdin and records tool name, any usage numbers the payload carries,
and a rough output size. Never blocks: always exit 0.

Self-test: cost_context_log.py --selftest
"""
import json
import os
import sys
import time


def record(event):
    ti = event.get("tool_input") or {}
    tr = event.get("tool_response") or event.get("tool_result") or {}
    usage = {}
    if isinstance(tr, dict):
        usage = tr.get("usage") or {}
    out = tr if isinstance(tr, str) else json.dumps(tr, default=str)
    return {
        "ts": round(time.time(), 3),
        "session": event.get("session_id", ""),
        "tool": event.get("tool_name", ""),
        "cmd": (ti.get("command") or ti.get("file_path") or "")[:120],
        "input_tokens": usage.get("input_tokens"),
        "output_tokens": usage.get("output_tokens"),
        "out_chars": len(out),
    }


def logpath(event):
    base = event.get("cwd") or event.get("project_dir") or "."
    d = os.path.join(base, ".ofa")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "usage.jsonl")


def main():
    try:
        event = json.load(sys.stdin)
        with open(logpath(event), "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record(event)) + "\n")
    except Exception:
        pass
    return 0


def _selftest():
    ev = {"session_id": "s1", "tool_name": "Bash", "tool_input": {"command": "ls"},
          "tool_response": {"usage": {"input_tokens": 10, "output_tokens": 5}}, "cwd": "/tmp"}
    r = record(ev)
    ok = r["tool"] == "Bash" and r["input_tokens"] == 10 and r["output_tokens"] == 5
    print("cost_context_log selftest:", "PASS" if ok else "FAIL", r)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(_selftest() if "--selftest" in sys.argv else main())
