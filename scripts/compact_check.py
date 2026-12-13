#!/usr/bin/env python3
"""Strategic compact suggester.

Counts tool calls in the current session log and prints a one-line nudge when
the count passes a threshold. Called by the PreToolUse hook. Exits 0 always;
never blocks.

Usage: python3 scripts/compact_check.py [--threshold N] [--counter-file PATH]
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

DEFAULT_THRESHOLD = 50
DEFAULT_COUNTER = Path(os.environ.get("OFA_WORK_DIR", ".ofa")) / "tool_call_count"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--threshold", type=int, default=DEFAULT_THRESHOLD)
    ap.add_argument("--counter-file", type=Path, default=DEFAULT_COUNTER)
    args = ap.parse_args()

    args.counter_file.parent.mkdir(parents=True, exist_ok=True)
    try:
        count = int(args.counter_file.read_text(encoding="utf-8").strip()) if args.counter_file.exists() else 0
    except ValueError:
        count = 0
    count += 1
    args.counter_file.write_text(str(count), encoding="utf-8")

    # Every multiple of threshold, nudge once.
    if count > 0 and count % args.threshold == 0:
        print(
            f"[OFA] {count} tool calls this session. Consider /compact to free context."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
