---
name: token-decimals-safety
description: Handles token amounts and decimals safely across contracts, backends and UIs using integer math, explicit scaling and tests for odd token behavior.
category: security
triggers: [token decimals, erc20 decimals, usdc 6 decimals, wei conversion, parseunits, bigint token math, precision loss, fee on transfer token]
agents: [security-master, backend-data-master, test-swarm]
---
# Token decimals and amount safety

All token amounts stored and computed as integers in base units, converted with the token's real decimals, and tested against tokens that behave unusually.

## When to use
- Building wallets, exchanges, payment flows or dashboards that show token amounts.
- Writing contracts or backends that combine tokens with different decimals.
- Integrating a new token or chain.
- After a bug where amounts were off by a power of ten.

## Steps
1. Never assume 18 decimals. Read `decimals()` from the token contract (it is optional in the ERC-20 standard, so handle failure) and cache it per chain and address. Common values differ: many stablecoins use 6, wrapped bitcoin often uses 8.
2. Store and compute amounts as integers in base units: `uint256` on chain, `bigint` in JavaScript, `Decimal` or `int` in Python, `NUMERIC(78,0)` in SQL. Never use floating point.
3. Convert only at the edges with library helpers, for example `parseUnits("1.5", 6)` and `formatUnits(amount, 6)` in ethers or viem.
4. Scale explicitly when mixing tokens: normalize to a common precision (for example 18) with a documented helper, multiply before dividing, and state the rounding direction.
   ```solidity
   uint256 normalized = amount * 10 ** (18 - tokenDecimals); // require(tokenDecimals <= 18)
   ```
5. Round in the protocol's favor: round down what users receive, round up what they owe.
6. Handle odd tokens: fee-on-transfer (measure balance before and after), rebasing (track shares, not balances), tokens with blocklists or pausing, and tokens whose decimals exceed 18.
7. Validate user input: reject more fractional digits than the token supports instead of silently truncating, reject negatives and empty strings.
8. Price feeds have their own decimals; read them from the feed and normalize separately from token decimals.
9. Test with a matrix of 0, 6, 8, 18 and 24 decimals, plus a fee-on-transfer mock, with fuzzed amounts including 1 base unit and the max value.

## Checks (done when)
- No float type touches token amounts anywhere (grep for `parseFloat`, `Number(`, `float` near amount code).
- Decimals come from chain data or a verified registry, never a hardcoded default.
- Rounding direction is documented and tested for each conversion.
- Tests cover multiple decimals and a fee-on-transfer token.
- UI input rejects excess precision.

## Pitfalls
- `Number` in JavaScript loses precision above 2^53, which is under 0.01 of an 18-decimal token.
- Hardcoding decimals for a token address that differs per chain (bridged versions may use other decimals).
- Dividing before multiplying, truncating small amounts to zero.
- Comparing a price feed value with 8 decimals against an 18-decimal amount without scaling.
- Treating these checks as financial advice or a substitute for an audit of contracts holding value.
