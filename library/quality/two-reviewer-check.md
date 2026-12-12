---
name: two-reviewer-check
description: Requires two independent reviewers for high-risk changes, splitting focus between correctness and security or operations, enforced by branch rules.
category: quality
triggers: [two reviewers, second review, four eyes, dual approval, required reviewers, codeowners, high risk change review]
agents: [two-pass-review, code-review-jury, security-master]
---
# Two-reviewer check

High-risk changes are approved by two independent people with different focus areas before merge, and the repository enforces it so the rule cannot be skipped under pressure.

## When to use
- Changes to auth, payments, permissions, cryptography, data deletion, migrations or infrastructure.
- Compliance or customer contracts require separation of duties.
- Changes authored or heavily assisted by AI agents in critical areas.
- Production incidents traced to changes that only one person reviewed.

## Steps
1. Define high-risk paths explicitly in a list and in `CODEOWNERS`, for example:
   ```
   /src/auth/        @org/security-reviewers
   /src/billing/     @org/payments-owners
   /migrations/      @org/data-owners
   /infra/           @org/platform-team
   ```
2. Enforce in the hosting platform: branch protection or rulesets on the main branch with required approvals set to 2 for these paths, "require review from code owners" enabled, stale approvals dismissed on new commits, and the author unable to approve their own change.
3. Assign distinct roles so reviews are not duplicates:
   - Reviewer one: correctness, logic, edge cases, tests.
   - Reviewer two: security, data safety, operability (logging, rollback, migrations, performance).
4. Reviews must be independent: the second reviewer forms an opinion before reading the first reviewer's comments.
5. The author provides context for both: risk summary, what changed, how it was tested, rollback plan, and specific areas to scrutinize.
6. Each reviewer states what they checked in their approval comment (for example "checked authz on all three new endpoints and the migration rollback").
7. Any blocking comment from either reviewer blocks merge until resolved; disagreements go to the code owner lead, not to a third rubber-stamp approval.
8. Emergency path: allow a single-reviewer hotfix only with a documented incident reference and a mandatory second review after merge within one working day.
9. Audit quarterly: sample merged high-risk PRs and confirm two qualified approvals and meaningful review comments.

## Checks (done when)
- High-risk paths are listed in CODEOWNERS and protected with 2 required approvals.
- Self-approval is impossible and new commits dismiss earlier approvals.
- Each approval on a high-risk PR states what the reviewer checked.
- Emergency single-review merges have an incident reference and a completed follow-up review.

## Pitfalls
- Two reviewers who both skim, each assuming the other checked carefully. Assign distinct focus areas.
- Counting a reviewer who paired on writing the code as independent.
- Approvals that survive later force-pushes. Enable dismissal of stale approvals.
- Requiring two reviewers on everything, which slows trivial changes and trains people to rubber-stamp. Apply it by risk.
- Admin bypass used routinely. Restrict and log it.
