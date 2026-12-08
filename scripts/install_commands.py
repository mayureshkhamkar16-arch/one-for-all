#!/usr/bin/env python3
"""Install OFA slash commands to ~/.claude/commands/ (or ./.claude/commands/ with --project).

Usage:
  python3 scripts/install_commands.py [--project] [--uninstall]
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SRC = HERE / "commands"
NAMES = [p.name for p in SRC.glob("ofa-*.md")]


def _dest(project: bool) -> Path:
    if project:
        return Path.cwd() / ".claude" / "commands"
    return Path.home() / ".claude" / "commands"


def _install(project: bool, dry_run: bool = False) -> None:
    dest = _dest(project)
    if not dry_run:
        dest.mkdir(parents=True, exist_ok=True)
    for name in NAMES:
        src, dst = SRC / name, dest / name
        if dry_run:
            print(f"[OFA][dry-run] would copy: {src.name} -> {dst}")
        else:
            shutil.copy2(src, dst)
            print(f"[OFA] installed: {dst}")
    verb = "would install" if dry_run else "installed"
    print(f"[OFA] {verb} {len(NAMES)} commands at {dest}")


def _uninstall(project: bool, dry_run: bool = False) -> None:
    dest = _dest(project)
    planned = 0
    for name in NAMES:
        p = dest / name
        if p.exists():
            if dry_run:
                print(f"[OFA][dry-run] would remove: {p}")
            else:
                p.unlink()
                print(f"[OFA] removed: {p}")
            planned += 1
    verb = "would remove" if dry_run else "removed"
    print(f"[OFA] {verb} {planned} commands from {dest}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", action="store_true")
    ap.add_argument("--uninstall", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="print planned writes without touching disk")
    args = ap.parse_args()
    if args.uninstall:
        _uninstall(args.project, dry_run=args.dry_run)
    else:
        _install(args.project, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
