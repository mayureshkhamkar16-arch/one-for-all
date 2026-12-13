# Hooks (opt-in)

Hooks in a skill folder do NOT auto-load. Claude Code reads hooks from your
settings file (`~/.claude/settings.json` or per-project
`.claude/settings.json`). Install the One-for-All hooks with:

```bash
python3 scripts/install_hooks.py # user-level, idempotent
python3 scripts/install_hooks.py --project # project-level (./.claude/settings.json)
python3 scripts/install_hooks.py --uninstall
```

The installer:

1. Stores the skill folder as `OFA_SKILL_DIR` and the Python it runs with as `OFA_PYTHON` in the settings `env`; every other variable there stays yours. Plugin installs use `CLAUDE_PLUGIN_ROOT` instead; `hooks.json` falls back between the two.
2. Reads the existing settings file (or creates one with `{}`).
3. Merges the hook entries from `hooks/hooks.json`, tagged with
 `"ofa": true` so uninstall can find them again.
4. Writes atomically (temp file + rename), making a `.bak-<unix_ts>` backup
 of the previous settings file.

Hooks shipped (standard profile):

| Event | Matcher | What it does | Blocks? |
|---|---|---|---|
| SessionStart | `.*` | Turns on the output style (reference 24) and token rules | no |
| SessionStart | `.*` | `scripts/session_learn.py inject`: the trusted lessons learned from your past corrections, ranked by project and stack, inside 1200 characters | no |
| SessionStart | `.*` | `scripts/agent_bus.py summary`: one line when the team channel has open blockers, questions or handoffs | no |
| PreToolUse | `Bash\|PowerShell` | Destructive-command guard (`rm -rf`, deletes of the home folder or a drive, force push, etc.); reads the command from the hook JSON on stdin | yes, exit 2 |
| PreToolUse | `Bash\|PowerShell\|Edit\|Write\|MultiEdit` | Compact-check nudge every 50 tool calls | no |
| PostToolUse | `Edit\|Write\|MultiEdit` | `scripts/speed.py hook`: on code files, sends N+1 calls, blocking I/O in handlers and effects without deps back to Claude to fix (other slow patterns as advice); on `.md`/`.txt` files, text-hygiene lint as advice (references/65) | code fix-level patterns: yes, via a decision reason |
| Stop | `.*` | Appends a session-end receipt to `.ofa/receipts/<date>.md` | no |
| Stop | `.*` | `scripts/session_learn.py capture`: keeps your correction sentences from this session as lessons with a confidence score (local, secrets dropped) | no |
| UserPromptSubmit | `*` | `scripts/prefs.py hook`: saves preferences the prompt states ("no gates", "vibe mode") and prints the active ones | no |
| UserPromptSubmit | `*` | `scripts/suggest.py hook`: offers the best agents, playbooks and commands for a new task | no |

Guard and quality hooks (`scripts/ofa_hooks.py <id>`; `python3 scripts/ofa_hooks.py list` prints them all). Safety ids follow `prefs safety`, quality ids follow the gates preference (warn prints, off skips):

| Id | Event | What it does |
|---|---|---|
| `prompt-secret` | UserPromptSubmit | warn when a prompt contains a live-looking secret |
| `secret-write` | PreToolUse Write\|Edit\|MultiEdit | block writing a secret into a tracked file |
| `weaken-guard` | PreToolUse Write\|Edit\|MultiEdit | ask before code that switches off a check (ts-ignore, skip, noqa) |
| `env-read` | PreToolUse Read | ask before reading .env files into the conversation |
| `no-verify` | PreToolUse Bash\|PowerShell | block git commit or push with --no-verify |
| `push-main` | PreToolUse Bash\|PowerShell | ask before pushing straight to main, master or production |
| `dev-server` | PreToolUse Bash\|PowerShell | stop a foreground dev server that would hang the session |
| `doc-sprawl` | PreToolUse Write | ask before creating stray SUMMARY or NOTES markdown files |
| `big-write` | PreToolUse Write | ask before writing a file over 500 KB |
| `mcp-log` | PreToolUse mcp__ | audit log of every MCP tool call in .ofa/mcp-log.jsonl |
| `format` | PostToolUse Edit\|Write\|MultiEdit | run the project's own formatter on the edited file |
| `debug-scan` | PostToolUse Edit\|Write\|MultiEdit | flag new console.log, debugger, dbg!, FIXME, lorem ipsum |
| `slop` | PostToolUse Edit\|Write\|MultiEdit | run the AI-slop scanner on edited UI files |
| `edit-track` | PostToolUse Edit\|Write\|MultiEdit | record edited files for the end-of-task checks |
| `failure-hint` | PostToolUseFailure | after 3 failures in a row, switch to root-cause debugging |
| `precompact-save` | PreCompact | save branch, changes and pipeline stage before compaction |
| `compact-restore` | SessionStart | bring the saved state and the live handoff back on compact, resume or a new session (current state only; full history stays in `.ofa/handoff.md`) |
| `resume` | SessionStart | one line each for the open brief and plan, and what past receipts suggest |
| `project-detect` | SessionStart | detect the stack once per session |
| `test-reminder` | Stop | source changed with no test changed: add or run tests (once per task) |
| `leftover-check` | Stop | debug leftovers still in edited files: clean them (once per task) |
| `handoff` | Stop | rewrite `.ofa/handoff.md` after every turn from the transcript, with no model tokens: branch, last commit, uncommitted files, last request and reply, open todos, files edited, PR links, recent commands with failures, every request verbatim; secrets redacted, git-ignored, archived per session |
| `notify` | Stop | desktop notification when a task ends (OFA_NOTIFY=1) |
| `session-summary` | SessionEnd | append a one-line session summary to .ofa/sessions.jsonl |
| `agent-contract` | SubagentStart | give every subagent you or a plugin made (OFA's own agents already carry it) the memory, token and quality contract: recall project memory first, load the minimum, verify, review, report lean |

Commands start through `hooks/py.sh`, which finds a working Python 3.8+ and exits 0 when Python or a script is missing, so a
broken install can never block a tool call. With no Python on the machine, the session-start hook downloads a private copy to
`~/.ofa-python` in the background (`OFA_NO_PYTHON=1` skips it). On Windows without Git Bash the installer writes the same hooks as direct Python
calls through `hooks/run.py`.

Codex gets the same hooks for the events it runs (`.codex-plugin/hooks.json`, generated by `scripts/export_agents.py`).

Env toggles:

- `OFA_GUARD_ALLOW=1` - disable destructive-command guard for this session.
- `OFA_WORK_DIR=.ofa` - override the working folder (brief, receipts, counter).
- `OFA_HOOK_PROFILE=off` - short-circuit all hooks; leaves the settings file alone.
- `OFA_SPEED=off` (or a `.ofa/speed-off` file) - turn off the speed and text hook only.
- `OFA_DISABLED_HOOKS=id,id` - turn off single hooks by id and keep the rest. Ids: `style`, `lessons`, `channel`, `guard`, `compact`, `speed`, `receipt`, `learn`, `prefs`, `suggest`, and every id in the table above.
- `OFA_NOTIFY=1` - desktop notification when a task ends.
- `OFA_SESSION_CONTEXT_MAX=4000` - cap on the characters the style hook adds at session start.
- `OFA_LESSONS_MIN`, `OFA_LESSONS_MAX`, `OFA_LESSONS_CHARS`, `OFA_RETENTION_DAYS` - lesson recall bar, count, budget and how long untrusted lessons are kept.

Hooks get the tool call as JSON on stdin (`tool_input.command`, `tool_input.file_path`); there are no per-field environment variables.

Minimal profile omits the compact-check and speed/text hooks, keeping the
destructive guard, the session-start hooks, the receipt writer and lesson capture.

Uninstall is safe: entries carrying `"ofa": true` are removed; nothing else
in your settings is touched.
