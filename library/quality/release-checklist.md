---
name: release-checklist
description: Walks a release from freeze to post-release watch with version, changelog, migrations, artifacts, rollout, rollback plan and communication checks.
category: quality
triggers: [release checklist, ship release, cut a release, release process, version bump, release notes, deploy to production, go live]
agents: [changelog-auto, devops-master, launch-jury]
---
# Release checklist

A release goes out with a correct version, tested artifacts, safe migrations, a rehearsed rollback and clear notes, and is watched after deploy until it is known to be healthy.

## When to use
- Shipping a versioned release of an app, library, API or mobile build.
- A release involves database migrations, config changes or feature flags.
- Releases have previously gone wrong in avoidable ways.
- A new person is running the release for the first time.

## Steps
1. Scope freeze: list the changes going out (merged PRs since the last tag: `git log --oneline v1.4.0..HEAD`). Remove or flag off anything not ready.
2. Version by semantic versioning: major for breaking changes, minor for features, patch for fixes. For libraries, confirm breaking changes are documented.
3. Verify the main branch is green: build, tests, e2e, security scans. No release from a red pipeline.
4. Migrations: backward compatible with the currently running version (expand first, contract in a later release), tested on a copy of production-sized data, with timing measured. Long migrations run separately from the deploy.
5. Config and secrets: new env vars and secrets exist in every target environment before deploy. Feature flags default to safe values.
6. Build artifacts once and promote the same artifact through staging to production. Record the commit SHA and artifact digest.
7. Staging: deploy, run smoke tests and the critical e2e journeys.
8. Rollback plan: written, with the exact command or step, and confirmed it works with the planned migrations. Know who decides to roll back.
9. Release notes and changelog: user-facing summary, breaking changes with migration steps, known issues. Tag the release: `git tag -a v1.5.0 -m "v1.5.0"` and `git push origin v1.5.0`, or `gh release create v1.5.0 --generate-notes` and edit the notes.
10. Communicate: support and stakeholders know the timing and changes; avoid releasing just before weekends or holidays unless staffed.
11. Deploy with a progressive method where available (canary or percentage rollout). Watch error rate, latency and key business metrics for the agreed period.
12. Close out: confirm health, announce completion, and file follow-ups for anything that went wrong.

## Checks (done when)
- Version number matches the nature of the changes and the tag points to the released commit.
- The deployed artifact is the same one tested in staging.
- Migrations ran successfully and are compatible with rollback.
- Release notes are published and list breaking changes.
- Post-release metrics stayed within thresholds for the watch period.

## Pitfalls
- Rebuilding artifacts for production after testing in staging. Promote the tested artifact.
- Destructive migrations (drop or rename column) in the same release as the code change, which makes rollback impossible.
- Missing environment variables discovered at runtime. Check config per environment beforehand.
- Releasing late on a Friday with nobody watching.
- Skipping the post-release watch because the deploy succeeded. Success means healthy metrics, not a finished pipeline.
