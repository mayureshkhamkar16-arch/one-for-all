#!/usr/bin/env python3
"""Install the generated agents for Claude Code and Codex (stdlib only, works on Windows, macOS and Linux).

  install.py [--claude] [--codex] [--gemini] [--copilot] [--all] [--project DIR] [--dry-run] [--force]

Default: Claude Code and Codex, user level (~/.claude/agents and ~/.codex/agents).
--gemini installs to .gemini/agents; --copilot installs to .github/agents and needs --project (repo level only).
--all selects every tool. --project DIR installs into DIR/<tool folder> instead of the home folder.
Generates dist/ first when it is missing.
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
    want_gemini, want_copilot = "--gemini" in argv, "--copilot" in argv
    if "--all" in argv:
        want_claude = want_codex = want_gemini = want_copilot = True
    if not (want_claude or want_codex or want_gemini or want_copilot):
        want_claude = want_codex = True
    if want_copilot and "--project" not in argv:
        print("error: --copilot needs --project DIR (Copilot agents live in the repository)", file=sys.stderr)
        return 2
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
    if want_gemini:
        jobs.append((ROOT / "dist" / "gemini-agents", base / ".gemini" / "agents", "*.md"))
    if want_copilot:
        jobs.append((ROOT / "dist" / "copilot-agents", base / ".github" / "agents", "*.agent.md"))
    if any(not list(s.glob(p)) for s, _, p in jobs):
        import importlib.util
        spec = importlib.util.spec_from_file_location("export_agents", ROOT / "scripts" / "export_agents.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.main([])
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
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
