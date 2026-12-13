---
description: Pre-launch audit of your own app: security in four steps, then privacy, consumer-law and lawsuit-risk checks. Read-only until you approve each fix.
---

Run the `prelaunch-security-audit` playbook, then `privacy-consumer-launch-check`, on `$ARGUMENTS` (default: this project). Load them with `python3 scripts/library.py show prelaunch-security-audit` and `python3 scripts/library.py show privacy-consumer-launch-check`.

1. Intake in one message: what you detected, and only the questions code cannot answer.
2. One code pass with no pauses; full results in `AUDIT.md` (git-ignored, deleted when done); one short message with counts, failures by severity, and one fix question.
3. Fix only what the user approved, Critical first, with evidence after each fix.
4. Send the human checklist that applies, then the one-screen report with "Do this on your live app" steps.

Never print a secret, never test anything the user does not own, never call the app "100% secure", and mark legal items that code cannot settle "needs a lawyer".
