# Vibe coding pitfalls and how one-for-all prevents them

Sources behind this list: public research and industry write-ups from 2025 and 2026 (Veracode, USENIX Security 2025, Snyk, Socket, Kaspersky, Cloud Security Alliance, InfoWorld). Reported figures vary by study and language. Treat them as directional: roughly 45 percent of AI-generated samples had security flaws in one major study, and about 20 percent of AI-suggested packages did not exist in another.

| Pitfall | Why it happens | Prevention and detection |
|---|---|---|
| Skipping requirements, one-shot prompts | Speed over scoping | Stages 1 to 4. No code before an approved plan |
| Hallucinated packages and slopsquatting | The model invents plausible names that attackers then register | Verify every package in the official registry, pin, use a lockfile, run an audit |
| Cross-site scripting | Output is not escaped for its context | Escape on output, use framework auto-escaping, add a CSP, test with payloads |
| SQL and command injection (CWE-89, CWE-78, CWE-94) | String-built queries and shell calls | Parameterized queries, no shell with user input, allowlists |
| Missing authentication or authorization (CWE-306), broken access control, absent row-level security | The happy path works, so checks are forgotten | Authorization matrix test: every endpoint, every role, other users' ids |
| Unrestricted file upload (CWE-434) | Trusting file names and types | Allowlist type by content, random names, size cap, no execution in upload paths |
| Integer overflow and rounding (CWE-190) | Float money, unchecked arithmetic | Integer minor units, bounds checks |
| Secrets in client code or the repo | Keys pasted into prompts and files | Environment variables, secret scanning, rotate anything exposed |
| Wildcard CORS, debug mode in production, insecure defaults | Copied tutorial configs | Production config review, security headers check |
| Race conditions and double submits | Works in single-user tests | Transactions, unique constraints, idempotency keys, a concurrency test |
| No timeouts, retries or error handling | Optimistic code | Timeouts everywhere, explicit error paths, structured logs |
| N+1 queries and missing indexes | No load in dev | EXPLAIN on hot queries, query count assertions |
| Overwriting working code, unrequested refactors | The model rewrites whole files | Smallest diff rule, diff review, record reasons |
| Giant files, duplicated logic, comments that restate code | No design pass | One responsibility per file, reuse check, comment policy |
| Tests that prove nothing | Mocks hide failures, assertions repeat the code | Red-green check, independent expected values, integration test at the seam |
| Claiming success without running anything | Confident wording | Evidence rule in Stage 7 |
| Missing states, no mobile, no accessibility | Only the demo path was built | State checklist, device widths, axe or equivalent run |
| No environments, backups, rollback or monitoring | Treated as a demo | Stage 7 release checklist |

## Process gates that make the obvious mistakes hard to ship

Tests, type checks, linters, security checks, dependency audit, accessibility check and observability requirements run before code is accepted, not after.
