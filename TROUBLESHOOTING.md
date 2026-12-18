# Troubleshooting

Start here: `python3 ~/.claude/skills/one-for-all/scripts/doctor.py` checks the install and names the fix. `python3 ~/.claude/skills/one-for-all/scripts/ofa_manage.py list` shows every installed piece and any file that is missing or changed.

## Install

| Symptom | Cause | Fix |
|---|---|---|
| `curl: command not found` or a proxy error | no curl, or a network that blocks raw.githubusercontent.com | download the repository zip from GitHub, unzip it, run `bash install.sh` (Mac, Linux) or `.\install.ps1` (Windows) inside it |
| Windows refuses to run the script | PowerShell execution policy | run `powershell -ExecutionPolicy Bypass -File .\install.ps1` once |
| "no Python 3.8 or newer, and the private copy could not be added" in the summary | the machine has no Python and the download from GitHub failed (the `[python]` line says why) | rerun the installer, or install Python 3 from python.org first; the skill, agents and commands already work |
| `python3` is not found when a command runs | the machine uses the private copy, or Windows names it `python` | the session start tells Claude which one to use; by hand: `~/.ofa-python/bin/python3` (Windows: `~/.ofa-python/python.exe`) |
| A companion (ponytail, caveman, i-have-adhd, rtk) is missing | the download failed | the next session start tries again by itself; now: `python3 ~/.claude/skills/one-for-all/scripts/companions.py install`; the reason is in the lines it prints and in `~/.claude/.ofa-companions.log` |
| "rtk: ... is not on PATH" | rtk works by full path, but its hook calls `rtk` by name, so the hook stays off | add that folder to PATH, open a new terminal, run `python3 ~/.claude/skills/one-for-all/scripts/companions.py rtk-hook on` |
| Some files changed after an update or an edit | local edits or a partial copy | `ofa_manage.py repair` restores missing files; `repair --force` also restores changed ones; add `--dry-run` to preview |
| You want fewer agents in the agent menu | the full roster is installed | `ofa_manage.py profile core` keeps 22 everyday agents; `profile full` brings all back; the skill still runs any agent from its spec |
| Remove everything | | `ofa_manage.py uninstall --dry-run`, then `uninstall`; files move to `~/.ofa-backup/uninstall-<time>/`, only OFA hook entries leave settings.json |

## Claude Code

| Symptom | Cause | Fix |
|---|---|---|
| `/ofa-...` commands do not appear | the session started before the install | start a new session; check `ls ~/.claude/commands/ofa-*` |
| Every command appears twice (`/ofa-plan` and `/one-for-all:ofa-plan`) | 3.6.3 and older on a newer Claude Code, or both the installer and the plugin are in use | run the one-line installer again and start a new session; if the installer warns about the plugin, also run `claude plugin uninstall one-for-all@one-for-all` |
| install finished but nothing loads | `CLAUDE_CONFIG_DIR` points Claude Code at another folder and an older installer wrote to `~/.claude` | rerun the one-line installer; since 3.1.1 it installs into `CLAUDE_CONFIG_DIR` when set |
| Every prompt or command is blocked with "can't open file" | versions up to 3.6.1 shipped hook commands with a broken path | in a normal terminal (not inside Claude Code), run the one-line installer again; plugin installs: `claude plugin marketplace update one-for-all`, then `claude plugin update one-for-all@one-for-all`; then start a new session |
| Hooks do not run | hooks are not in settings, or turned off | `python3 ~/.claude/skills/one-for-all/scripts/install_hooks.py`; check that `OFA_HOOK_PROFILE` is not `off`; open `/hooks` in Claude Code to see them |
| One hook is unwanted | | `OFA_DISABLED_HOOKS=speed,compact` turns off those ids only (ids in `hooks/README.md`) |
| Session start text feels long | style and lessons text | lower `OFA_SESSION_CONTEXT_MAX` (style) and `OFA_LESSONS_CHARS` (lessons) |
| A new or compacted session forgot where you stopped | no `.ofa/handoff.md` yet (hooks not installed, or a chat AI without hooks) | Claude Code: `python3 scripts/install_hooks.py`, or `python3 scripts/handoff.py write` once; chat AIs: type `/ofa-handoff` before the session ends and paste the block into the next chat |
| The handoff is empty in Codex | the handoff script reads the Claude Code transcript format; other tools write a different one | use `/ofa-handoff` to write it once from the chat |
| Cloud session (claude.ai/code) has no skill | a cloud session does not see your computer's `~/.claude`; it loads the skills of your claude.ai account | upload the chat zip once in claude.ai (Settings, Capabilities, Skills), then use `/one-for-all <verb> <task>`; pasting the install link inside a cloud session works for that session only |

## Chat apps (Claude, ChatGPT, Gemini)

| Symptom | Cause | Fix |
|---|---|---|
| A chat AI asks you to download or upload a zip | it missed the paste-a-link flow | reply "fetch it yourself in your sandbox and hand me the finished skill"; with no code execution it reads the skill from GitHub for that chat |
| The chat sandbox cannot reach GitHub | code execution has no network access in that app or plan | the AI reads the skill from GitHub for that chat; to keep it, use the offline fallback in INSTALL.md section 3 |
| Fallback upload rejected: too many files | the plain repository zip has more than 200 files | upload `one-for-all.zip` from your Downloads folder (left by the installer) or `one-for-all-claude-ai.zip` from the latest GitHub release; it holds every file in 192 |
| ChatGPT has no Skills option | ChatGPT Skills are offered on Business, Enterprise and Edu plans | on other plans, add `SKILL.md` as the instructions of a Project and attach the reference files the task needs |
| The chat cannot run code | code execution is off in that app | the skill still works: packed files are plain text after the line `@@@OFA-FILE <path> utf-8@@@`, and the model reads them directly |

## Features

| Symptom | Fix |
|---|---|
| A learned lesson is wrong | `/ofa-lessons` then `forget <id>`; `add "<rule>"` stores the right one |
| A stage will not close: "open blocker" | `python3 scripts/agent_bus.py board` shows it; fix the cause, then `resolve --from <agent> <id>` |
| The agent scan flags something you trust | read the line it names; fix the cause rather than silencing it; quoted examples in prose are already ignored |
| A gate fails after three fix attempts | OFA stops and asks one question with options (SKILL.md "When something fails"); pick one or say stop |

Still stuck: open an issue with the `doctor.py` output (it never prints secrets) at https://github.com/mayureshkhamkar16-arch/one-for-all/issues.
