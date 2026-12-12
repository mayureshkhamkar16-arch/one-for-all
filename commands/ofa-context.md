---
description: Keep the agent's context lean: fix the project rules file, load only the spec section and files a task needs, and hand off at clean boundaries before the window fills.
---

Run the `context-curator` agent on `$ARGUMENTS` (a task, or "audit" for the project's rules files).

1. Audit CLAUDE.md, AGENTS.md and similar rules files: stale facts, duplicates, vague rules; propose exact edits.
2. For a task: name the spec section and the smallest file set it needs; load nothing else.
3. `python3 scripts/compact_check.py` prints a warning once this session should compact (silent before that); hand off with a short state note at a task boundary, not mid-change.
4. On a failure, feed back the exact error line, not the whole log (`/ofa-squeeze` for large output).
