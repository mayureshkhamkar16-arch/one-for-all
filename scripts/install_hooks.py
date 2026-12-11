#!/usr/bin/env python3
"""Install or uninstall OFA hooks into ~/.claude/settings.json (or ./.claude/settings.json with --project).

Usage:
  python3 scripts/install_hooks.py [--project] [--uninstall] [--profile standard|minimal]

Idempotent: re-running --install replaces the OFA block. Backup written before every write.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
HOOK_FILE = HERE / "hooks" / "hooks.json"
OFA_TAG = "__ofa__"


def _settings_path(project: bool) -> Path:
    if project:
        return Path.cwd() / ".claude" / "settings.json"
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser() / "settings.json"  # Claude Code reads CLAUDE_CONFIG_DIR when set


def _load(p: Path) -> dict:
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text() or "{}")
    except json.JSONDecodeError:
        raise SystemExit(f"[OFA] settings file is not valid JSON: {p}")


def _save(p: Path, data: dict, dry_run: bool = False) -> None:
    if dry_run:
        print(f"[OFA][dry-run] would write: {p}")
        print(f"[OFA][dry-run] payload keys: {sorted(data.keys())}")
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():
        backup = p.with_suffix(p.suffix + f".bak-{int(time.time())}")
        shutil.copy2(p, backup)
        print(f"[OFA] backup: {backup}")
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2))
    tmp.replace(p)
    print(f"[OFA] wrote: {p}")


def _tag_ofa(hooks_block: dict) -> dict:
    out: dict = {}
    for event, entries in hooks_block.items():
        out[event] = []
        for entry in entries:
            new = dict(entry)
            new[OFA_TAG] = True
            out[event].append(new)
    return out


def _strip_ofa(settings: dict) -> dict:
    hooks = settings.get("hooks", {})
    if not isinstance(hooks, dict):
        return settings
    for event, entries in list(hooks.items()):
        hooks[event] = [e for e in entries if not (isinstance(e, dict) and e.get(OFA_TAG))]
        if not hooks[event]:
            del hooks[event]
    if not hooks:
        settings.pop("hooks", None)
    settings.pop("env", {}).pop("OFA_SKILL_DIR", None) if settings.get("env") else None
    return settings


def _install(profile: str, project: bool, dry_run: bool = False) -> None:
    hook_defs = json.loads(HOOK_FILE.read_text())
    hooks_block = hook_defs.get("hooks", {})
    if profile == "minimal":
        keep_matchers = {"SessionStart": [".*"], "PreToolUse": ["Bash"], "Stop": [".*"]}
        trimmed: dict = {}
        for event, entries in hooks_block.items():
            keep = keep_matchers.get(event)
            if not keep:
                continue
            trimmed[event] = [e for e in entries if e.get("matcher") in keep]
            if not trimmed[event]:
                del trimmed[event]
        hooks_block = trimmed

    settings_path = _settings_path(project)
    settings = _load(settings_path)
    settings = _strip_ofa(settings)
    settings.setdefault("env", {})["OFA_SKILL_DIR"] = str(HERE)
    settings.setdefault("hooks", {})
    for event, entries in _tag_ofa(hooks_block).items():
        settings["hooks"].setdefault(event, []).extend(entries)
    _save(settings_path, settings, dry_run=dry_run)
    verb = "would install" if dry_run else "installed"
    print(f"[OFA] {verb} profile={profile} at {settings_path}")


def _uninstall(project: bool, dry_run: bool = False) -> None:
    settings_path = _settings_path(project)
    settings = _load(settings_path)
    settings = _strip_ofa(settings)
    _save(settings_path, settings, dry_run=dry_run)
    verb = "would uninstall" if dry_run else "uninstalled"
    print(f"[OFA] {verb} at {settings_path}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", action="store_true", help="install to ./.claude/settings.json")
    ap.add_argument("--uninstall", action="store_true")
    ap.add_argument("--profile", choices=["standard", "minimal"], default="standard")
    ap.add_argument("--dry-run", action="store_true", help="print planned writes without touching disk")
    args = ap.parse_args()
    if args.uninstall:
        _uninstall(args.project, dry_run=args.dry_run)
    else:
        _install(args.profile, args.project, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
