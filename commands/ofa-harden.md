---
description: Enter HARDEN mode - security, authz, headers, rate limits, abuse protection. Minimal-diff hardening with residual-risk list.
---

Load `one-for-all`. Enter HARDEN mode.

Steps:

1. Read `references/domains/security.md`. Invoke `security-master` as lead, `backend-data-master`, `devops-master`, `qa-perf-a11y-master` as support.
2. Run security gate G5 end to end: validation, authz on every route, headers (CSP, HSTS, X-Frame, Referrer, Permissions-Policy), no secrets in client/repo, rate limits, no stack traces in prod responses.
3. Add tests for every auth boundary (unauth read, unauth write, cross-tenant read, cross-tenant write).
4. Dependency audit (`npm audit`, `pip-audit`, `cargo audit`, `govulncheck`) - list CVEs, fix or pin a reason.
5. Produce a residual-risk list: what was not fixed, why, who owns it, by when.
6. Receipt + ledger entry.

Target: $ARGUMENTS
