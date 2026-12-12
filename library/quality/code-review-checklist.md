---
name: code-review-checklist
description: Reviews a pull request with a prioritized checklist covering correctness, security, data, tests, performance and readability, with clear comment labels.
category: quality
triggers: [code review, review pr, pull request review, review checklist, review this diff, pr feedback, approve pr]
agents: [code-review-jury, two-pass-review, security-master]
---
# Code review checklist

Each pull request gets a review that finds real defects first and style last, with comments labeled by severity so the author knows what blocks merge.

## When to use
- Reviewing any pull request before merge.
- Self-reviewing your own diff before requesting review.
- Reviewing agent-generated changes, which need extra scrutiny on correctness and scope.
- Training new reviewers on what matters.

## Steps
1. Understand intent first: read the PR description and linked issue. If you cannot state what the change should do, ask before reviewing lines.
2. Check size. Over about 400 changed lines of logic, ask for a split unless it is mechanical.
3. Pull the branch and run it if the change is behavioral. Run tests locally for risky areas.
4. Review in this priority order:
   - Correctness: does it do what it claims? Edge cases: empty, null, zero, max, duplicates, concurrency, timezones, unicode.
   - Security: input validation at trust boundaries, authorization checks on every new endpoint or query, injection (SQL, shell, HTML), secrets in code or logs, unsafe deserialization.
   - Data: migrations reversible and backward compatible, transactions where multiple writes must succeed together, no data loss on failure.
   - Errors: failures handled, logged once, not swallowed; timeouts on external calls.
   - Tests: new behavior and bug fixes have tests that would fail without the change; tests assert outcomes.
   - Performance: N+1 queries, unbounded loops or result sets, work inside hot loops, missing indexes for new queries.
   - API and compatibility: breaking changes to public interfaces, config or events are flagged and versioned.
   - Readability: names, function size, dead code, comments that explain why.
   - Scope: no unrelated changes, debug code, or stray files.
5. Label every comment: `blocking:` (must fix), `suggestion:` (should consider), `nit:` (optional), `question:` (need to understand).
6. Point to the line and propose a fix or example, not just a problem.
7. Praise specific good decisions briefly. It teaches what to repeat.
8. Decide: approve, approve with nits, or request changes only for blocking items.
9. Re-review only the changes since your last review, and resolve threads that are addressed.

## Checks (done when)
- Reviewer can describe what the change does and why.
- Correctness, security, data and tests were each explicitly considered.
- Every comment has a severity label and a concrete suggestion where possible.
- Blocking issues are resolved or the PR is not approved.
- Review turnaround was within the team's target (often one working day).

## Pitfalls
- Spending the review on style the formatter should handle. Automate style, review logic.
- Approving large PRs after skimming. Ask for a split instead.
- Missing what is absent: no authorization check, no test, no migration rollback. Ask "what should be here but is not?".
- Vague comments ("this is confusing"). Say what is confusing and suggest an alternative.
- Blocking on personal preference. Use `nit:` and move on.
