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
import re
import shlex
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
HOOK_FILE = HERE / "hooks" / "hooks.json"
PYTHON = getattr(sys, "_base_executable", None) or sys.executable  # not a virtualenv that may be deleted
OFA_TAG = "__ofa__"
OFA_ENV = ("OFA_SKILL_DIR", "OFA_PYTHON")


def _settings_path(project: bool) -> Path:
    if project:
        return Path.cwd() / ".claude" / "settings.json"
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser() / "settings.json"  # Claude Code reads CLAUDE_CONFIG_DIR when set


def _load(p: Path) -> dict:
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8-sig") or "{}")  # Notepad saves a BOM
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
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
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
    env = settings.get("env")
    if isinstance(env, dict):  # the user's own variables live here too: take out only ours
        ours = [k for k in OFA_ENV if env.pop(k, None) is not None]
        if ours and not env:
            del settings["env"]
    return settings


def _has_sh() -> bool:
    """Claude Code runs hook commands in sh, or in Git Bash on Windows; without Git Bash it uses PowerShell."""
    if os.name != "nt":
        return True
    git = shutil.which("git")
    roots = [Path(git).resolve().parent.parent] if git else []
    roots += [Path(os.environ[v]) / "Git" for v in ("ProgramFiles", "ProgramFiles(x86)") if os.environ.get(v)]
    if os.environ.get("LOCALAPPDATA"):
        roots.append(Path(os.environ["LOCALAPPDATA"]) / "Programs" / "Git")
    custom = os.environ.get("CLAUDE_CODE_GIT_BASH_PATH")
    return bool(custom and Path(custom).is_file()) or any((r / "bin" / "bash.exe").is_file() for r in roots)


def _without_shell(hooks_block: dict) -> dict:
    """The same hooks started directly with Python."""
    out: dict = {}
    for event, entries in hooks_block.items():
        for entry in entries:
            hooks = []
            for h in entry["hooks"]:
                m = re.search(r"in \*,([\w-]+),\*\) ;; \*\) sh \"[^\"]+/hooks/py\.sh\" (.+?) ;; esac$", h["command"])
                args = ["-X", "utf8", str(HERE / "hooks" / "run.py"), m.group(1), *shlex.split(m.group(2))]
                hooks.append({**h, "command": PYTHON, "args": args})
            out.setdefault(event, []).append({**entry, "hooks": hooks})
    return out


def _install(profile: str, project: bool, dry_run: bool = False) -> None:
    hook_defs = json.loads(HOOK_FILE.read_text(encoding="utf-8"))
    hooks_block = hook_defs.get("hooks", {})
    if profile == "minimal":
        keep_matchers = {"SessionStart": [".*"], "PreToolUse": ["Bash|PowerShell"], "Stop": [".*"]}
        trimmed: dict = {}
        for event, entries in hooks_block.items():
            keep = keep_matchers.get(event)
            if not keep:
                continue
            trimmed[event] = [e for e in entries if e.get("matcher") in keep]
            if not trimmed[event]:
                del trimmed[event]
        hooks_block = trimmed

    if not _has_sh():
        hooks_block = _without_shell(hooks_block)

    settings_path = _settings_path(project)
    settings = _load(settings_path)
    settings = _strip_ofa(settings)
    settings.setdefault("env", {}).update(OFA_SKILL_DIR=str(HERE), OFA_PYTHON=PYTHON)
    settings.setdefault("hooks", {})
    for event, entries in _tag_ofa(hooks_block).items():
        settings["hooks"].setdefault(event, []).extend(entries)
    _save(settings_path, settings, dry_run=dry_run)
    verb = "would install" if dry_run else "installed"
    print(f"[OFA] {verb} profile={profile} at {settings_path}")
    try:
        plugins = json.loads((settings_path.parent / "plugins" / "installed_plugins.json").read_text(encoding="utf-8"))["plugins"]
    except (OSError, ValueError, KeyError):
        plugins = {}
    if "one-for-all@one-for-all" in plugins:
        print("[OFA] WARNING: one-for-all is also installed as a plugin, so everything loads twice. "
              "Keep this install and run: claude plugin uninstall one-for-all@one-for-all")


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
