#!/usr/bin/env python3
"""Generate Claude Code subagents and Codex custom agents from agents/*.md (single source of truth).

  export_agents.py [--claude DIR] [--codex DIR] [--check]

Defaults: --claude dist/claude-agents  --codex dist/codex-agents
Copy the results to .claude/agents (or ~/.claude/agents) and .codex/agents (or ~/.codex/agents).
Dist folders are used because some skill sync tools strip dot-directories.
orchestrator.md is not exported: the main session (Claude Code skill or Codex with AGENTS.md) is the
orchestrator, because subagents cannot spawn further subagents. README.md is skipped.
--check exits 1 when generated files differ from the sources (use in CI).
Claude Code format: Markdown with YAML frontmatter (name, description, tools, model).
Codex format: TOML with name, description, developer_instructions.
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
    brain = (ROOT / "templates" / "agent-brain.md").read_text(encoding="utf-8")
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


CODEX_EVENTS = ("SessionStart", "PreToolUse", "PostToolUse", "UserPromptSubmit", "Stop")


def codex_plugin_files(claude):
    keys = ("name", "version", "description", "author", "homepage", "repository", "license")
    manifest = {k: claude[k] for k in keys if k in claude}
    manifest.update({"skills": "./.codex-plugin/skills", "hooks": "./.codex-plugin/hooks.json"})
    # Codex runs only these hook events; the other events stay Claude Code only
    hooks = json.loads((ROOT / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
    for hook in (h for groups in hooks.values() for g in groups for h in g["hooks"]):
        hook.pop("onFailure", None)  # Claude Code only
    codex_hooks = {"hooks": {e: v for e, v in hooks.items() if e in CODEX_EVENTS}}
    head = (ROOT / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[0]
    entry = (head + "\n---\n\nThis is the Codex entry of the one-for-all plugin. The full skill is `SKILL.md` at the plugin root, three "
             "folders up from this file. Read it now and follow it. Every path it names (`scripts/`, `references/`, "
             "`agents/`, `commands/`) is relative to that plugin root, so run scripts from there, for example "
             "`python3 <plugin root>/scripts/route.py \"<request>\"`.\n")
    base = ROOT / ".codex-plugin"
    return ((base / "plugin.json", json.dumps(manifest, indent=2) + "\n"),
            (base / "skills" / "one-for-all" / "SKILL.md", entry),
            (base / "hooks.json", json.dumps(codex_hooks, indent=2) + "\n"))


def main(argv):
    claude_dir, codex_dir, check = ROOT / "dist" / "claude-agents", ROOT / "dist" / "codex-agents", False
    i = 0
    while i < len(argv):
        if argv[i] == "--claude":
            claude_dir = Path(argv[i + 1]); i += 1
        elif argv[i] == "--codex":
            codex_dir = Path(argv[i + 1]); i += 1
        elif argv[i] == "--check":
            check = True
        else:
            print(f"error: unknown option {argv[i]}", file=sys.stderr)
            return 2
        i += 1
    drift, wrote = [], 0
    for src in sorted((ROOT / "agents").glob("*.md")):
        if src.name in SKIP:
            continue
        meta, body = split(src.read_text(encoding="utf-8"))
        body = with_brain(body)
        if meta.get("name") != src.stem:
            print(f"error: {src.name}: name must equal the file stem", file=sys.stderr)
            return 2
        for path, text in ((claude_dir / src.name, claude_md(meta, body)), (codex_dir / f"{src.stem}.toml", codex_toml(meta, body))):
            if check:
                if not path.is_file() or path.read_text(encoding="utf-8") != text:
                    drift.append(str(path))
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
                wrote += 1
    # Claude Code loads every .md under agents/ (README, common/) unless plugin.json lists the agents.
    plugin = ROOT / ".claude-plugin" / "plugin.json"
    if claude_dir == ROOT / "dist" / "claude-agents" and plugin.is_file():
        data = json.loads(plugin.read_text(encoding="utf-8"))
        want = [f"./dist/claude-agents/{s.name}" for s in sorted((ROOT / "agents").glob("*.md")) if s.name not in SKIP]
        if data.get("agents") != want:
            if check:
                drift.append(str(plugin))
            else:
                data["agents"] = want
                plugin.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
                wrote += 1
    # Codex reads .codex-plugin/plugin.json before .claude-plugin/ and refuses the skill path "./", so it gets its own
    # manifest and a short entry skill. The entry sits in a hidden folder, which Codex skips when it scans ~/.agents/skills.
    # OpenCode does not skip it, so the installers leave the entry out of every skills folder.
    if plugin.is_file():
        for path, text in codex_plugin_files(json.loads(plugin.read_text(encoding="utf-8"))):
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
