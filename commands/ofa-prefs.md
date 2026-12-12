---
description: Show or change how one-for-all works for you - gates, juries, approvals, tests, the skill picker and safety - per project or for every project. Say nothing and the normal path runs.
---

Apply `$ARGUMENTS` with `python3 scripts/prefs.py` (default: `show`).

- Plain words work: `python3 scripts/prefs.py from-text "$ARGUMENTS"` (no gates, just warn, skip tests, no juries, auto approve, stop suggesting, skip the design stage, normal path).
- Exact keys: `set gates off|warn|block`, `set gate.<id> off`, `set juries off`, `set approvals auto`, `set suggest off|show|ask`, `set tests optional`, `set safety off`, `reset`.
- Add `--global` for every project (`~/.ofa/prefs.json`); without it the project file `.ofa/prefs.json` is used, which a team can commit.
- Show the result with `python3 scripts/prefs.py show` and say in one line what changed and how to undo it.
