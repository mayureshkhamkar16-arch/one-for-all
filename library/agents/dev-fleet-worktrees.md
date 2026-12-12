---
name: dev-fleet-worktrees
description: Runs several coding agents at once, each in its own git worktree and branch, then reviews and merges in order; use for parallel work in one repo.
category: agents
triggers: [git worktree, parallel coding agents, multiple agents same repo, agent fleet, worktrees for agents, parallel branches]
agents: [git-workflow, orchestrator, code-review-jury]
---
# Run a Fleet of Agents With Git Worktrees

Each agent works in an isolated checkout on its own branch, so parallel tasks never overwrite each other, and changes land through normal review and merge.

## When to use
- Several independent issues or features can be done at the same time in one repo.
- You want to try two approaches to one problem and keep the better one.
- Agents keep tripping over each other's uncommitted changes in a shared checkout.
- You want each agent's work reviewable as a normal branch or pull request.

## Steps
1. Start from a clean, up-to-date base: `git switch main && git pull --ff-only`.
2. Create one worktree and branch per task, outside the main checkout:
   ```bash
   git worktree add -b agent/fix-login ../repo-fix-login main
   git worktree add -b agent/add-export ../repo-add-export main
   git worktree list
   ```
3. Prepare each worktree: install dependencies and copy local config that is not tracked (for example `.env` from a template with placeholder values). Give each its own ports or database name if they run services.
4. Launch one agent per worktree with its working directory set to that path and a task brief that names the branch, scope, files it may touch, and the done check.
5. Keep tasks disjoint by area. If two tasks must touch the same file, run them sequentially or accept a planned rebase.
6. Each agent commits small, runs the project's tests, and reports branch name, commit list and test output.
7. Review each branch like any human change: `git diff main...agent/fix-login`. Use a separate reviewer agent or a human.
8. Merge in order of least conflict risk. After each merge, rebase the remaining branches on the new main and rerun their tests.
9. Clean up: `git worktree remove ../repo-fix-login`, delete merged branches, and run `git worktree prune` to clear stale entries.

## Checks (done when)
- Each task ran in its own worktree and branch.
- No agent wrote outside its own worktree.
- Every branch passed the test suite after rebasing on the latest main.
- Each branch was reviewed before merge.
- `git worktree list` shows no leftover worktrees for finished tasks.

## Pitfalls
- Shared services: two worktrees running the app on one port or one dev database collide. Separate them.
- Forgetting untracked config: agents fail on missing env files. Template them per worktree.
- Long-lived branches: conflicts grow. Keep tasks small and merge often.
- Checking out the same branch in two worktrees: git refuses; one branch per worktree.
- Leaving stale worktrees: disk fills and branch names stay locked. Remove and prune.
