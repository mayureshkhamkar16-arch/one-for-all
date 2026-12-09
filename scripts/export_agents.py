#!/usr/bin/env python3
"""Generate Claude Code subagents and Codex custom agents from agents/*.md (single source of truth).

  export_agents.py [--claude DIR] [--codex DIR] [--gemini DIR] [--copilot DIR] [--check]

Defaults: --claude dist/claude-agents  --codex dist/codex-agents  --gemini dist/gemini-agents  --copilot dist/copilot-agents
Copy the results to .claude/agents (or ~/.claude/agents) and .codex/agents (or ~/.codex/agents).
Dist folders are used because some skill sync tools strip dot-directories.
orchestrator.md is not exported: the main session (Claude Code skill or Codex with AGENTS.md) is the
orchestrator, because subagents cannot spawn further subagents. README.md is skipped.
--check exits 1 when generated files differ from the sources (use in CI).
Claude Code format: Markdown with YAML frontmatter (name, description, tools, model).
Codex format: TOML with name, description, developer_instructions.
Gemini CLI format: Markdown with name, description, kind (tools and model omitted, so the agent inherits both); copy to .gemini/agents.
GitHub Copilot format: <name>.agent.md with description and name (tools omitted, so all tools are enabled); copy to .github/agents.
Both formats were checked against the vendor docs in 2026-12; re-check them when the vendor changes its schema.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"README.md", "orchestrator.md"}


def split(md):
    if not md.startswith("---\n"):
        raise ValueError("missing frontmatter")
    head, _, body = md[4:].partition("\n---\n")
    meta = {}
    for line in head.splitlines():
        if ":" in line:
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
    return meta, body.lstrip("\n")


def with_brain(body):
    """Prepend the shared master-brain block so exported agents carry the core rule on their own."""
    brain = (ROOT / "agents" / "common" / "brain.md").read_text(encoding="utf-8")
    return brain.rstrip("\n") + "\n\n" + body


def claude_md(meta, body):
    desc = json.dumps(meta["description"], ensure_ascii=False)
    return (f"---\nname: {meta['name']}\ndescription: {desc}\ntools: {meta.get('tools', 'Read, Grep, Glob')}\n"
            f"model: {meta.get('model', 'inherit')}\n---\n{body}")


def toml_str(s):
    if "'''" not in s and "\r" not in s:
        return "'''\n" + s + ("" if s.endswith("\n") else "\n") + "'''"
    return json.dumps(s, ensure_ascii=False)


def codex_toml(meta, body):
    return (f"name = {json.dumps(meta['name'])}\n"
            f"description = {json.dumps(meta['description'], ensure_ascii=False)}\n"
            f"developer_instructions = {toml_str(body)}\n")


def gemini_md(meta, body):
    desc = json.dumps(meta["description"], ensure_ascii=False)
    return f"---\nname: {meta['name']}\ndescription: {desc}\nkind: local\n---\n{body}"


def copilot_md(meta, body):
    desc = json.dumps(meta["description"], ensure_ascii=False)
    if len(body) > 30000:
        raise ValueError(f"{meta['name']}: Copilot agent body is {len(body)} characters, limit is 30000")
    return f"---\ndescription: {desc}\nname: {meta['name']}\n---\n{body}"


def main(argv):
    claude_dir, codex_dir, check = ROOT / "dist" / "claude-agents", ROOT / "dist" / "codex-agents", False
    gemini_dir, copilot_dir = ROOT / "dist" / "gemini-agents", ROOT / "dist" / "copilot-agents"
    i = 0
    while i < len(argv):
        if argv[i] == "--claude":
            claude_dir = Path(argv[i + 1]); i += 1
        elif argv[i] == "--codex":
            codex_dir = Path(argv[i + 1]); i += 1
        elif argv[i] == "--gemini":
            gemini_dir = Path(argv[i + 1]); i += 1
        elif argv[i] == "--copilot":
            copilot_dir = Path(argv[i + 1]); i += 1
        elif argv[i] == "--check":
            check = True
        else:
            print(f"error: unknown option {argv[i]}", file=sys.stderr)
            return 2
        i += 1
    # claude and codex ship by default; gemini and copilot are generated on demand (to keep the
    # shipped file count small) - processed only when their dir already exists or a flag asks.
    do_gemini = gemini_dir.exists() or "--gemini" in argv
    do_copilot = copilot_dir.exists() or "--copilot" in argv
    drift, wrote = [], 0
    for src in sorted((ROOT / "agents").glob("*.md")):
        if src.name in SKIP:
            continue
        meta, body = split(src.read_text(encoding="utf-8"))
        body = with_brain(body)
        if meta.get("name") != src.stem:
            print(f"error: {src.name}: name must equal the file stem", file=sys.stderr)
            return 2
        targets = [
            (claude_dir / src.name, claude_md(meta, body)),
            (codex_dir / f"{src.stem}.toml", codex_toml(meta, body)),
        ]
        if do_gemini:
            targets.append((gemini_dir / src.name, gemini_md(meta, body)))
        if do_copilot:
            targets.append((copilot_dir / f"{src.stem}.agent.md", copilot_md(meta, body)))
        for path, text in targets:
            if check:
                if not path.is_file() or path.read_text(encoding="utf-8") != text:
                    drift.append(str(path))
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
                wrote += 1
    if check:
        if drift:
            print("out of date:\n  " + "\n  ".join(drift), file=sys.stderr)
            return 1
        print("agents export is up to date")
        return 0
    print(f"wrote {wrote} files")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
