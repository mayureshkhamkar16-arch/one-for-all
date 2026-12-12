---
name: smart-contract-security
description: Reviews Solidity smart contracts for reentrancy, access control, oracle and upgrade flaws using tests, fuzzing and static analysis before deployment.
category: security
triggers: [smart contract security, solidity audit, reentrancy, slither, foundry fuzz, contract review, upgradeable proxy, evm security]
agents: [security-master, red-team-self, test-swarm]
---
# Smart contract security review

A contract set that passed static analysis, unit, fuzz and invariant tests, with known risk classes checked by hand, ready for an independent audit before it holds real funds.

## When to use
- Before deploying or upgrading any contract that holds or moves value.
- After changing access control, math, oracle reads or external calls.
- Preparing a codebase for an external audit.
- After a similar protocol was exploited and you want to check for the same bug class.

## Steps
1. Freeze the scope: commit hash, compiler version (pin `pragma solidity 0.8.x;` exactly), contracts in scope, and deployment and upgrade plan.
2. Write down invariants in plain words (for example "sum of balances equals total supply", "only the owner can pause", "a user can always withdraw their own deposit").
3. Run static analysis and read every result:
   ```bash
   slither . --exclude-dependencies
   ```
4. Check by hand for the main classes:
   - Reentrancy: checks-effects-interactions order, `nonReentrant` on functions with external calls, cross-function and read-only reentrancy.
   - Access control: every state-changing function has the intended modifier; initializers cannot be called twice; no `tx.origin` auth.
   - External tokens: use `SafeERC20` for transfers; handle tokens that return no bool, charge fees or rebase.
   - Oracles: no spot AMM price as an oracle; check staleness and decimals of price feeds.
   - Math: rounding direction favors the protocol; `unchecked` blocks justified; division before multiplication avoided.
   - Upgrades: storage layout preserved, implementation initialized or initializers disabled, upgrade rights behind a timelock or multisig.
   - Denial of service: unbounded loops over user arrays, push payments that can revert.
5. Write unit tests for every function, then fuzz and invariant tests with Foundry (`forge test`, functions prefixed `invariant_` with a handler contract).
6. Run tests on a mainnet fork for integrations (`forge test --fork-url $RPC_URL`), with the RPC URL from env.
7. Plan operations: pause mechanism, timelocked admin actions, multisig keys, monitoring of large transfers, an incident runbook.
8. Get at least one independent professional audit for contracts that will hold meaningful value, and consider a bug bounty after launch.

## Checks (done when)
- Slither findings are fixed or documented as false positives.
- Every written invariant has a passing invariant or fuzz test.
- Admin and upgrade functions require a multisig or timelock, verified on the deployed address.
- Fork tests pass against the real integrated contracts.
- An external audit report exists, or the risk of skipping it is accepted in writing by the owners.

## Pitfalls
- Trusting `transfer` return values on non-standard tokens; use SafeERC20.
- Deploying an upgradeable proxy whose implementation is left uninitialized.
- Using a single EOA as owner of a production contract.
- Treating an audit as a guarantee; audits are time-boxed samples. Escalate to qualified auditors and legal counsel before handling user funds.
- Changing code after the audit without a re-review of the diff.
