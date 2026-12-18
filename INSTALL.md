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

One line (macOS, Linux, WSL):

```bash
curl -sSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh | bash
```

Or from a clone:

```bash
git clone https://github.com/mayureshkhamkar16-arch/one-for-all ~/.claude/skills/one-for-all
cd ~/.claude/skills/one-for-all
./install.sh
```

The same line also installs the skill for every other AI tool it finds: Codex and Gemini CLI (`~/.agents/skills/one-for-all`, plus the Codex agents in `~/.codex/agents/`), Cursor (`~/.cursor/skills/`), GitHub Copilot (`~/.copilot/skills/`), OpenCode (`~/.config/opencode/skills/`), Qwen Code (`~/.qwen/skills/` plus the commands in `~/.qwen/commands/`), Hermes (`~/.hermes/skills/`), and Kimi Code, OpenClaw, CodeBuddy and Qoder, which read `~/.agents/skills/`. Rerun it after installing a new tool. Old copies move to `~/.ofa-backup/`, never into a skills folder, so no tool loads the skill twice. Windows: `iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex` does the same.

Start a new Claude Code session. You get 106 `/ofa-*` commands, the standard hooks, and the output style (combo by default) switched on at session start. The installer also fetches the companion skills ponytail, caveman and i-have-adhd from GitHub at pinned commits, plus the rtk token compressor; offline, the next session start tries again and OFA uses its bundled styles until then.

Preview what the installer will do without writing anything:

```bash
./install.sh --dry-run
```

Switch profiles or disable parts:

```bash
./install.sh --minimal         # guard + session resume + stop receipt
./install.sh --no-hooks        # commands only
./install.sh --no-companions   # skip ponytail, caveman, i-have-adhd (or OFA_NO_COMPANIONS=1)
./install.sh --uninstall       # remove everything (safe, backed up)
```

After any install, manage it from the installed skill (works the same for curl, PowerShell, npm and clone installs):

```bash
python3 ~/.claude/skills/one-for-all/scripts/ofa_manage.py list        # what is installed, what changed
python3 ~/.claude/skills/one-for-all/scripts/ofa_manage.py repair      # restore missing files (--force: changed ones too)
python3 ~/.claude/skills/one-for-all/scripts/ofa_manage.py profile core  # 22 everyday agents; profile full brings all back
python3 ~/.claude/skills/one-for-all/scripts/ofa_manage.py uninstall   # moves everything to ~/.ofa-backup first
```

Gemini CLI: when `~/.gemini` exists, the installers also write every `/ofa-*` command as `~/.gemini/commands/ofa-*.toml`. Problems: [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

## 2. Claude Code via plugin marketplace

```
/plugin marketplace add mayureshkhamkar16-arch/one-for-all
/plugin install one-for-all@one-for-all
```

The plugin brings the skill, commands, agents and hooks. Plugins run no install script, so the first session start fetches the companion skills and rtk in the background (once an hour at most until they are present; log in `~/.claude/.ofa-companions.log`). They load from the next session. `OFA_NO_COMPANIONS=1` opts out.

## 3. Claude desktop / Claude web, ChatGPT, Gemini (and any chat AI)

Paste this one line into the chat, the same line as every other AI:

```text
install this skill https://github.com/mayureshkhamkar16-arch/one-for-all
```

You never download or unzip anything. With code execution on, the AI fetches the skill in its own sandbox, rebuilds and checks every file, and hands you the finished skill: save it once (Claude: one click, or Settings, Capabilities, Skills; ChatGPT: Skills under Plugins; Gemini: the Skills page) and it stays for every chat on that account. Without code execution, or where the sandbox cannot reach GitHub, the AI reads the skill straight from GitHub for that conversation.

Install once, use everywhere: a skill saved in your Claude account works in every chat on every device, and also loads in Claude Code in the terminal (signed in with that account, v2.1.273 or later) and in Claude Code cloud sessions. A skill installed only in Claude Code never appears in chat, so paste the line once in a Claude chat and save the skill it hands you: that one save is the only manual step.

claude.ai accepts at most 200 files per skill zip and OFA has over 1,200, and drops archives inside the upload, so use the claude.ai build (192 files): SKILL.md, `unpack.py`, `MANIFEST.txt`, `references/` and `agents/` as real files, and 5 plain-text packs that hold every other file of the repository. At the start of each conversation Claude runs `unpack.py` by itself: it rebuilds the full skill in `/tmp/one-for-all` byte for byte and checks every file against the SHA-256 manifest (`N/N files verified`). Nothing is cut, and you never unpack anything yourself.

Fallback only, when a chat cannot reach GitHub at all: every installer in this guide leaves the same build as `one-for-all.zip` in your Downloads folder, the latest release carries it as [`one-for-all-claude-ai.zip`](https://github.com/mayureshkhamkar16-arch/one-for-all/releases/latest/download/one-for-all-claude-ai.zip), and `python3 scripts/build_claude_ai.py` builds it. Remove an older one-for-all in Settings, Capabilities, Skills, then upload it there.

Hooks and shell helpers do not apply on claude.ai (no local shell). The style is on whenever the skill is loaded; to keep it on in every chat, paste this once into Settings, Profile, personal preferences (or a Project's instructions):

```text
Use the one-for-all combo style in every reply: answer first, in one line. Max five bullets per section, max three sections. Numbers over adverbs, tables over paragraphs, diff-only for code. Smallest complete change: reuse existing code, no "for later" code. No filler openers, no summaries. End with one "skipped" line and one "risk" line. Never compress deliverables such as code, docs or legal text.
```

 Run any command through the skill: `/one-for-all go build me a landing page`, `/one-for-all audit`, `/one-for-all dsa <problem>`; or name the mode in your prompt: "enter AUDIT mode". Upload the companion skills separately if you want them.

## 4. Codex / ChatGPT agent environments

Codex plugin (native, like the Claude Code plugin; brings the skill and the hooks):

```bash
codex plugin marketplace add mayureshkhamkar16-arch/one-for-all
codex plugin add one-for-all@one-for-all
```

Codex reads `.codex-plugin/plugin.json`, which `scripts/export_agents.py` generates from the Claude manifest so the two never drift. For the specialist agents too, use the one-line installer (section 1); it does all of the steps below when `~/.codex` exists. By hand:

1. Place the repo where your tool reads skills, for example `.agents/skills/one-for-all`.
2. Copy `AGENTS.md` into the project root.
3. Copy `dist/codex-agents/*.toml` into `.codex/agents/` or `~/.codex/agents/`.

Codex delegates to the specialist agents automatically. Shell and Python helpers run in the Codex container if present.

## 5. Cursor

The one-line installer (section 1) puts the skill in `~/.cursor/skills/one-for-all` when `~/.cursor` exists. Cursor also reads `.cursorrules` and `AGENTS.md`. Two paths:

- **Project rules**: copy `SKILL.md` content into `.cursorrules` at the repo root.
- **Workspace skill**: drop the folder at `./.cursor/skills/one-for-all/` and reference it in your prompts.

No slash commands. Use mode names in prompts.

## 6. Aider

Aider reads `AGENTS.md` and files passed to `/add`. 

```bash
aider --read SKILL.md --read references/23-dsa.md src/*.py
```

For routine use, place `AGENTS.md` next to your code; Aider loads it automatically.

## 7. Grok, Kiro, Zed, Trae, local llamas (any Markdown-aware runtime)

Clone the repo, keep it anywhere, and put this in your system prompt or tool setup:

> Read `<absolute path>/SKILL.md`. Follow the routing table and modes it defines. Load reference files on demand. Do not claim done without evidence.

Small models (3B to 8B) benefit from the LITE profile: use only `SKILL.md`, the reference the task maps to in the routing table, and the agent spec for the specialist involved. Do not preload all references.

## 8. Minimum Python

The scripts and hooks need Python 3.8 or newer. You do not have to install it: when the machine has none, the installers download a private copy (CPython from python-build-standalone, pinned in `scripts/python_pins.txt` and checked by SHA-256) into `~/.ofa-python`. It needs no admin rights and leaves your PATH and any system Python alone. Plugin installs do the same at the first session start (on Windows this needs Git Bash). `OFA_NO_PYTHON=1` skips it; to remove it, delete the folder.

In this guide, replace `python3` with `~/.ofa-python/bin/python3` (Windows: `~/.ofa-python/python.exe`) if you have no other Python. If nothing can be downloaded, use the LITE profile (section 0).

## Safety

- The installer never asks for `sudo`; it refuses to run as `root`.
- It backs up your settings file before every change, naming the backup `settings.json.bak-<unix_ts>`.
- It downloads only from GitHub: the skill, the companions at pinned versions and, when Python is missing, the private Python. `OFA_OFFLINE=1` skips the last two.
- It writes no telemetry.
- `--dry-run` prints every planned write without touching the disk.
- `--uninstall` is safe and only removes entries tagged `__ofa__`; nothing else in your config is touched.

Open an issue if an install step confuses you. The goal is no friction.
