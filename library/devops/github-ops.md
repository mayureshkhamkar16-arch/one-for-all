---
name: github-ops
description: Configures GitHub repositories with rulesets, CODEOWNERS, security features and the gh CLI; use when setting up or auditing repository governance.
category: devops
triggers: [github settings, branch protection, rulesets, codeowners, gh cli, dependabot, secret scanning, repo audit, github releases]
agents: [git-workflow, security-master, devops-master]
---
# GitHub Repository Operations

Repositories where main is protected, reviews reach the right owners, security alerts are on, and routine admin is scripted with `gh`.

## When to use
- Creating a new repository or organization standard.
- Someone pushed directly to main or merged without review.
- Auditing many repositories for consistent settings.

## Steps
1. Protect the default branch with a ruleset (Settings, Rules, Rulesets) or branch protection: require pull requests, at least 1 approval (2 for critical repos), required status checks, conversation resolution, linear history if you squash, and block force pushes and deletion.
2. Add `.github/CODEOWNERS` and enable "Require review from Code Owners":
```
*               @org/platform-team
/infra/         @org/sre
/src/payments/  @org/payments
```
   The last matching pattern wins, so put broad rules first.
3. Turn on Dependabot alerts and security updates, secret scanning and push protection, and code scanning (CodeQL default setup) where available on your plan.
4. Add `.github/dependabot.yml` for each ecosystem including `github-actions`, with a weekly schedule and grouped updates.
5. Add `SECURITY.md`, a PR template, and issue forms under `.github/ISSUE_TEMPLATE/`.
6. Use the gh CLI for repeatable admin:
```bash
gh repo view --json defaultBranchRef,visibility
gh pr list --state open --search "review:required"
gh pr checks <number>
gh run list --workflow ci.yml --limit 10
gh run view <run-id> --log-failed
gh release create v1.4.0 --generate-notes
gh api repos/{owner}/{repo}/rulesets
```
7. Grant access through teams, not individuals; least privilege (Read, Triage, Write, Maintain, Admin). Review outside collaborators quarterly.
8. Prefer GitHub Apps or fine-grained personal access tokens with an expiry over classic tokens for automation.
9. Enable auto-delete of head branches and choose one merge method (squash or rebase) to keep history consistent.
10. For org-wide standards, apply rulesets at the organization level and audit with `gh api` scripts.

## Checks (done when)
- A direct `git push origin main` is rejected.
- A PR touching `/infra/` automatically requests the SRE team.
- Secret scanning push protection blocks a test commit containing a fake token pattern.
- Dependabot opens update PRs for actions and packages.
- No user has Admin who does not need it.

## Pitfalls
- Required status check names must match job names exactly; renamed jobs silently block merges.
- Admins bypassing protection by default; disable bypass or limit the bypass list.
- CODEOWNERS teams need write access to the repo or their review does not count.
- Long-lived classic tokens with `repo` scope on a bot account are a top leak risk; rotate to Apps.
- Enabling "Require approval of the most recent reviewable push" without enough reviewers can deadlock small teams.
