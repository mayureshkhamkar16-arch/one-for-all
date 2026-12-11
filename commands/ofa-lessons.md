---
description: Review, add, trust or forget the lessons OFA learns from your own corrections across sessions; trusted lessons load at every session start, ranked by project and stack.
---

Manage learned lessons for `$ARGUMENTS` (list, add "<rule>", promote <id>, forget <id>; default: list).

1. `python3 scripts/session_learn.py list` shows every lesson with id, confidence, sessions seen and scope.
2. `add "<rule>"` stores a rule you state now at 0.9 confidence; `promote <id>` trusts a learned one (0.95); `forget <id>` deletes it.
3. Without hooks (chat apps, other tools), run `python3 scripts/session_learn.py inject` at the start of a session and follow what it prints.
4. Lessons stay on this machine in `~/.one-for-all/lessons.json`. Lines that look like secrets are never stored. Tune with OFA_LESSONS_MIN, OFA_LESSONS_MAX, OFA_LESSONS_CHARS and OFA_RETENTION_DAYS.
