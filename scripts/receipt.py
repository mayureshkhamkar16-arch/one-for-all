#!/usr/bin/env python3
"""Receipts: an immutable audit trail of what the session did.

Called by the Stop hook or manually by commands. Appends a dated entry to
`.ofa/receipts/<date>.md` with the stage, the command run, the exit code, and
anything the caller passes on stdin as evidence (stdout, test output, diff).

Usage:
    echo "<evidence>" | python3 scripts/receipt.py --stage verify --command "pytest"
    python3 scripts/receipt.py --stage ship --command "git push" --exit-code 0
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import sys
from pathlib import Path

WORK_DIR = Path(os.environ.get("OFA_WORK_DIR", ".ofa"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True, help="e.g. plan, build, verify, ship, legal, dsa")
    ap.add_argument("--command", required=True, help="the command or action recorded")
    ap.add_argument("--exit-code", type=int, default=0)
    ap.add_argument("--note", default="", help="optional one-line note")
    args = ap.parse_args()

    evidence = sys.stdin.read() if not sys.stdin.isatty() else ""
    now = dt.datetime.now()
    day = now.strftime("%Y-%m-%d")
    ts = now.strftime("%H:%M:%S")

    receipts_dir = WORK_DIR / "receipts"
    receipts_dir.mkdir(parents=True, exist_ok=True)
    f = receipts_dir / f"{day}.md"

    if not f.exists():
        f.write_text(f"# Receipts - {day}\n\n", encoding="utf-8")

    with f.open("a", encoding="utf-8") as fh:
        fh.write(f"## {ts} - {args.stage}\n\n")
        fh.write(f"- command: `{args.command}`\n")
        fh.write(f"- exit: {args.exit_code}\n")
        if args.note:
            fh.write(f"- note: {args.note}\n")
        if evidence.strip():
            fh.write("\n```\n")
            # cap evidence to 4 KiB to keep receipts readable
            fh.write(evidence[:4096])
            if len(evidence) > 4096:
                fh.write(f"\n... [truncated, {len(evidence) - 4096} more bytes]")
            fh.write("\n```\n")
        fh.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
