---
name: prediction-market-risk
description: Manages risk for prediction market positions with bankroll limits, fractional Kelly sizing, correlation checks, fees, liquidity and resolution risk.
category: operations
triggers: [position sizing, kelly criterion, bankroll management, market exposure, prediction market risk, correlated bets, max drawdown, resolution risk]
agents: [research-streams, red-team-self]
---
# Prediction Market Risk

Positions are sized from a written bankroll policy, total exposure and correlation are capped, and non-price risks such as fees, liquidity and resolution disputes are counted. This is risk guidance, not financial advice.

## When to use
- Deciding how much to put on a market where you think you have an edge.
- Several open positions depend on the same underlying event.
- Losses have exceeded what was planned.
- Setting rules before anyone on a team trades.

## Steps
1. Set a bankroll you can afford to lose entirely, separate from other funds. Write limits: max per position (for example 2 to 5 percent), max total open exposure, max loss per month that pauses trading.
2. Compute edge after costs. For a binary contract at price `c` with your probability `p`:

```text
edge = p - c - fees_and_spread_per_unit
full_kelly_fraction = (p - c) / (1 - c)     # buying YES, before costs
stake = bankroll * full_kelly_fraction * 0.25   # quarter Kelly
```

   Use a fraction of Kelly (a quarter or less) because your `p` is an estimate with error.
3. Skip trades where the edge is smaller than your estimate's plausible error.
4. Group positions by underlying driver (same election, same company, same data release). Cap exposure per group as if it were one position.
5. Check liquidity: can you exit at a reasonable price? Size so your order is a small part of visible depth.
6. Account for resolution and platform risk: ambiguous criteria, delayed resolution locking capital, platform solvency, withdrawal limits, and rule changes.
7. Account for time value: capital locked for months has an opportunity cost; compare the annualized return.
8. Keep a ledger: entry price, size, fees, thesis, exit, result. Review monthly for edge by category and calibration.
9. Stop rules: pause after hitting the monthly loss limit and review before resuming.

## Checks (done when)
- Written bankroll and limits exist before the first trade.
- Each position records estimated probability, edge after costs and stake calculation.
- Exposure per correlated group is under its cap.
- Liquidity and resolution risks are noted per position.
- Monthly review compares realized results with forecast calibration.

## Pitfalls
- Full Kelly on overconfident estimates, leading to large drawdowns.
- Treating related markets as independent bets.
- Ignoring fees and spreads that erase small edges.
- Chasing losses by increasing size; follow the stop rule.
- Escalate to a licensed financial adviser or lawyer before committing material money, when tax treatment or legality in your jurisdiction is unclear, or if trading stops being within planned limits.
