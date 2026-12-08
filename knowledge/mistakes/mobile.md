# Curated mistakes: mobile

Seed entries from widely reported industry practice (tag REPORTED). The master brain verifies and extends them per task. Format: references/22-master-brain.md.

- title: Only flagship devices tested | why:  | avoid: Low-end Android in the matrix | check: Run on a low-RAM device | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Store privacy forms that do not match shipped SDKs | why:  | avoid: SDK inventory drives the forms | check: Compare forms to SDK list each release | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Tokens in plain preferences | why:  | avoid: Keychain or Keystore | check: Inspect app storage on a rooted test device | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: No account deletion path | why:  | avoid: In-app and web deletion | check: Walk the flow in review build | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Missing demo account for reviewers | why:  | avoid: Provide working credentials and notes | check: Fresh install login test | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: No force-update or kill switch | why:  | avoid: Remote config gate | check: Simulate disabled version | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Outdated Android target API at submission | why:  | avoid: Check current requirement at each release | check: Pre-submit checklist | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
