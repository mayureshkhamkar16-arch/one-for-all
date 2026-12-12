---
name: git-workflow
description: Sets a team Git workflow with short-lived branches, clean commits, safe rebasing and recovery steps; use when choosing branching or fixing a messy history.
category: devops
triggers: [git workflow, branching strategy, trunk based, rebase, merge conflict, conventional commits, git reflog, undo commit, cherry pick]
agents: [git-workflow, changelog-auto]
---
# Team Git Workflow

A history that is easy to review, bisect and release from, plus the commands to recover from common mistakes without losing work.

## When to use
- A team is choosing or changing its branching model.
- Long-lived branches cause painful merges.
- Someone thinks they lost commits or pushed something wrong.

## Steps
1. Default to trunk-based development: short-lived feature branches (hours to 2 days) off `main`, merged by PR, with unfinished work behind feature flags. Use release branches only if you support multiple versions in the field.
2. Name branches `<type>/<ticket>-<slug>`, for example `fix/412-null-cart-total`.
3. Write commits that explain why. A Conventional Commits subject (`feat:`, `fix:`, `chore:`, `feat!:` for breaking) enables automated changelogs and semver bumps.
4. Keep the branch current by rebasing on main before review:
```bash
git fetch origin
git rebase origin/main
git push --force-with-lease
```
   `--force-with-lease` refuses to overwrite commits you have not seen.
5. Clean up local history before opening the PR with `git rebase -i origin/main` (squash fixups). Use `git commit --fixup <sha>` plus `git rebase -i --autosquash` for review follow-ups.
6. Resolve conflicts file by file, run tests, then `git rebase --continue`; abort safely with `git rebase --abort`. Enable `git config --global rerere.enabled true` to reuse resolutions.
7. Recovery toolkit:
   - Undo last commit, keep changes: `git reset --soft HEAD~1`.
   - Find "lost" commits: `git reflog`, then `git branch rescue <sha>`.
   - Revert a pushed commit on a shared branch: `git revert <sha>` (never rewrite shared history).
   - Move a commit to another branch: `git cherry-pick <sha>`.
   - Find the commit that broke something: `git bisect start`, `git bisect bad`, `git bisect good <sha>`, or `git bisect run <test-cmd>`.
8. Tag releases with annotated tags: `git tag -a v1.2.0 -m "v1.2.0"` and `git push origin v1.2.0`.
9. Add a `.gitattributes` for line endings (`* text=auto`) and LFS for large binaries if needed.

## Checks (done when)
- The branching model is written down in CONTRIBUTING and matches branch protection settings.
- Median branch age at merge is under a few days.
- Commit subjects on main follow the agreed convention (enforced by a commit-msg hook or PR title check).
- Every team member can recover a commit via reflog in a dry run.

## Pitfalls
- `git push --force` on a shared branch erases teammates' work; use `--force-with-lease` and only on your own branches.
- Rebasing a branch others have based work on; merge instead or coordinate.
- Giant PRs that mix refactors and features; split them so review is meaningful.
- Committing secrets: removing them in a later commit does not help; rotate the secret first, then purge history if required.
- `git reset --hard` with uncommitted work deletes it irrecoverably; stash or commit first.
