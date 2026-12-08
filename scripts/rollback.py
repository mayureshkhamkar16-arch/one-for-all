#!/usr/bin/env python3
"""OFA session rollback: undo file changes made during an OFA session using the receipts log.

Usage:
  python3 scripts/rollback.py --session <id>              # rollback by session id
  python3 scripts/rollback.py --last                      # rollback the latest session
  python3 scripts/rollback.py --session <id> --dry-run    # preview only

Reads .ofa/receipts/<session>/*.json and restores each file's prior content from the receipt's `before` field.
Stdlib only.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path.cwd()
RECEIPTS = ROOT / ".ofa" / "receipts"


def list_sessions():
    if not RECEIPTS.is_dir():
        return []
    return sorted((p for p in RECEIPTS.iterdir() if p.is_dir()), key=lambda p: p.stat().st_mtime)


def rollback_session(session_dir: Path, dry_run: bool):
    if not session_dir.is_dir():
        print(f"ERROR: session dir not found: {session_dir}", file=sys.stderr)
        return 2

    receipts = sorted(session_dir.glob("*.json"))
    if not receipts:
        print(f"No receipts in {session_dir}; nothing to undo.")
        return 0

    plan = []
    for r in receipts:
        try:
            doc = json.loads(r.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"skip {r.name}: {e}")
            continue
        for change in doc.get("file_changes", []):
            path = change.get("path")
            before = change.get("before")
            after = change.get("after")
            if not path:
                continue
            plan.append((path, before, after, r.name))

    print(f"session {session_dir.name}: {len(plan)} file changes recorded across {len(receipts)} receipts")
    if dry_run:
        for path, before, after, source in plan:
            action = "delete" if before is None else ("restore" if before != after else "noop")
            print(f"  {action}  {path}  (from {source})")
        return 0

    restored = 0
    deleted = 0
    for path, before, after, _ in reversed(plan):
        target = ROOT / path
        if before is None:
            if target.exists():
                target.unlink()
                deleted += 1
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(before, encoding="utf-8")
            restored += 1

    print(f"restored {restored} file(s), deleted {deleted} file(s) that were created in this session")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Undo file changes from an OFA session.")
    g = parser.add_mutually_exclusive_group(required=True)
    g.add_argument("--session", help="session id")
    g.add_argument("--last", action="store_true", help="latest session")
    parser.add_argument("--dry-run", action="store_true", help="preview only")
    args = parser.parse_args()

    if args.last:
        sessions = list_sessions()
        if not sessions:
            print("no sessions found under .ofa/receipts/", file=sys.stderr)
            return 2
        target = sessions[-1]
    else:
        target = RECEIPTS / args.session

    return rollback_session(target, args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
