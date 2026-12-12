---
name: trading-agent-security
description: Secures an automated or AI trading agent with scoped keys, hard risk limits, simulation and kill switches so bugs or injected data cannot drain funds.
category: security
triggers: [trading bot security, ai trading agent, exchange api key security, crypto bot safety, kill switch, risk limits, wallet key custody, algo trading safety]
agents: [security-master, ai-engineering-master, red-team-self]
---
# Trading agent security

A trading bot or AI agent whose keys cannot withdraw funds, whose orders pass hard limits outside the model, and which can be stopped within seconds.

## When to use
- Connecting a bot or LLM agent to an exchange, broker or on-chain wallet.
- Letting an agent read news, social posts or market data that could carry injected instructions.
- Moving a strategy from paper trading to real funds.
- Reviewing an existing bot after a loss or an unexplained order.

## Steps
1. Scope API keys: trade-only permissions, withdrawals disabled, IP allowlist on the exchange side where offered, separate keys per bot and environment. Load keys from a secret manager or env (`<EXCHANGE_API_KEY>`), never from the prompt or code.
2. On-chain: use a dedicated hot wallet holding only working capital, or a smart account with spending limits and allowlisted contracts; keep reserves in a separate wallet the bot cannot sign for.
3. Enforce risk limits in deterministic code between the agent and the venue: max order size, max position per asset, max daily loss, max orders per minute, allowed symbols and venues. Reject anything outside, regardless of what the model says.
4. Validate agent output against a strict schema (side, symbol, quantity, limit price) and reject market orders above a size threshold.
5. Simulate before sending: dry-run on-chain transactions and check expected balance changes; compare order prices against an independent reference price and reject large deviations.
6. Treat all external text (news, posts, token names, memos) as untrusted data; the agent that reads it should not hold direct order tools without the limit layer.
7. Require human approval above a size or loss threshold and for any new asset or venue.
8. Build a kill switch: one command or flag that cancels open orders, stops new orders and revokes or disables keys; test it monthly.
9. Log every decision with inputs, model output, limit check result and venue response; alert on limit hits, rejected orders and PnL drawdown.
10. Run in paper or testnet mode first, then with small capital, and compare behavior to the backtest.

## Checks (done when)
- Exchange keys cannot withdraw (verified in the exchange settings).
- Orders outside limits are rejected in tests regardless of model output.
- The kill switch stops trading and cancels orders within a minute in a drill.
- Injected instructions in news or token metadata do not produce orders in tests.
- Full decision logs exist and alerts reach a human.

## Pitfalls
- Giving the bot a key with withdrawal rights "for rebalancing".
- Putting risk limits only in the prompt.
- No staleness check on prices, so the bot trades on frozen data.
- Retry loops that resend orders after timeouts and double positions; use client order ids for idempotency.
- This is security guidance, not investment advice; escalate to licensed financial and legal professionals for regulatory and suitability questions.
