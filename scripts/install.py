#!/usr/bin/env python3
"""Install the generated agents for Claude Code and Codex (stdlib only, works on Windows, macOS and Linux).

  install.py [--claude] [--codex] [--project DIR] [--dry-run] [--force]

Default: both tools, user level (~/.claude/agents and ~/.codex/agents).
--project DIR installs into DIR/.claude/agents and DIR/.codex/agents instead.
Existing files that differ are skipped unless --force. Run export_agents.py first if you edited agents/*.md.
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main(argv):
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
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
    print(f"{copied} copied, {skipped} skipped" + (" (dry run)" if dry else ""))

    if "--no-hooks" not in argv and not dry:
        try:
            import subprocess
            hook_args = [sys.executable, "-I", str(ROOT / "scripts" / "install_hooks.py")]
            if "--project" in argv:
                hook_args += ["--project"]
            print("installing hooks (opt out with --no-hooks on install)")
            subprocess.run(hook_args, check=False)
        except Exception as e:
            print(f"hooks step skipped: {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
