#!/usr/bin/env python3
"""Install OFA for Claude Code and Codex: agents, slash commands, hooks, companion skills (stdlib only, any OS).

  install.py [--claude] [--codex] [--project DIR] [--dry-run] [--force] [--no-hooks] [--no-companions] [--stable]

Default: both tools, user level (~/.claude/agents and ~/.codex/agents).
--stable first copies the skill to ~/.claude/skills/one-for-all and installs from there (used by `npx`,
whose cache folder can vanish and would leave the hooks pointing nowhere).
--project DIR installs into DIR/.claude/agents and DIR/.codex/agents instead.
Existing files that differ are skipped unless --force. Run export_agents.py first if you edited agents/*.md.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


SKILL_HOME = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser() / "skills" / "one-for-all"  # Claude Code reads CLAUDE_CONFIG_DIR when set


def stable_copy(argv):
    """Copy this tree to SKILL_HOME (old copy kept in ~/.ofa-backup) and rerun the install from there."""
    rest = [a for a in argv if a != "--stable"]
    if SKILL_HOME.exists() and ROOT == SKILL_HOME.resolve():
        return main(rest)
    if "--dry-run" in argv:
        print(f"would copy {ROOT} -> {SKILL_HOME}")
        return main(rest)
    # Outside the skills folder: a backup inside it loads as a second skill with the same name.
    bak = Path.home() / ".ofa-backup" / "claude" / "one-for-all"
    if SKILL_HOME.exists():
        shutil.rmtree(bak, ignore_errors=True)
        bak.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(SKILL_HOME), str(bak))
    shutil.copytree(ROOT, SKILL_HOME, ignore=shutil.ignore_patterns(".git", "node_modules", "__pycache__"))
    print(f"skill copied to {SKILL_HOME}")
    code = subprocess.run([sys.executable, "-I", str(SKILL_HOME / "scripts" / "install.py"), *rest]).returncode
    # `ofa_manage.py record` does this too, but a --project install does not call it.
    (SKILL_HOME / ".claude-plugin" / "plugin.json").unlink(missing_ok=True)
    shutil.rmtree(SKILL_HOME / ".codex-plugin" / "skills", ignore_errors=True)
    return code


def main(argv):
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    if "--stable" in argv:
        return stable_copy(argv)
    want_claude, want_codex = "--claude" in argv, "--codex" in argv
    if not (want_claude or want_codex):
        want_claude = want_codex = True
    dry, force = "--dry-run" in argv, "--force" in argv
    base = Path.home()
    if "--project" in argv:
        i = argv.index("--project")
        if i + 1 >= len(argv):
            print("error: --project needs a directory", file=sys.stderr)
            return 2
        base = Path(argv[i + 1]).expanduser()
        if not base.is_dir():
            print(f"error: not a directory: {base}", file=sys.stderr)
            return 2
    jobs = []
    if want_claude:
        jobs.append((ROOT / "dist" / "claude-agents", base / ".claude" / "agents", "*.md"))
    if want_codex:
        jobs.append((ROOT / "dist" / "codex-agents", base / ".codex" / "agents", "*.toml"))
    copied = skipped = 0
    for src, dest, pat in jobs:
        files = sorted(src.glob(pat))
        if not files:
            print(f"error: nothing in {src}; run scripts/export_agents.py", file=sys.stderr)
            return 3
        for f in files:
            target = dest / f.name
            if target.exists() and target.read_bytes() != f.read_bytes() and not force:
                print(f"skip (differs, use --force): {target}")
                skipped += 1
                continue
            print(("would copy " if dry else "copy ") + f"{f.name} -> {target}")
            if not dry:
                dest.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, target)
            copied += 1
    print(f"{copied} copied, {skipped} skipped" + (" (dry run)" if dry else ""), flush=True)

    if dry:
        return 0
    project = ["--project"] if "--project" in argv else []
    steps = [("commands", ["install_commands.py", *project])]
    if "--no-hooks" not in argv:
        steps.append(("hooks (opt out with --no-hooks)", ["install_hooks.py", *project]))
    if "--no-companions" not in argv and os.environ.get("OFA_NO_COMPANIONS") != "1":
        steps.append(("companion skills (opt out with --no-companions)", ["companions.py", "install"]))
    if not project:
        # Chat app skills (Claude, ChatGPT, Gemini) can only be added by upload, so leave the ready file where the user looks.
        chat_dir = Path.home() / "Downloads" if (Path.home() / "Downloads").is_dir() else Path.home()
        steps.append(("chat app skill zip (Claude, ChatGPT, Gemini)", ["build_claude_ai.py", str(chat_dir / "one-for-all.zip")]))
    if not project:
        if os.environ.get("OFA_AGENTS") == "core":
            steps.append(("core agent profile (OFA_AGENTS=core)", ["ofa_manage.py", "profile", "core"]))
        steps.append(("install record for list, repair and uninstall", ["ofa_manage.py", "record"]))
    for label, (script, *args) in steps:
        print(f"installing {label}", flush=True)
        try:
            # --project installers write to ./.claude, so run them inside the project, not the caller's folder.
            subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / script), *args], check=False,
                           cwd=base if project else None)
        except OSError as e:
            print(f"{label} skipped: {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
