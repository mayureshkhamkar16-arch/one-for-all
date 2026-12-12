---
name: growth-log
description: Keeps a growth experiment log with hypotheses, metrics, results and decisions in one place; use when running regular growth tests.
category: growth
triggers: [growth log, experiment log, growth experiments, ab test log, hypothesis, ice score, test backlog, growth sprint]
agents: [growth-master, project-memory, benchmark-suite]
---
# Growth experiment log

Maintains a single log of growth experiments so the team prioritizes well, does not repeat failed tests, and learns from every result.

## When to use
- The team runs A/B tests or growth experiments every week or month.
- Past test results are scattered across chats and slides.
- Ideas outnumber capacity and need a fair ranking.
- New team members keep proposing tests that already ran.

## Steps
1. Create one log (sheet, database or markdown table) with these fields:
   - id, date opened, owner, funnel stage (acquisition, activation, retention, revenue, referral).
   - Hypothesis: "Because [evidence], we believe [change] for [audience] will [effect on metric]."
   - Primary metric, guardrail metrics, minimum detectable effect, sample size, planned duration.
   - Priority score, status (idea, ready, running, analyzing, done), result, decision, learning, links.
2. Score ideas with a simple model such as ICE (impact, confidence, ease, each 1 to 10) and sort the backlog. Confidence must reflect evidence, not enthusiasm.
3. Before starting, calculate sample size from baseline conversion and minimum detectable effect, and fix the duration in full weeks to cover weekday cycles. Do not stop early when it looks good.
4. Record the exact variant definition, traffic split, start date and any concurrent changes (pricing, campaigns, outages).
5. At the end, record: result per variant with confidence interval or p-value, guardrail impact, sample size reached, and whether the result is significant.
6. Decide and write it down: ship, iterate, or kill. Include why.
7. Write the learning in one or two sentences that will help a future test, for example "Social proof near the price raised checkout starts but not purchases."
8. Review the log monthly: win rate, average effect size, velocity (tests per month), and which funnel stages are under-tested.
9. Tag learnings by theme (pricing, onboarding, copy, design) so people can search before proposing new tests.

## Checks (done when)
- Every running test has a written hypothesis, primary metric and planned sample size.
- No test was stopped before its planned sample without a documented reason.
- Every finished test has a decision and a learning.
- A monthly review summary exists.
- Inconclusive results are logged as clearly as wins.

## Pitfalls
- Peeking daily and stopping on the first significant result inflates false positives.
- Logging only wins hides what does not work; record every outcome.
- Several overlapping tests on the same page and audience contaminate each other; coordinate in the log.
- Measuring clicks when the goal is revenue; pick the metric closest to value.
- Vague hypotheses ("make it better") cannot be wrong, so they teach nothing.
