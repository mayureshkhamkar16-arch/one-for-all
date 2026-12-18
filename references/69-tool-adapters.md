# 69. AI tool adapters: tiers, paths, sources

One table in `scripts/adapters.py` (`ADAPTERS`) drives every per-tool copy, `--list`, dry-run, uninstall and doctor.
This page is its evidence: every path below was read on the as_of date in the tool's official docs or source,
or it says UNVERIFIED. An UNVERIFIED tool gets no automatic writes, only a one-line manual step.
Re-check rows older than 90 days before you change a path.

## Tiers

| tier | means | what OFA ships there | fallback |
|---|---|---|---|
| A | hooks, slash commands, sub-agents and skills are documented | skill folder, `ofa-*` commands, agent files where the tool has a user folder for them | the skill alone still routes every task |
| B | rules or instructions file plus skills or custom commands, no file-based hooks | skill folder (skills show as `/` commands) | ask the tool to "use the one-for-all skill" |
| C | instructions file only | nothing written; one manual line points the tool's own config at `SKILL.md` | paste `SKILL.md` or upload the chat zip |
| ? | not re-read on as_of, or no official source reachable | KEPT: the path earlier releases shipped; UNVERIFIED: nothing | chat zip, or paste `SKILL.md` |

## Ownership rules (every tool)
- OFA writes only: the `one-for-all` skill folder, `ofa-*` command files, and the agent files it ships. Nothing else.
- A file already at one of those paths that OFA did not write is copied to `~/.one-for-all/foreign/` before the write and put back on uninstall.
- OFA never writes a user's rules or config files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `QWEN.md`, `.aider.conf.yml`, `.cursorrules`, ...). Claude Code hooks go through `scripts/install_hooks.py`, which tags its entries `__ofa__`, backs the file up into `~/.one-for-all/backup/` first and restores the user's exact bytes on uninstall.
- Links are never followed: a link at an OFA path stops the install with a message.

## Per tool (as_of 2026-12-18)

| id | tool | tier | skills (user) | commands (user) | agents (user) | hooks | status | source |
|---|---|---|---|---|---|---|---|---|
| `claude-code` | Claude Code | A | `~/.claude/skills/` (`$CLAUDE_CONFIG_DIR` when set) | `~/.claude/commands/` (Markdown) | `~/.claude/agents/` | `settings.json` | VERIFIED (user commands folder: KEPT) | https://code.claude.com/docs/en/skills, /hooks, /sub-agents, /memory |
| `codex` | Codex CLI | A (provisional) | `~/.agents/skills/` | UNVERIFIED | `~/.codex/agents/*.toml` (KEPT) | `hooks.json` or `config.toml` (not written) | PARTIAL | https://raw.githubusercontent.com/openai/codex/main/codex-rs/skills/src/lib.rs, codex-rs/core/config.schema.json |
| `gemini` | Gemini CLI | A | `~/.agents/skills/` | `~/.gemini/commands/*.toml` (`prompt` required, `{{args}}`) | not written | `settings.json` (not written) | VERIFIED | https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/cli/custom-commands.md, docs/cli/skills.md |
| `copilot` | GitHub Copilot (VS Code agent, CLI) | A | `~/.copilot/skills/` | via skills (prompt files are deprecated) | not written | `~/.copilot/hooks/` (not written) | VERIFIED | https://raw.githubusercontent.com/microsoft/vscode-docs/main/docs/agents/reference/agent-skills-reference.md, https://raw.githubusercontent.com/github/docs/main/content/copilot/how-tos/copilot-cli/customize-copilot/add-skills.md |
| `qwen` | Qwen Code | A | `~/.qwen/skills/` | `~/.qwen/commands/*.md` | not written | `settings.json` (not written) | VERIFIED | https://raw.githubusercontent.com/QwenLM/qwen-code/main/docs/users/features/skills.md, features/commands.md |
| `kiro` | Kiro | A (features named in README) | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | https://raw.githubusercontent.com/kirodotdev/Kiro/main/README.md |
| `cline` | Cline | B | `~/.cline/skills/` | via skills | UNVERIFIED | code plugins only (not written) | VERIFIED | https://raw.githubusercontent.com/cline/cline/main/docs/customization/skills.mdx |
| `zed` | Zed | B | `~/.agents/skills/` | via skills | none | none documented | VERIFIED | https://raw.githubusercontent.com/zed-industries/zed/main/docs/src/ai/skills.md |
| `aider` | Aider | C | none | none | none | none | VERIFIED (manual line only) | https://raw.githubusercontent.com/Aider-AI/aider/main/aider/website/docs/usage/conventions.md |
| `cursor` | Cursor | ? | `~/.cursor/skills/` | UNVERIFIED | UNVERIFIED | UNVERIFIED | KEPT (docs host unreachable on as_of) | UNVERIFIED |
| `opencode` | OpenCode | ? | `~/.config/opencode/skills/` | UNVERIFIED | UNVERIFIED | UNVERIFIED | KEPT | UNVERIFIED |
| `windsurf` | Windsurf | ? | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| `trae` | Trae | ? | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED |
| `hermes` | Hermes | ? | `~/.hermes/skills/` | none | none | none | KEPT | UNVERIFIED |
| `agent-skills` | Shared Agent Skills folder (Kimi Code, OpenClaw, CodeBuddy, Qoder, others that read it) | ? | `~/.agents/skills/` | none | none | none | KEPT | https://raw.githubusercontent.com/agentskills/agentskills/main/docs/specification.mdx (format only) |

Agent Skills format (all skill folders): `name` 1 to 64 chars of `[a-z0-9-]`, equal to the folder name; `description` 1 to 1024 chars; the chat app accepts only `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools` (checked by the self swarm contract group).

## Companions per tier
Each companion asks for its own consent and is skipped when declined or offline.
- rtk (token compressor, `scripts/companions.py`): binary on every tier; its hook (`rtk init -g`) only for Claude Code and only with `--rtk-hook`. Missing rtk: `scripts/token_saver.py` stays on.
- Style skills (ponytail, caveman, i-have-adhd): copied into the Claude Code skills folder; other tiers use the styles bundled in this skill.

## Commands
```
python3 scripts/adapters.py list
python3 scripts/adapters.py plan [--tool ID ...]        dry run: every file per tool
python3 scripts/adapters.py install|uninstall|doctor [--tool ID ...]
python3 scripts/doctor.py --install                     every component plus every tool, one fix per FAIL
```
