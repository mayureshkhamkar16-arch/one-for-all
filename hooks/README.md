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

1. Resolves the skill folder absolute path and stores it as `OFA_SKILL_DIR`. Plugin installs use `CLAUDE_PLUGIN_ROOT` instead; `hooks.json` falls back between the two.
2. Reads the existing settings file (or creates one with `{}`).
3. Merges the hook entries from `hooks/hooks.json`, tagged with
 `"ofa": true` so uninstall can find them again.
4. Writes atomically (temp file + rename), making a `.bak-<unix_ts>` backup
 of the previous settings file.

Hooks shipped (standard profile):

| Event | Matcher | What it does | Blocks? |
|---|---|---|---|
| SessionStart | `.*` | Turns on the output style (reference 24) and token rules | no |
| SessionStart | `.*` | Prints a one-line resume if `.ofa/brief.md` exists | no |
| SessionStart | `.*` | `scripts/session_learn.py inject`: the trusted lessons learned from your past corrections, ranked by project and stack, inside 1200 characters | no |
| SessionStart | `.*` | `scripts/agent_bus.py summary`: one line when the team channel has open blockers, questions or handoffs | no |
| PreToolUse | `Bash` | Destructive-command guard (`rm -rf`, force push, etc.); reads the command from the hook JSON on stdin | yes, exit 2 |
| PreToolUse | `Bash\|Edit\|Write\|MultiEdit` | Compact-check nudge every 50 tool calls | no |
| PostToolUse | `Edit\|Write\|MultiEdit` | `scripts/speed.py hook`: on code files, sends N+1 calls, blocking I/O in handlers and effects without deps back to Claude to fix (other slow patterns as advice); on `.md`/`.txt` files, text-hygiene lint as advice (references/65) | code fix-level patterns: yes, via a decision reason |
| Stop | `.*` | Appends a session-end receipt to `.ofa/receipts/<date>.md` | no |
| Stop | `.*` | `scripts/session_learn.py capture`: keeps your correction sentences from this session as lessons with a confidence score (local, secrets dropped) | no |

Env toggles:

- `OFA_GUARD_ALLOW=1` - disable destructive-command guard for this session.
- `OFA_WORK_DIR=.ofa` - override the working folder (brief, receipts, counter).
- `OFA_HOOK_PROFILE=off` - short-circuit all hooks; leaves the settings file alone.
- `OFA_SPEED=off` (or a `.ofa/speed-off` file) - turn off the speed and text hook only.
- `OFA_DISABLED_HOOKS=id,id` - turn off single hooks by id and keep the rest. Ids: `style`, `resume`, `lessons`, `channel`, `guard`, `compact`, `speed`, `receipt`, `learn`.
- `OFA_SESSION_CONTEXT_MAX=4000` - cap on the characters the style hook adds at session start.
- `OFA_LESSONS_MIN`, `OFA_LESSONS_MAX`, `OFA_LESSONS_CHARS`, `OFA_RETENTION_DAYS` - lesson recall bar, count, budget and how long untrusted lessons are kept.

Hooks get the tool call as JSON on stdin (`tool_input.command`, `tool_input.file_path`); there are no per-field environment variables.

Minimal profile omits the compact-check and speed/text hooks, keeping the
destructive guard, the session-start hooks, the receipt writer and lesson capture.

Uninstall is safe: entries carrying `"ofa": true` are removed; nothing else
in your settings is touched.
