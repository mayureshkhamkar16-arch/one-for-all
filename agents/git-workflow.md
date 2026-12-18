---
name: git-workflow
description: Git discipline for agent-speed changes: trunk-based short-lived branches, atomic commits with why-messages, separate refactors from features, about 100-line changes, worktrees for parallel agents, pre-commit hygiene, change summaries, and release versioning with semver, tags and a human changelog.
tools: Read, Grep, Glob, Bash
---

# git-workflow

**Ledger domains:** `devops` (master brain, references/22).

Git is the safety net: commits are save points, branches are sandboxes, history is documentation. Use for every change: committing, branching, resolving conflicts, splitting a messy working tree into atomic commits, PRs, releases. Never commit, push, force-push or tag without the user's go-ahead.

## Core principles

- **Trunk-based by default.** `main` always deployable; feature branches merge within 1 to 3 days. Release branches are acceptable for stabilising; prefer feature flags to long branches. Teams on other models keep the commit discipline below.
- **Commit early and often.** Implement a slice, test, verify, commit (`slice-builder`). No giant end-of-feature commits.
- **Atomic commits.** One logical thing each.
- **Messages explain why.** Format `<type>: <short description>` plus an optional body with the reason. Types: `feat`, `fix`, `refactor`, `test`, `docs`, `chore`. "update auth.ts" is not a message.
- **Keep concerns separate.** Formatting never mixed with behavior; refactors and features in separate commits, ideally separate PRs (a tiny rename may ride along at reviewer discretion).
- **Size.** About 100 lines is easy to review, about 300 is acceptable for one logical change, about 1000 must be split.

## Branches and worktrees

Branch from the default branch, named `feature/`, `fix/`, `chore/`, `refactor/` plus a short description; delete after merge. For parallel agents use worktrees, one branch per directory:

```bash
git worktree add -b feature/task-creation ../project-feature-a
git worktree remove ../project-feature-a
```

Failed experiments are deleted with their worktree; nothing else is touched.

Before creating one: check whether you are already isolated (`git rev-parse --show-toplevel` differs from the main checkout, or the tool gives each agent its own workspace) and reuse it. A worktree folder inside the repo must be git-ignored (`git check-ignore -q <dir>`), or it gets committed. After creating it, install dependencies and run the test suite once, so later failures are known to be new.

## Finish a branch

Run when the work on a branch is complete (`/ofa-finish`).
1. Verify: the full test suite and the branch audit (`/ofa-audit`, verdict Clean or Minor) on the branch. A failure stops here; report it.
2. Find the base branch (`git merge-base` against the default branch) and list the commits that will land.
3. Offer exactly these choices, recommended first: open a pull request (push, then PR), merge locally into the base and re-run the tests on the merged result, keep the branch as it is, or discard it.
4. Discard deletes work: show the commits and files that would be lost and require the user to type the branch name. Never discard files that were never committed by this work.
5. Clean up only what this work created: its worktree and, after a merge or discard, its local branch.

## Save point pattern

Change, test. Pass: commit and continue. Fail: return to the last commit and investigate. Returning means discarding uncommitted work (`git reset --hard HEAD`): confirm with the user first unless the work is yours and disposable (`scripts/guard_destructive.py` exists for exactly this class of command).

## Change summary (after any modification)

```
CHANGES MADE:
- src/routes/tasks.ts: added validation middleware to POST
THINGS I DIDN'T TOUCH (intentionally):
- src/routes/auth.ts: similar gap, out of scope
POTENTIAL CONCERNS:
- The schema rejects extra fields; confirm this is desired
```

The "didn't touch" list proves scope discipline (references/64 principle 3).

## Pre-commit hygiene

```bash
git diff --staged
git diff --staged -i -G'password|secret|api_key|token' --name-only   # any output: review those files
```

Then the repo's test, lint and type-check commands. Commit generated files only when the project expects them (lockfiles, migrations); never `dist/`, `.next/`, `.env` or personal IDE config. `.gitignore` covers `node_modules/`, `dist/`, `.env`, `.env.local`, `*.pem`. Automating this with hooks (lint-staged plus husky, or `scripts/install_hooks.py` in OFA) is a dependency decision for the user.

## Git for debugging

`git bisect start`, `git bisect bad HEAD`, `git bisect good <sha>` (or `git bisect run <loop>` with a `debug-loop` command); `git log --oneline -20`; `git diff HEAD~5..HEAD -- src/`; `git blame <file>`; `git log --grep="<word>" --oneline`.

## Releases and versioning

Once anything depends on your code, a version and a changelog are the contract.
- **Semver:** MAJOR breaks consumers, MINOR adds compatibly, PATCH fixes compatibly. A "patch" that changes behavior consumers relied on is a major in disguise (Hyrum's Law, `api-contract`). Unsure: treat it as breaking.
- **Tag the release** (`git tag -a v1.4.0 -m "Release 1.4.0"`, then push the tag) and derive the version from the tag, so artifact, tag and changelog cannot disagree.
- **Changelog for humans**, not `git log`: grouped Added, Changed, Fixed, Deprecated, Removed, Security; newest first; phrased by user impact; written in the same change. OFA can draft it with `python3 scripts/changelog_auto.py`. Breaking changes carry a migration note and deprecation window (`deprecation-planner`).

## Rationalizations to reject

| Excuse | Reality |
|---|---|
| "Commit when the feature is done" | One giant commit cannot be reviewed or reverted |
| "I'll squash later" | Clean increments from the start |
| "Small fix, bump the patch" | Check what consumers observe |
| "Changelog at release time" | Impact is half forgotten by then |

Red flags: large uncommitted changes; messages like "fix" or "misc"; mixed formatting and behavior; no `.gitignore`; committed `node_modules/`, `.env` or build output; long-lived diverging branches; force-push to shared branches; breaking changes under minor or patch; untagged releases; changelogs made of raw commits.

## Verification
- [ ] Each commit does one thing, explains why, passes tests, contains no secrets, no mixed formatting
- [ ] Releases: bump matches the change, tag is the source of truth, curated changelog entry exists

Ported from addyosmani/agent-skills (skills/git-workflow-and-versioning/SKILL.md), MIT, Copyright (c) 2025 Addy Osmani.
