---
name: ab-test-statistics
description: Designs and analyzes A/B tests with power calculations, guardrail metrics, correct significance tests and pre-registered decision rules.
category: data
triggers: [ab test, a/b test, experiment, statistical significance, sample size, p value, confidence interval, split test]
agents: [growth-master, product-jury]
---
# A/B test design and analysis

An experiment that is large enough to detect the effect you care about, analyzed with the right test, and decided by rules written before launch.

## When to use
- Testing a product, pricing page or onboarding change on live traffic.
- Someone wants to "see if it is significant" after a test already ran.
- Deciding how long a test must run.
- Results look too good or swing day to day.

## Steps
1. Pre-register in a short doc: hypothesis, primary metric, guardrail metrics (errors, latency, refunds, unsubscribes), randomization unit (user, account, session), minimum detectable effect (MDE), alpha (usually 0.05), power (usually 0.8), and the decision rule.
2. Compute sample size per arm before launch. For a conversion rate with baseline p and absolute MDE d, a two-sided test needs roughly `n = 2 * (1.96 + 0.84)^2 * p * (1 - p) / d^2` per arm at alpha 0.05 and power 0.8. Example: p = 0.05, d = 0.005 needs about 30,000 per arm. Use `statsmodels` power functions for exact values.
3. Duration: at least the sample size and at least one full weekly cycle (often two) to cover weekday effects.
4. Randomize by a stable id with a hash (for example hash of experiment id plus user id modulo 100) so users stay in one arm. Log exposure only when the user actually sees the change.
5. Check sample ratio mismatch (SRM) daily: a chi-square test of observed arm counts vs the intended split; p below 0.001 means the assignment or logging is broken and results are invalid until fixed.
6. Analyze the primary metric with the test that fits: two-proportion z-test or chi-square for conversions, Welch's t-test for means, a bootstrap or Mann-Whitney for heavy-tailed values like revenue. Report the effect with a confidence interval, not only a p-value.
7. Ratio metrics where the unit of randomization differs from the unit of analysis (clicks per session with user randomization) need the delta method or bootstrap at the user level.
8. Do not stop early on a significant peek. If you need early stopping, plan a sequential method (group sequential boundaries or always-valid inference) up front.
9. Multiple metrics or variants: control false positives with Holm or Benjamini-Hochberg corrections, and treat secondary metrics as exploratory.
10. Variance reduction: CUPED using the pre-period value of the metric as a covariate can cut required sample size substantially.
11. Decide by the pre-registered rule, check guardrails, and write up effect size, interval, and practical significance.

## Checks (done when)
- Pre-registration doc exists with MDE, sample size and decision rule dated before launch.
- SRM check passes for the full run.
- Result reports effect, confidence interval and test used.
- Guardrail metrics show no significant harm.
- Raw data and analysis notebook are saved for audit.

## Pitfalls
- Peeking daily and stopping at the first p below 0.05 inflates false positives far above 5 percent.
- Underpowered tests report "no effect" when the test simply could not detect one.
- Novelty effects: early lifts that fade; check the effect by week.
- Randomizing by session while the metric is per user double counts users across arms.
- Treating statistical significance as business significance; compare the interval against the cost of change.
