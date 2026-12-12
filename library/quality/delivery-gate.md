---
name: delivery-gate
description: Applies a final pass or fail gate before work is handed over, checking scope, verification evidence, tests, docs, security and known risks.
category: quality
triggers: [definition of done, delivery gate, ready to ship, handoff check, done criteria, acceptance check, final check before merge]
agents: [qa-jury, slop-guard, plan-critic]
---
# Delivery gate

Work is only handed over when it meets every acceptance criterion with evidence, nothing in scope is missing, and remaining risks are written down for the receiver.

## When to use
- Before marking a ticket done, opening a PR for final review, or handing work to a client.
- At the end of an agent run, before reporting completion.
- When "done" has meant different things to different people.
- Before demoing a feature to stakeholders.

## Steps
1. Restate the acceptance criteria from the ticket or request as a numbered list. If none exist, write them now and confirm with the requester.
2. For each criterion, attach evidence: test name, command output, screenshot, URL, or log line. A criterion with no evidence is not met.
3. Scope check: compare the diff to the request. Anything requested but missing is a fail. Anything added that was not requested is flagged for the reviewer.
4. Verification evidence: build, typecheck, lint and tests pass in one run; the feature was exercised for real outside tests.
5. Tests: new behavior and bug fixes have tests; no skipped, focused or deleted tests to get green.
6. Quality basics: no debug output, commented-out code, TODO without a ticket, hardcoded secrets, or placeholder text.
7. Security and data: inputs validated at trust boundaries, authorization checked on new paths, migrations reversible, no personal data in logs.
8. User-facing quality where relevant: error and empty states, accessibility basics (keyboard, labels, contrast), works at mobile width.
9. Docs: README, API docs, changelog, config docs and runbooks updated for changed behavior.
10. Write the handoff note: what changed, how it was verified, what was not verified and why, known limitations, follow-up tickets, and how to roll back.
11. Decide: pass only if all required items pass. Otherwise list the failing items and fix them before handoff.

## Checks (done when)
- Every acceptance criterion has linked evidence.
- The diff matches the requested scope with extras flagged.
- Verification commands and their results are included in the handoff.
- Unverified parts and known risks are written down, not implied as working.
- Docs and changelog reflect the change.

## Pitfalls
- Marking done because code is written. Done means verified against criteria.
- Hiding gaps. A note saying "not tested on Safari" is better than a surprise.
- Gold-plating with unrequested features that add review load and risk.
- Letting the gate become a rubber stamp. Any missing evidence is a fail.
- Skipping docs because "the code is self-explanatory". Config, ops and API users need the docs.
