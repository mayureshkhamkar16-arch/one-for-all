---
name: conventional-commits-review
description: Reviews and fixes commit messages against the Conventional Commits format so changelogs, version bumps and history stay accurate.
category: quality
triggers: [conventional commits, commit message, commit lint, commitlint, fix commit messages, semantic commit, breaking change commit]
agents: [git-workflow, changelog-auto]
---
# Conventional commits review

Every commit on the main branch follows one parseable format, so release tooling can derive versions and changelogs, and humans can scan history by type and scope.

## When to use
- Reviewing a pull request before merge, especially before squash or rebase.
- Setting up automated changelogs or semantic version bumps.
- History is full of "fix", "wip" and "update stuff" messages.
- Onboarding contributors to the commit convention.

## Steps
1. Know the format:
   ```
   <type>(<optional scope>)<optional !>: <description>

   <optional body>

   <optional footer(s)>
   ```
   Common types: `feat` (new feature, minor bump), `fix` (bug fix, patch bump), `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.
2. Breaking changes: add `!` after type or scope, and or a footer `BREAKING CHANGE: <what breaks and how to migrate>`. This means a major bump.
3. Review the PR's commits: `git log --format='%h %s' origin/main..HEAD`.
4. Check each message:
   - Type matches the change. A bug fix inside a refactor is `fix`, not `refactor`.
   - Description is imperative, lower case start, no trailing period, under about 72 characters: `fix(cart): keep quantity when currency changes`.
   - Scope is a stable module or package name the team agreed on, not a file name.
   - Body explains why, not what the diff already shows.
   - Footers reference issues (`Refs: #123`) and breaking changes.
5. Automate the check with commitlint: `npm i -D @commitlint/cli @commitlint/config-conventional`, add `commitlint.config.js` with `export default { extends: ['@commitlint/config-conventional'] }`, then in CI run `npx commitlint --from origin/main --to HEAD`.
6. Add a local `commit-msg` hook (husky, lefthook, or pre-commit) so mistakes are caught before push.
7. If the team squash-merges, the PR title becomes the commit: lint the PR title instead of or as well as each commit.
8. Fix bad messages before merge with `git commit --amend` for the last commit or an interactive rebase locally, then force-push with `--force-with-lease`.

## Checks (done when)
- Every commit or the squash title parses as a Conventional Commit.
- Types reflect the user-facing effect, and breaking changes are marked with `!` or a `BREAKING CHANGE` footer.
- commitlint runs in CI and in a local hook.
- The generated changelog for the release reads correctly with no "misc" noise.

## Pitfalls
- Labeling everything `chore` to avoid thinking. Users lose fixes and features from the changelog.
- Forgetting to mark a breaking change, causing a minor bump that breaks consumers.
- Linting individual commits when the team squash-merges, which adds friction for no benefit. Lint what lands on main.
- Rewriting history on shared branches. Only rewrite your own unmerged branch, and use `--force-with-lease`.
- Scopes that drift (`api`, `API`, `backend-api`). Keep an allowed list in commitlint `scope-enum`.
