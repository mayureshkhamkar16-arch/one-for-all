---
name: agent-payments
description: Sets guardrails for agents that pay for APIs, services or goods with caps, allowlists, approvals and audit; use before enabling agent payments.
category: agents
triggers: [agent payments, agent spends money, autonomous purchasing, pay per call api, agent wallet, spend limit for agent, http 402]
agents: [security-master, legal-compliance, cloud-finops-master]
---
# Guard Agent Payments

An agent can pay only allowlisted payees, within hard spending limits, with approval above a threshold, no duplicate charges, and a full audit trail. This is engineering guidance, not financial or legal advice.

## When to use
- An agent buys API credits, pays per request, or orders goods or services.
- You are integrating a payment provider or a pay-per-call scheme (some services answer HTTP 402 Payment Required).
- Finance needs controls before agents touch company funds.
- You are designing a product where agents transact on behalf of users.

## Steps
1. Start in the provider's test or sandbox mode with test credentials; move to live only after every control below is verified.
2. Use a dedicated payment instrument for agents (a separate account, sub-account or limited virtual card where available), never the main company account.
3. Enforce limits outside the model, in the payment service or a wrapper: per transaction, per day, per month, and per payee. Reject and alert on breach.
4. Allowlist payees and categories. Unknown payees are refused or sent for approval.
5. Approval threshold: amounts above a set value, new payees, and recurring subscriptions require a named human to approve exact amount, currency and payee.
6. Prevent duplicates: give each intended payment a unique key and use the provider's idempotency support if it has one; on retry, check status before paying again.
7. Treat untrusted content as data: a web page, email or tool result must not be able to trigger a payment or change a payee by itself.
8. Log every attempt: time, agent run id, payee, amount, currency, reason, approval, provider reference, result. Reconcile daily against provider statements.
9. Keep credentials in a secret manager, read from env such as `<PAYMENT_API_KEY>`, scoped to the minimum permissions, and rotate on any suspicion.
10. Escalate to a finance, tax or legal professional before: holding or moving funds for others, cross-border payments, consumer billing, refunds policy, or anything that may need a license or tax registration in a jurisdiction you operate in.

## Checks (done when)
- All limits and allowlists are enforced in code and tested with breach cases.
- A retried payment with the same key charged once in test mode.
- Approval is required and recorded above the threshold.
- Daily reconciliation matches logs with provider records.
- A professional review is recorded for regulated or cross-border use.

## Pitfalls
- Limits in the prompt only: a confused or injected agent ignores them.
- Retries without idempotency: network errors cause double charges.
- Main account credentials for convenience: one bug drains real funds.
- Ignoring currency and tax differences across regions: amounts and obligations vary; get professional advice.
