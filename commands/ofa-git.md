---
description: Clean git at agent speed: short-lived branches, atomic commits with why-messages, refactors split from features, worktrees for parallel agents, and release tags.
---

Run the `git-workflow` agent on `$ARGUMENTS` (a task such as "split my changes into commits", "set up worktrees", "release v1.2", or empty for a status check).

1. `git status` and `git log --oneline -15`; never rewrite pushed history or force-push without an explicit yes.
2. Split mixed work: refactor commits first, then feature commits, each about 100 lines and green on its own.
3. Messages say why, not what. Pre-commit hygiene: no secrets, no debug leftovers, no stray files.
4. Parallel agents: one worktree and branch per agent, merged back one at a time.
5. Show the planned commit list before committing; commit only on a yes.
