# 31: Distribution (npm, GitHub Action, skill package)

Three ways to ship and consume the suite.

## npm CLI
`package.json` exposes `one-for-all` via `bin/cli.mjs` (a thin Node shim over the Python tools; no dependencies, Node >= 18).
- `npx one-for-all-suite plan core` - preview an install profile.
- `npx one-for-all-suite apply core --project .` - install agents, hooks and rules into a repo.
- `npx one-for-all-suite doctor` - health check.
Publish with `npm publish` (run `npm pack --dry-run` first; the `package.yml` workflow does this on every push).

## GitHub Action (reusable)
`action.yml` is a composite action. Another repo that vendors the suite runs every quality gate with:
```yaml
- uses: <owner>/one-for-all@v2
  with:
    skill-path: .
```
`.github/workflows/action-selftest.yml` runs this action against the suite itself, so the action is tested on every push.

## Skill package
Zip the folder as `one-for-all.skill` (the `package.yml` workflow builds it). Dot-directories such as `.github/` and files such as `.npmignore` are repo-and-distribution tooling; the skill-sync strips them, which is fine because they are not skill content (CS-07 allows them).

## Hosted GitHub App
A hosted App (one that comments on PRs from a running server) needs infrastructure this repo does not include. Use the reusable Action above instead; it gives the same per-PR gate without a server. Add a hosted App later if the project grows.
