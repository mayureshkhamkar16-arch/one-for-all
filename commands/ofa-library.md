---
description: Find the right playbook for a task in the 414-playbook library and load only that one; nothing is loaded until a task needs it.
---

Search the playbook library for `$ARGUMENTS` (a task in plain words, a playbook id, or a category).

1. Task words: `python3 scripts/library.py search "<task>" --top 5`; show id, path and one-line use.
2. An id: `python3 scripts/library.py show <id>` and follow that playbook for the task.
3. A category (agents, architecture, backend, data, devops, frontend, growth, media, operations, quality, security): `python3 scripts/library.py list <category>`.
4. Load at most the top two playbooks into context; name the agents their frontmatter lists.

Nothing matches: say so and fall back to the router (`python3 scripts/route.py "<task>" --explain`).
