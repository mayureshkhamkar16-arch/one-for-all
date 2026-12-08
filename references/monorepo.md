# Monorepo awareness (reference)

OFA's default assumes a single-repo project. Multi-package monorepos (Turborepo, Nx, pnpm workspaces, Rush, Bazel, Go workspaces, Cargo workspaces) need two extra rules.

## Rule 1: scope every agent to a package

When invoking an agent inside a monorepo, pass the package path as the first argument:

- `backend-data-master apps/api`
- `design-master apps/web`
- `qa-perf-a11y-master apps/web`
- `security-master .` (security runs on the whole tree)

Agents must read the package's `package.json` (or go.mod, Cargo.toml) FIRST to detect the local stack; the root manifest is the fallback, not the source.

## Rule 2: per-package receipts and ledgers

Receipts land under `.ofa/receipts/<session>/<package>/` to keep diffs per package. The mistake ledger stays global at `knowledge/mistakes/` so a lesson learned in `apps/web` applies to `apps/web-admin`.

## Shared build config

If the repo uses:

- `turbo.json`: respect its pipeline (`build`, `lint`, `test`) when planning stages.
- `nx.json`: same.
- `pnpm-workspace.yaml`: install at root, not per package.
- `Cargo.toml` workspace: build with `--workspace`.

The gate at ship-time runs on the whole workspace, not just the changed package: `turbo run build lint test` or equivalent.

## What agents should NOT do in a monorepo

- Modify a package's dependency without touching the root lockfile.
- Add a tool at the package level that already exists at the root (duplicate TypeScript, ESLint, etc.).
- Run a security audit that reports the same CVE per-package; dedupe in the final report.

## When OFA sees a monorepo

`scripts/stack_detect.py` should output `monorepo: true` with the list of packages. If false, treat as single-repo. User can override with `OFA_MONOREPO=1`.
