---
description: Enter PLAN mode - refine the request, run brain pass, research, AG1 clarify (one round), produce AG2 plan + preview before any code.
---

Load `one-for-all` (SKILL.md). Enter PLAN mode. Stop at AG2 and wait for approval.

Steps:

1. Capture the user's goal as `.ofa/brief.md` (append if exists).
2. Run the brain pass from `references/03-metacognition.md` - assumptions, risks, pre-mortem.
3. Research per `references/07-research-protocol.md`, sources + dates, budget 5-8.
4. AG1 clarify: at most 7 numbered questions with recommended answers so "yes" accepts each.
5. Produce AG2 plan: goal, scope, non-goals, architecture, data model, file map (one owner per file), tasks with proving command, risks, rollout, rollback.
6. Preview as storyboard, wireframe, diagram, or BOM + wiring if hardware.
7. Write receipt: `python3 scripts/receipt.py --stage plan --command "AG2 draft" --note "awaiting approval"`.
8. Hard stop. Wait for user "approved" or edits.

Context: $ARGUMENTS
