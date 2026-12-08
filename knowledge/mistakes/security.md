# Curated mistakes: security

Seed entries from widely reported industry practice (tag REPORTED). The master brain verifies and extends them per task. Format: references/22-master-brain.md.

- title: Missing object-level authorization (IDOR) on ID-based routes | why:  | avoid: Check ownership on every read, write and delete | check: Test: user A requests user B's ID, expect 403 or 404 | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Secrets committed to git or shipped in client bundles | why:  | avoid: Env vars, secret manager, pre-commit scan | check: Run secrets_scan on repo and built assets | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: No rate limit on login, OTP, reset and signup | why:  | avoid: Per-route limits, lockout backoff, bot defence | check: Burst test returns 429 with Retry-After | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Webhooks accepted without signature check or replay protection | why:  | avoid: Verify HMAC and timestamp, store event IDs | check: Replay a captured webhook, expect reject or no-op | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Trusting client-side prices, roles or flags | why:  | avoid: Recompute price and permissions on the server | check: Tamper test in dev tools | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Permissive CORS with credentials, or wildcard origins | why:  | avoid: Explicit origin allow-list | check: Cross-origin request from an unlisted origin fails | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: SSRF through user-supplied URLs | why:  | avoid: Allow-list hosts, block private ranges and metadata IPs | check: Request internal IPs, expect block | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Unrestricted file upload (type, size, path, execution) | why:  | avoid: Validate by content, random names, store outside web root | check: Upload script with image extension, expect reject | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Hallucinated or typosquatted packages added from AI suggestions | why:  | avoid: Verify package exists, owner, downloads, age before install | check: Lockfile review and audit run | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Verbose errors and debug mode in production | why:  | avoid: Generic user errors, detailed server logs only | check: Trigger error in prod-like env, inspect response | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
