---
name: security-review
description: Reviews a code change or pull request for exploitable security flaws and returns ranked findings with fixes, before merge or release.
category: security
triggers: [security review, review this pr for security, is this code safe, secure code review, audit this diff, vulnerability review, check for security bugs]
agents: [security-master, code-review-jury, red-team-self]
---
# Security review of a code change

A short list of real, reproducible security findings for one diff, each with severity, file and line, impact and a concrete fix, plus an explicit "no issues found" for the areas checked.

## When to use
- Before merging a pull request that touches auth, payments, file handling, queries, templates or infrastructure.
- When a change adds a new endpoint, background job, webhook or third-party integration.
- Before a release that bundles many unreviewed commits.
- When an automated scanner flagged something and a human judgment is needed.

## Steps
1. Get the exact diff and its base: `git diff --stat origin/main...HEAD` then `git diff origin/main...HEAD`. Review the merge base, not your local branch tip.
2. Map the change: list new entry points (routes, handlers, CLI commands, queue consumers), new data stores, and any code that crosses a trust boundary (user input, network, files, env, LLM output).
3. For each entry point trace input to sink. Check sinks in this order:
   - Queries and commands: SQL, NoSQL, shell, LDAP, template rendering, `eval`, deserialization.
   - Access control: is the caller authenticated, and is ownership or tenant checked on every object id?
   - Outbound requests: user-controlled URLs (SSRF), redirects, webhook targets.
   - Files: paths built from input, upload handling, archive extraction.
   - Output: HTML or JS contexts without encoding, headers built from input.
4. Check secrets and config: no keys in code or fixtures, no debug flags, no permissive CORS (`*` with credentials), no disabled TLS verification.
5. Check error paths: exceptions that fail open, stack traces returned to clients, partial writes without rollback.
6. Check dependencies added in the diff: name typos, maintainer, install scripts, pinned version in the lockfile.
7. Confirm each suspected issue by reading the surrounding code or writing a failing test. Drop anything you cannot show a path for.
8. Rate each finding: Critical (remote, unauthenticated, data or money), High (authenticated abuse, cross-tenant), Medium (needs unusual conditions), Low (hardening).
9. Write findings as: `[High] src/api/orders.ts:88 Missing owner check on GET /orders/:id. Any logged-in user reads any order. Fix: filter by order.userId == session.userId and return 404 otherwise.`
10. List what was checked and clean, so the reviewer knows coverage.

## Checks (done when)
- Every new entry point in the diff appears in the review with its result.
- Each finding has severity, file:line, impact in one sentence, and a fix.
- Each Critical or High finding has a reproduction or a failing test.
- No finding relies on a guess about code you did not read.
- Secrets, dependency changes and error handling were explicitly covered.

## Pitfalls
- Reviewing only the changed lines: a safe-looking change can remove a check that lives elsewhere. Read the callers.
- Padding the report with style issues and theoretical risks. Real findings get lost; keep hardening notes in a separate short list.
- Trusting framework defaults without checking the version and config actually in use.
- Missing client-side only checks: a hidden button is not authorization.
- Forgetting non-HTTP entry points such as queue consumers, cron jobs and admin scripts.
