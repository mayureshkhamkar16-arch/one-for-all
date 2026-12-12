---
name: intent-driven-development
description: Captures intent as goal, constraints and acceptance examples before an agent builds, then verifies against it; use to stop wrong builds.
category: agents
triggers: [intent spec, define intent first, acceptance examples, spec before code, what should it do, clarify requirements, intent driven]
agents: [spec-writer, plan-critic, tdd-loop]
---
# Develop From a Written Intent

A short intent document with concrete examples drives the build, and the result is accepted only when it matches those examples and constraints.

## When to use
- Requests are vague ("make the export better") and agents fill gaps with guesses.
- Results are technically fine but not what the requester wanted.
- Several agents or people must build parts of the same feature consistently.
- You want acceptance tests that come from the requester's own words.

## Steps
1. Write the intent in under a page:
   ```
   Goal: users can export filtered orders as CSV
   Who: support staff, weekly
   Must: respect current filters; include order id, date, total, status
   Must not: include customer payment details
   Limits: up to 50k rows in under 10 s
   Out of scope: scheduled exports
   ```
2. Add 3 to 7 acceptance examples as input and expected output, including one edge case and one thing that must not happen.
3. List open questions and get answers from the requester before building; record the answers in the intent.
4. Have the agent restate the intent and propose a plan; check the plan covers every must, must not and limit.
5. Turn examples into tests first (unit, integration or end to end as fits), and confirm they fail before implementation.
6. Build in slices; each slice names which examples it satisfies.
7. Verify: run all example tests, check limits (time, size) with a measurement, and check every must not explicitly.
8. Review with the requester using the examples, not the code. Any change to intent updates the document first, then the tests.

## Checks (done when)
- The intent has goal, must, must not, limits and out of scope.
- Every acceptance example is an automated or scripted check.
- All open questions are answered and recorded.
- Limits were measured, not assumed.
- The requester confirmed the result against the examples.

## Pitfalls
- Intent written as a solution ("add a button"): state the outcome and let design follow.
- Examples only for the happy path: include edge cases and forbidden outcomes.
- Changing behaviour without updating the intent: the document and tests drift apart.
- Over-long specs: nobody reads them. Keep to a page plus examples.
