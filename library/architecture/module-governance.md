---
name: module-governance
description: Sets ownership, dependency rules and change policy for code modules and enforces them in CI; use when boundaries erode as teams and code grow.
category: architecture
triggers: [module ownership, codeowners, dependency rules, architecture rules, boundary enforcement, import rules, module policy]
agents: [archify, ci-pipeline, code-review-jury]
---
# Govern modules and their boundaries

Every module has an owner, a declared public API and allowed dependencies, and CI blocks changes that break those rules, so architecture survives growth.

## When to use
- Several teams or many contributors work in one repository.
- Circular dependencies or cross-module imports keep appearing.
- Nobody knows who should review a change in a given folder.
- Preparing for a modular monolith or a later service extraction.

## Steps
1. List modules with: path, owner team, purpose, public API entry point, allowed dependencies. Keep it in `docs/modules.md` or a machine-readable file next to the code.
2. Assign owners in `CODEOWNERS` (GitHub, GitLab and Bitbucket all support a form of it):
   ```text
   /modules/billing/   @org/payments-team
   /modules/orders/    @org/orders-team
   ```
   Turn on "require review from code owners" on the protected branch.
3. Declare the public API: an `index` or `api` file per module. Everything else is internal.
4. Encode dependency rules in a tool and run it in CI:
   - JS or TS: `dependency-cruiser` rules (`forbidden` paths) or ESLint import restrictions.
   - Python: `import-linter` contracts (layers, forbidden, independence).
   - Java or Kotlin: ArchUnit tests.
   - Go: `internal/` packages plus a simple import check.
5. Block cycles: add a cycle check (for example `madge --circular src` or the tool's own cycle rule).
6. Define a change policy: changes to a module's public API require the owner's review and a changelog note; breaking changes need a deprecation period and a migration note.
7. Track exceptions: if a rule must be broken temporarily, add an explicit allowlist entry with an expiry date and ticket; review the allowlist monthly.
8. Publish a dependency graph in docs, regenerated in CI, so drift is visible.
9. Review module health quarterly: size, churn, test coverage, number of incoming dependencies, open exceptions.

## Checks (done when)
- Every path in the repository is covered by a `CODEOWNERS` entry.
- The dependency rule check runs in CI and fails on a known bad import (verified with a test branch).
- No dependency cycles between modules.
- Each module has a declared public API and documented allowed dependencies.
- Every rule exception has an owner, ticket and expiry date.

## Pitfalls
- Rules documented but not enforced: they decay within weeks. Automate the check.
- Owners as individuals rather than teams: ownership disappears when one person leaves.
- Too many fine-grained modules early: start with business capabilities and split later.
- Allowlists that only grow: expire entries and review them.
- Treating governance as approval bureaucracy: keep reviews fast and rules few.
