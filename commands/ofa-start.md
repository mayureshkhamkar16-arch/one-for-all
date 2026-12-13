---
description: Cold-start a project from an idea in one command. Chains intake + brief-diff (3 interpretations) + first plan. For new users and new projects.
---

Load `one-for-all`. Run the INTAKE -> BRIEF-DIFF -> PLAN chain:

1. Read the user's idea.
2. `brief-diff` produces three interpretations (literal / common / ambitious) as concrete artifacts.
3. User picks 1, 2, or 3 (or says "mix 1 and 3 but drop X").
4. Research, then one message with every open question, each with a recommended answer (answer, "yes" or skip); save answers to `.ofa/decisions.md` and never ask them again.
5. `plan-generator` writes the first plan with specialists ordered by stage.
6. Plan preview to the user. Confirm, then move to `/ofa-build`.

If it's the first use in this repo, also run `scripts/project_memory.py --init` to set up `.ofa/project-memory/`.

Idea: $ARGUMENTS
