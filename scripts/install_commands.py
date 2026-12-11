#!/usr/bin/env python3
"""Install OFA slash commands to ~/.claude/commands/ (or ./.claude/commands/ with --project).

When Gemini CLI is present (~/.gemini), the same commands are also written as ~/.gemini/commands/ofa-*.toml,
the format Gemini CLI reads, so /ofa-<verb> works there too.

Usage:
  python3 scripts/install_commands.py [--project] [--uninstall] [--gemini-only]
"""
from __future__ import annotations

import argparse
import json
import shutil
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SRC = HERE / "commands"
NAMES = [p.name for p in SRC.glob("ofa-*.md")]


def _dest(project: bool) -> Path:
    if project:
        return Path.cwd() / ".claude" / "commands"
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser() / "commands"  # Claude Code reads CLAUDE_CONFIG_DIR when set


def _gemini_dest(project: bool) -> Path | None:
    root = (Path.cwd() if project else Path.home()) / ".gemini"
    return root / "commands" if root.is_dir() else None


def _to_toml(md: str) -> str:
    desc, body = "", md
    if md.startswith("---"):
        head, _, body = md[3:].partition("\n---")
        for line in head.splitlines():
            if line.startswith("description:"):
                desc = line.split(":", 1)[1].strip()
    # Script paths in the commands are relative to the skill folder, so name it once for the model.
    body = (f"The one-for-all skill folder is {HERE}; run its scripts from there.\n\n"
            + body.lstrip("\n").replace("$ARGUMENTS", "{{args}}"))
    # A JSON string is a valid TOML basic string, which avoids hand-written escaping.
    return f"description = {json.dumps(desc, ensure_ascii=False)}\nprompt = {json.dumps(body, ensure_ascii=False)}\n"


def _gemini(project: bool, dry_run: bool, remove: bool) -> None:
    dest = _gemini_dest(project)
    if not dest:
        return
    if not dry_run and not remove:
        dest.mkdir(parents=True, exist_ok=True)
    for name in NAMES:
        dst = dest / (name[:-3] + ".toml")
        if dry_run:
            print(f"[OFA][dry-run] would {'remove' if remove else 'write'}: {dst}")
        elif remove:
            dst.unlink(missing_ok=True)
        else:
            dst.write_text(_to_toml((SRC / name).read_text(encoding="utf-8")), encoding="utf-8")
    print(f"[OFA] Gemini CLI: {'removed' if remove else 'installed'} {len(NAMES)} commands at {dest}")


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
    _gemini(project, dry_run, remove=False)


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
    _gemini(project, dry_run, remove=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", action="store_true")
    ap.add_argument("--uninstall", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="print planned writes without touching disk")
    ap.add_argument("--gemini-only", action="store_true", help="only the Gemini CLI copies (quick installers copy the rest)")
    args = ap.parse_args()
    if args.gemini_only:
        _gemini(args.project, args.dry_run, remove=args.uninstall)
    elif args.uninstall:
        _uninstall(args.project, dry_run=args.dry_run)
    else:
        _install(args.project, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
