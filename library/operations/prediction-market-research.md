---
name: prediction-market-research
description: Researches prediction market questions by reading resolution rules, building base rates, weighing evidence and turning prices into calibrated probabilities.
category: operations
triggers: [prediction market, event odds, market probability, forecast question, resolution criteria, base rate, calibrated forecast, implied probability]
agents: [research-streams, source-verifier]
---
# Prediction Market Research

A market question gets a written probability estimate with base rates, evidence, the exact resolution rule and a comparison with the market price. This is research guidance, not financial advice.

## When to use
- Estimating the probability of an event listed on a prediction market.
- Checking whether a market price looks mispriced against evidence.
- Building a repeatable forecasting process for a team.
- Reviewing past forecasts for calibration.

## Steps
1. Read the resolution criteria word by word: what counts, the source used to resolve, deadline and time zone, edge cases (ties, delays, cancellations). Many errors come from forecasting a different question.
2. Convert the price to an implied probability. For a binary contract paying 1 unit, price 0.62 means about 62 percent before fees and spread. Note the bid-ask spread and volume; thin markets are noisy.
3. Find a base rate from a reference class (how often similar events happened in comparable situations). Write the class and count.
4. Adjust from the base rate with specific evidence, one factor at a time, and note how much each moves the estimate.
5. Seek the strongest case against your view; check primary sources (official schedules, filings, data releases) over commentary.
6. State the estimate as a number with a short rationale and what would change it. Use the log format:

```text
date | question id | market price | my estimate | base rate | key evidence | update triggers
```

7. Update on new information in proportion to its strength; record each update with time and reason.
8. After resolution, score with the Brier score `(p - outcome)^2` and review calibration across many forecasts.
9. Check legality and platform rules where you live before any participation; availability differs by country.

## Checks (done when)
- Resolution criteria are quoted in the notes, including source and deadline.
- A base rate with its reference class is recorded.
- The final estimate is a number with rationale and update triggers.
- Market price, spread and volume are recorded at the time of the estimate.
- Resolved forecasts are scored and included in a calibration review.

## Pitfalls
- Forecasting the headline instead of the exact resolution wording.
- Treating a thin market price as consensus.
- Anchoring on the market price before forming your own estimate; write yours first.
- Overreacting to one news story; weigh it against the base rate.
- Escalate to a licensed financial or legal professional before trading with significant money, when legal status in your jurisdiction is unclear, or if gambling-like behavior is a concern.
