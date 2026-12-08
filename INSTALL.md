# Install

one-for-all is a plain Markdown skill. Any AI assistant that can read a folder of Markdown files can use it. The slash commands and hooks are convenience layers on top; they are opt-in and everything works without them.

This guide covers the common runtimes in order of least friction.

## 0. Minimum requirement (works on any AI)

Point your assistant at the folder. That is it.

- If your assistant supports `SKILL.md`: it will auto-load.
- If it supports `AGENTS.md` (Codex, ChatGPT agent, Aider): it will auto-load.
- If it supports neither: tell it in your prompt. Example:
  > Read `~/one-for-all/SKILL.md` and follow the operating loop for this request: <your task>.

The skill lives entirely in Markdown. Scripts under `scripts/` are helpers for runtimes that can run shell or Python; they are not required for the skill to work.

## 1. Claude Code (recommended)

```bash
git clone https://github.com/<you>/one-for-all ~/.claude/skills/one-for-all
cd ~/.claude/skills/one-for-all
./install.sh
```

Start a new Claude Code session. Ten `/ofa-*` commands and five opt-in hooks become available. See `README.md` for the command list.

Preview what the installer will do without writing anything:

```bash
./install.sh --dry-run
```

Switch profiles or disable hooks:

```bash
./install.sh --minimal      # guard + session resume + stop receipt
./install.sh --no-hooks     # commands only
./install.sh --uninstall    # remove everything (safe, backed up)
```

## 2. Claude Code via plugin marketplace

If the repo is public and has `.claude-plugin/plugin.json`:

```
/plugin marketplace add https://github.com/<you>/one-for-all
/plugin install one-for-all@one-for-all
```

The plugin UI reads `plugin.json` and installs the commands and hooks for you.

## 3. Claude desktop / Claude web

Upload the folder as a skill:

1. Zip the `one-for-all` folder.
2. Open Claude, go to Settings, Skills.
3. Upload the zip.

Hooks and shell helpers do not apply on claude.ai (no local shell). The Markdown operating loop still works. Commands are not slash commands here; invoke modes by name in your prompt: "enter AUDIT mode", "enter DSA mode".

## 4. Codex / ChatGPT agent environments

1. Place the repo where your tool reads skills, for example `.agents/skills/one-for-all`.
2. Copy `AGENTS.md` into the project root.
3. Copy `dist/codex-agents/*.toml` into `.codex/agents/` or `~/.codex/agents/`.

Codex delegates to the specialist agents automatically. Shell and Python helpers run in the Codex container if present.

## 5. Cursor

Cursor reads `.cursorrules` and `AGENTS.md`. Two paths:

- **Project rules**: copy `SKILL.md` content into `.cursorrules` at the repo root.
- **Workspace skill**: drop the folder at `./.cursor/skills/one-for-all/` and reference it in your prompts.

No slash commands. Use mode names in prompts.

## 6. Aider

Aider reads `AGENTS.md` and files passed to `/add`. 

```bash
aider --read SKILL.md --read references/23-dsa.md src/*.py
```

For routine use, place `AGENTS.md` next to your code; Aider loads it automatically.

## 7. Gemini CLI, Grok, Qwen, Kiro, OpenCode, Zed, Trae, local llamas (any Markdown-aware runtime)

Clone the repo, keep it anywhere, and put this in your system prompt or tool setup:

> Read `<absolute path>/SKILL.md`. Follow the routing table and modes it defines. Load reference files on demand. Do not claim done without evidence.

Small models (3B to 8B) benefit from the LITE profile: use only `SKILL.md`, the reference the task maps to in the routing table, and the agent spec for the specialist involved. Do not preload all references.

## 8. Minimum Python

The shell helpers need Python 3.8 or newer. Check with:

```bash
python3 --version
```

If you cannot run Python, use the LITE profile (section 0) and skip the installer.

## Safety

- The installer never asks for `sudo`; it refuses to run as `root`.
- It backs up your settings file before every change, naming the backup `settings.json.bak-<unix_ts>`.
- It makes no network calls.
- It writes no telemetry.
- `--dry-run` prints every planned write without touching the disk.
- `--uninstall` is safe and only removes entries tagged `__ofa__`; nothing else in your config is touched.

Open an issue if an install step confuses you. The goal is no friction.
