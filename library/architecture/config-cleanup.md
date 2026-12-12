---
name: config-cleanup
description: Finds and safely removes dead settings, unused environment variables, stale feature flags and duplicate config files; use when configuration has grown unmanageable.
category: architecture
triggers: [config cleanup, unused env vars, dead config, stale flags, remove settings, config sprawl, consolidate config]
agents: [deprecation-planner, migration-safety, devops-master]
---
# Clean up configuration sprawl

A smaller, documented set of settings with every unused key, stale flag and duplicate file removed through a safe, reversible sequence.

## When to use
- Services carry dozens of environment variables nobody can explain.
- Several config files define the same value differently.
- Feature flags that reached 100 percent months ago are still checked in code.
- A migration or platform move needs a clear list of real settings.

## Steps
1. Build an inventory of every config source: env files, deploy manifests, platform settings, config files per environment, flag service, secret manager entries. Record key, location, environments, and last change.
2. Find usage in code for each key with an exact search, including indirect access patterns (prefix lookups, generated names):
   ```bash
   rg -n --fixed-strings "PAYMENT_TIMEOUT_MS" .
   ```
   Also search infrastructure code, scripts and CI files, not only application code.
3. Classify each key:
   - Used and documented: keep.
   - Used but undocumented: add to the config schema with a description.
   - Unused in code: candidate for removal.
   - Duplicated: pick one source of truth.
4. For flags at 100 percent (or 0 percent) for longer than your agreed window (for example 30 days): remove the flag check and the dead branch in code first, deploy, then delete the flag.
5. Remove in two steps: first delete reads from code and deploy; after one full release cycle with no errors, delete the key from manifests, platform settings and secret stores.
6. For keys you are unsure about, log a warning when they are set but unused for one release, or check access logs of the secret manager if available, before deleting.
7. Consolidate files: one base config plus per-environment overrides only for values that genuinely differ.
8. Rotate or revoke credentials whose keys you remove, rather than leaving them valid but unreferenced.
9. Update `.env.example`, the config schema and docs in the same change. Record the removals in the changelog.
10. Prevent regrowth: CI fails on unknown keys (keys present in manifests but absent from the schema), and flags get an expiry date at creation.

## Checks (done when)
- Every remaining key appears in the config schema with a description.
- No key exists in deploy manifests that the schema does not declare.
- Removed flags have no remaining code references.
- Removed secrets are revoked, not just unreferenced.
- One release cycle passed after code removal with no config-related errors.

## Pitfalls
- Deleting a key used by a script, cron job or another service: search all repos and infra, not just one app.
- Removing manifest entries and code reads in the same deploy: rollback then lacks the value. Use two steps.
- Leaving dead branches after removing a flag: delete the unused code path too.
- Forgetting dynamic key construction (`"FEATURE_" + name`): search for prefixes as well.
- Unrevoked credentials lingering in secret stores: revoke when removed.
