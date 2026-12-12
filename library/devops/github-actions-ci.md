---
name: github-actions-ci
description: Builds fast, hardened GitHub Actions pipelines with caching, pinned actions, least-privilege tokens and OIDC; use when creating or fixing CI workflows.
category: devops
triggers: [github actions, ci workflow, workflow yaml, actions cache, oidc deploy, matrix build, pin actions sha, slow ci]
agents: [ci-pipeline, devops-master, security-master]
---
# GitHub Actions CI That Is Fast and Safe

Pull requests get a green or red answer in minutes, and workflows cannot leak secrets or be hijacked by untrusted input.

## When to use
- Creating CI for a new repository.
- CI is slow, flaky, or runs everything on every change.
- A security review of workflows, tokens or third-party actions.

## Steps
1. Set default token permissions to read at the top of each workflow and grant more per job:
```yaml
permissions:
  contents: read
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```
2. Pin third-party actions to a full commit SHA with the version in a comment (`uses: actions/checkout@<SHA> # v4`); let Dependabot or Renovate update them.
3. Cache dependencies with the setup action's built-in cache (`actions/setup-node` with `cache: npm`, `actions/setup-python` with `cache: pip`) or `actions/cache` keyed on the lockfile hash.
4. Run independent jobs in parallel (lint, typecheck, unit, build) and use `needs:` only for real dependencies. Use a `matrix` for versions or OSes and `fail-fast: false` when you need every result.
5. Filter by path with `on.pull_request.paths` for monorepos, but keep a required summary job so branch protection still has a check to wait for.
6. Set `timeout-minutes` on every job (for example 15) so hung jobs do not burn an hour of minutes.
7. Deploy to clouds with OIDC (`permissions: id-token: write`) and a cloud role trusted for this repo and branch or environment; no long-lived cloud keys in secrets.
8. Use GitHub Environments with required reviewers and branch restrictions for production deploys; store prod secrets at environment scope.
9. Prevent script injection: never interpolate untrusted context (`github.event.pull_request.title`, `head_ref`, issue bodies) directly in `run:`. Pass through `env:` and quote the variable.
10. Never run `pull_request_target` or `workflow_run` with a checkout of the PR head code plus secrets.
11. Upload test reports and build artifacts with `actions/upload-artifact` and a short `retention-days`.
12. Lint workflows with `actionlint` in CI.

## Checks (done when)
- Median PR pipeline time is known and under the team target (for example 10 minutes).
- `actionlint` passes and every third-party `uses:` is pinned to a SHA.
- No workflow has `permissions: write-all` or missing top-level `permissions`.
- Cloud deploys authenticate via OIDC; no static cloud keys exist in repository secrets.
- A second push to the same PR cancels the in-progress run.

## Pitfalls
- Caching `node_modules` across OS or runtime versions causes odd failures; cache the package manager store keyed on lockfile and runtime version.
- Secrets are not available to workflows from forks; design fork PR checks to run without them.
- Tag-pinned actions (`@v3`) can be moved by the action owner; SHA pins cannot.
- Path filters on a required check leave PRs stuck "waiting for status"; use a summary job.
- Self-hosted runners on public repos let anyone run code on your machine; use ephemeral runners and restrict to private repos.
