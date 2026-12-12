---
name: bug-bounty-triage
description: Triages incoming vulnerability reports from a bug bounty or disclosure program: validate, dedupe, rate severity, fix and reply within set timelines.
category: security
triggers: [bug bounty triage, vulnerability report, responsible disclosure, security.txt, vdp, cvss scoring, researcher report, disclosure policy]
agents: [security-master, legal-compliance, runbook-generator]
---
# Bug bounty and disclosure triage

A repeatable process that turns each external vulnerability report into a validated, scored and tracked issue, with fair, timely replies to the reporter.

## When to use
- Running a vulnerability disclosure program or a paid bug bounty.
- Receiving an unsolicited security report by email or social media.
- Setting up `security.txt` and a disclosure policy.
- When report volume grows and quality drops (duplicates, scanner output).

## Steps
1. Publish how to report: a policy page with scope, out-of-scope items, safe harbor language reviewed by counsel, and expected response times; add `/.well-known/security.txt` with at least `Contact:` and `Expires:` fields (RFC 9116).
2. Acknowledge each report within a set time (for example 2 business days) with a tracking id.
3. Validate in a safe environment: reproduce with your own test accounts on staging. Do not reuse any personal data the reporter captured beyond what is needed.
4. Deduplicate against open and fixed issues; credit the first valid report.
5. Check scope and impact: in-scope asset, real security impact, not a known accepted risk. Common low-value items: missing headers with no exploit path, self-XSS, clickjacking on pages with no actions, rate limits on non-sensitive forms.
6. Rate severity with a standard model (CVSS 4.0 base score) and adjust for business context; record both.
7. Set fix targets by severity (for example Critical 7 days, High 30, Medium 90) and open a ticket with an owner.
8. Keep the reporter informed at triage, fix and release. Ask before publishing their name.
9. After the fix, retest with the reporter's steps, then pay or credit per the published table.
10. Check if the bug class exists elsewhere and add a regression test or scanner rule.
11. Track metrics: time to acknowledge, time to triage, time to fix, duplicate rate.

## Checks (done when)
- `security.txt` is live, has an unexpired `Expires:` date and a monitored contact.
- Every report has a tracking id, a decision and a reply within the published time.
- Valid reports have a CVSS score, an owner and a fix target date.
- Fixed issues were retested with the original reproduction.
- A variant search was done for each valid finding.

## Pitfalls
- Silence: reporters who hear nothing often go public. Reply even when the answer is "not a vulnerability".
- Threatening good-faith researchers; it damages trust and may conflict with your own safe harbor. Escalate legal questions to counsel.
- Fixing the one URL reported and missing the same bug in sibling endpoints.
- Letting `security.txt` expire or route to an unmonitored inbox.
- Downgrading severity to reduce payouts; be consistent and publish your rules.
