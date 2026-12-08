# Curated mistakes: qa

Seed entries from widely reported industry practice (tag REPORTED). The master brain verifies and extends them per task. Format: references/22-master-brain.md.

- title: Happy-path-only tests | why:  | avoid: Cover errors, empty states, permissions | check: Coverage of failure branches | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Flaky end-to-end tests from fixed sleeps | why:  | avoid: Wait on conditions, isolate data | check: Run 20 times in CI | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Tests depending on production data | why:  | avoid: Seeded fixtures | check: Run on clean database | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Accessibility checked only with automated scanners | why:  | avoid: Keyboard and screen reader passes | check: Manual script recorded | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: No device or slow-network testing | why:  | avoid: Throttled profiles and real devices | check: Lighthouse and WebPageTest runs | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
