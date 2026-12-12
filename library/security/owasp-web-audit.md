---
name: owasp-web-audit
description: Audits a web application you own or are authorized to test against the OWASP Top 10:2025 categories and produces a prioritized remediation report.
category: security
triggers: [owasp audit, owasp top 10, web app security audit, web security checklist, audit my website, zap scan, a01 broken access control]
agents: [security-master, red-team-self, qa-jury]
---
# OWASP Top 10 web application audit

A category-by-category report of the app against OWASP Top 10:2025 with evidence, severity and fixes, run only against systems you own or have written permission to test.

## When to use
- Before a public launch or a major redesign of a web app.
- When a customer or auditor asks for OWASP coverage evidence.
- Yearly, or after a framework or hosting migration.
- When onboarding an inherited codebase with unknown security posture.

## Steps
1. Confirm authorization and target: written approval naming hosts, and use a staging environment with test accounts at two privilege levels and two tenants.
2. Run a passive baseline scan against staging only:
   ```bash
   docker run --rm -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://staging.example.com -r zap.html
   ```
   Mount a volume if you need the report file outside the container.
3. Walk each category with code and manual tests:
   - A01 Broken Access Control: swap object ids between two accounts, call admin routes as a normal user, check CORS and path traversal.
   - A02 Security Misconfiguration: default credentials, verbose errors, directory listing, missing headers, open cloud storage.
   - A03 Software Supply Chain Failures: lockfiles present, dependency scan clean, build pipeline protected.
   - A04 Cryptographic Failures: TLS everywhere, HSTS, password hashing with Argon2id or bcrypt, no home-made crypto.
   - A05 Injection: parameterized queries, output encoding, no shell or template built from input.
   - A06 Insecure Design: abuse cases for business flows (coupon reuse, negative quantities, race conditions).
   - A07 Authentication Failures: rate limits, MFA, session rotation on login, logout invalidates server session.
   - A08 Software or Data Integrity Failures: signed updates, no unsafe deserialization, webhook signatures verified.
   - A09 Security Logging and Alerting Failures: auth failures and access denials logged with user and IP, alerts reach a human.
   - A10 Mishandling of Exceptional Conditions: errors fail closed, no partial transactions, timeouts handled.
4. Record each finding with URL or file:line, request and response evidence, severity, and fix.
5. Retest after fixes and mark each item verified with date.

## Checks (done when)
- Written authorization and scope are attached to the report.
- All ten categories have either findings or a "tested, none found" note with the method used.
- Access control was tested with at least two accounts and two tenants.
- Each finding has reproducible evidence and a named owner for the fix.
- Fixed items were retested and closed.

## Pitfalls
- Running active scans against production without approval: it can create data, send emails or trigger lockouts.
- Relying only on the scanner: access control and business logic flaws need manual tests.
- Testing with one admin account: most A01 bugs only show up across users and tenants.
- Reporting missing headers as Critical: rank by real impact so serious issues get fixed first.
- Forgetting APIs behind the web app; audit them too (see an API-specific checklist).
