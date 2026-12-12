---
name: dependency-upgrade
description: Upgrades project dependencies safely in prioritized batches, reading changelogs, running tests and checking security advisories, with an easy rollback.
category: quality
triggers: [upgrade dependencies, update packages, outdated dependencies, major version upgrade, npm audit, vulnerable dependency, bump version, renovate]
agents: [migration-safety, security-master, build-error-resolver]
---
# Dependency upgrade

Dependencies are brought up to date in small, tested batches, security fixes first, with breaking changes handled deliberately and the lockfile committed.

## When to use
- Security advisories flag a vulnerable package.
- Dependencies are many versions behind and upgrades are getting scary.
- A runtime or framework end-of-life date is approaching.
- Setting up a routine upgrade process with Renovate or Dependabot.

## Steps
1. List what is outdated and vulnerable:
   ```bash
   npm outdated && npm audit
   pip list --outdated && pip-audit
   go list -m -u all && govulncheck ./...
   cargo outdated && cargo audit      # both are cargo plugins
   ```
2. Prioritize: known exploitable vulnerabilities first, then runtime and framework versions near end of life, then majors with many dependents, then the rest.
3. Batch by risk: all patch updates together, minors in small groups, each major on its own branch and PR.
4. For each major: read the changelog and migration guide between your version and the target. List breaking changes that apply to your usage (`git grep` the changed APIs).
5. Check why a transitive package is present before forcing a version: `npm explain <pkg>` or `npm ls <pkg>`, `pip show`, `go mod why <module>`. Prefer upgrading the parent over overrides.
6. Upgrade, then regenerate the lockfile with the project's tool (`npm install`, `poetry lock`, `uv lock`, `go mod tidy`, `cargo update -p <crate>`). Commit manifest and lockfile together.
7. Run the full verification: build, typecheck, lint, tests, and a manual run of key flows. Watch for new deprecation warnings.
8. For runtime-sensitive upgrades (ORM, HTTP client, serialization, crypto), deploy to staging and run e2e or smoke tests before production.
9. Automate the routine: Renovate or Dependabot with grouped patch and minor updates, a schedule, and auto-merge only for patches with passing CI on low-risk packages.
10. Record the upgrade in the changelog, especially runtime or major library versions.

## Checks (done when)
- No known high or critical vulnerabilities remain, or each has a documented exception with an expiry date.
- Every major upgrade has its breaking changes reviewed against actual usage.
- Lockfile is updated and committed with the manifest.
- Full test suite passes and key flows were exercised.
- Each batch can be reverted independently.

## Pitfalls
- Upgrading everything at once. When something breaks you cannot tell which package did it.
- Using forced overrides or resolutions to silence an audit without checking compatibility.
- Ignoring the lockfile, so CI and production install different versions than you tested.
- Auto-merging majors because CI is green. Tests rarely cover every behavior change.
- Pulling in a package with a similar name by typo. Verify the exact package name and publisher before adding.
