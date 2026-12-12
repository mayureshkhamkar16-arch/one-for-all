---
name: defi-amm-review
description: Reviews a DeFi AMM, vault or swap integration for price manipulation, slippage, rounding and flash loan risks, with invariant tests and safe defaults.
category: security
triggers: [defi security, amm review, slippage protection, flash loan attack, price manipulation, twap oracle, erc4626 inflation, sandwich attack, liquidity pool review]
agents: [security-master, red-team-self, test-swarm]
---
# DeFi AMM and vault review

An AMM, vault or swap integration whose pricing cannot be cheaply manipulated within one transaction, whose math rounds safely, and whose users are protected by slippage and deadline limits.

## When to use
- Building or forking a constant product or stable swap pool.
- Integrating swaps, lending or vaults into a protocol or app.
- Using on-chain prices for collateral, liquidation or minting.
- Launching an ERC-4626 style vault.

## Steps
1. Write the core invariant: for a constant product pool, `reserveX * reserveY` must not decrease across a swap after fees. Encode it as an invariant test.
2. Prices: never use a pool's current spot reserves as an oracle for lending or minting. Use a time-weighted average or an external feed with staleness checks, and compare sources where possible.
3. Flash loan model: assume an attacker has unlimited capital for one transaction. For every function, ask what happens if reserves, balances or share price are pushed far before and restored after.
4. User protection on swaps: require `amountOutMin` (or `amountInMax`) and a `deadline`; reject zero slippage bounds from integrators; quote off-chain and pass bounds in.
5. Vault share math: guard against the first depositor inflation attack with virtual shares and assets, a minimum initial deposit, or dead shares; round shares down on deposit and up on withdraw.
6. Fees and rounding: compute fees in base units with multiply-then-divide; fuzz tiny and huge amounts; make sure repeated small swaps cannot extract value through rounding.
7. Token behavior: handle fee-on-transfer and rebasing tokens or explicitly reject them; use the balance delta, not the requested amount.
8. MEV exposure: document sandwich risk, and offer private transaction submission or batch auctions if the app sends user swaps.
9. Admin risk: fee changes, pausing and oracle changes behind timelock and multisig, with on-chain events.
10. Test on a mainnet fork with real tokens and simulate manipulation scenarios in Foundry invariant tests.

## Checks (done when)
- The pool invariant holds under fuzzed swap, add and remove sequences.
- No pricing decision for lending, minting or liquidation uses same-block spot reserves.
- Every swap path enforces a minimum output and a deadline.
- The vault resists the first depositor inflation scenario in a test.
- Admin parameter changes are timelocked and emit events.

## Pitfalls
- Reading `getReserves()` as a price for collateral, the classic flash loan target.
- Letting integrators pass `amountOutMin = 0`.
- Rounding share math in the user's favor.
- Ignoring donation attacks that change balances without going through deposit functions.
- Shipping without an independent audit; escalate to professional auditors and counsel, as this review is not financial or legal advice.
