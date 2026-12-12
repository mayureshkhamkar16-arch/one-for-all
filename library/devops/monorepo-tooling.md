---
name: monorepo-tooling
description: Sets up a monorepo with workspaces, task caching and affected-only CI; use when several apps and packages share one repository and builds get slow.
category: devops
triggers: [monorepo, workspaces, turborepo, nx, pnpm workspace, affected builds, remote cache, shared packages, build graph]
agents: [devops-master, ci-pipeline, archify]
---
# Monorepo Tooling and Affected Builds

One repository where each change builds and tests only what it affects, shared code has clear boundaries, and CI time stays flat as the repo grows.

## When to use
- Multiple apps share libraries and version drift across repos hurts.
- CI rebuilds and tests everything on every commit.
- Teams need atomic changes across a library and its consumers.

## Steps
1. Pick a workspace manager for the language: pnpm, npm or Yarn workspaces for JavaScript; Cargo workspaces for Rust; Go workspaces (`go.work`) for Go; uv or Poetry with path dependencies for Python. Use Bazel or Pants for large polyglot repos.
2. Layout: `apps/` for deployables, `packages/` (or `libs/`) for shared code, `tooling/` for shared configs. Each package has its own manifest and declares dependencies explicitly.
3. Add a task runner with a dependency graph and content-hash caching (Turborepo or Nx in JavaScript repos). Example `turbo.json`:
```json
{
  "tasks": {
    "build": { "dependsOn": ["^build"], "outputs": ["dist/**"] },
    "test":  { "dependsOn": ["build"], "outputs": ["coverage/**"] },
    "lint":  {}
  }
}
```
4. Declare task inputs and outputs precisely; undeclared outputs are not cached and undeclared inputs cause stale cache hits.
5. Enable a remote cache shared by CI and developers so a build done once is reused everywhere; treat its token as a secret.
6. Run only affected work in CI: Turborepo filters such as `--filter=...[origin/main]` or `nx affected -t test --base=origin/main`. Fetch enough history (`fetch-depth: 0` or the merge base) for the comparison.
7. Enforce boundaries: apps may depend on packages, never on other apps; use lint rules or tags (Nx module boundaries, dependency-cruiser) to block forbidden imports.
8. Version and publish shared packages with Changesets or a similar tool if they are consumed outside the repo; otherwise keep them private and unversioned.
9. Use CODEOWNERS per directory so the right team reviews each area.
10. Keep one version of each third-party dependency across the repo where possible to avoid duplicate bundles.

## Checks (done when)
- A change in one app runs only that app's tasks plus its dependents in CI.
- A second CI run of an unchanged commit shows near-100% cache hits.
- An import from `apps/a` into `apps/b` fails lint.
- Fresh clone plus one install command builds every package.

## Pitfalls
- Shallow clones break affected detection; CI then tests nothing or everything.
- Tasks that read env vars not declared as inputs give wrong cache hits across environments; declare them in the task config.
- Circular dependencies between packages; detect them with the tool graph command and break them early.
- One giant shared `utils` package that everything depends on invalidates every cache on each edit; split by domain.
- Remote cache poisoning: only let trusted CI write to the cache; give forks read-only or no access.
