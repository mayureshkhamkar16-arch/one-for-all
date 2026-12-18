---
description: Finish a development branch: full tests and branch audit, then choose PR, local merge, keep or discard (discard needs the branch name typed), then clean up the worktree.
---

Run the `git-workflow` agent, section "Finish a branch", on the current branch (or `$ARGUMENTS` if a branch is named).

1. Verify: the project test suite, then `python3 scripts/audit_branch.py` (verdict must be Clean or Minor).
2. Show the base branch and the commits that would land.
3. Offer: open a PR (recommended), merge locally and re-test, keep, or discard. Never push or merge without the user's choice.
4. Clean up only the worktree and branch this work created.
