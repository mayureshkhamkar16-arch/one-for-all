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
| PreToolUse | `Bash` | Destructive-command guard (`rm -rf`, force push, etc.) | yes, exit 2 |
| PreToolUse | `Bash\|Edit\|Write\|MultiEdit` | Compact-check nudge every 50 tool calls | no |
| PostToolUse | `Edit\|Write\|MultiEdit` | Text-hygiene lint on `.md`/`.txt` edits | no, warns |
| Stop | `.*` | Appends a session-end receipt to `.ofa/receipts/<date>.md` | no |

Env toggles:

- `OFA_GUARD_ALLOW=1` - disable destructive-command guard for this session.
- `OFA_WORK_DIR=.ofa` - override the working folder (brief, receipts, counter).
- `OFA_HOOK_PROFILE=off` - short-circuit all hooks; leaves the settings file alone.

Minimal profile omits the compact-check and text-lint hooks, keeping only the
destructive guard, the session-start banner, and the receipt writer.

Uninstall is safe: entries carrying `"ofa": true` are removed; nothing else
in your settings is touched.
