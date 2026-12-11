---
description: Manage the installed suite - list what is installed, repair changed or missing files, switch the agent profile, ask which commands fit a task, or uninstall with a backup.
---

Manage the install for `$ARGUMENTS` (list, repair, profile core|full, consult "<task>", uninstall; default: list).

1. `python3 scripts/ofa_manage.py list` shows every installed folder with counts and changed or missing files.
2. `repair` restores missing files; `repair --force` also restores files you changed. Add `--dry-run` to preview.
3. `profile core` keeps 22 everyday agents; `profile full` brings all agents back. `consult "<task>"` prints the route plan and the best five commands.
4. `uninstall --dry-run` first, then `uninstall`: files move to `~/.ofa-backup/uninstall-<time>/` and only OFA hook entries are removed.
