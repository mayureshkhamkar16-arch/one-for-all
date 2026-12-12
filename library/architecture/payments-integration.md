---
name: payments-integration
description: Integrates a payment provider with server-side intents, hosted card entry, webhooks and reconciliation; use when adding checkout, refunds or subscriptions.
category: architecture
triggers: [payments, checkout, payment gateway, refunds, subscriptions, pci dss, 3d secure, reconciliation, payment webhook]
agents: [ecommerce-master, security-master, legal-compliance]
---
# Integrate payments safely

Money moves through a payment service provider (PSP) with card data never touching your servers, every state change confirmed by verified webhooks, and daily reconciliation that catches mismatches. This is engineering guidance, not financial, tax or legal advice.

## When to use
- Adding checkout, saved payment methods, refunds or subscriptions.
- Expanding to new regions with different payment methods or authentication rules.
- Orders show paid while the PSP shows failed, or the reverse.
- Preparing for a PCI DSS self-assessment.

## Steps
1. Choose a PSP that covers your regions, currencies and local methods (cards, wallets, bank transfers, real-time payment schemes). Use its official server SDK.
2. Keep card data out of your systems: use the PSP's hosted page, hosted fields or redirect flow. This greatly reduces PCI DSS scope (often to the simplest self-assessment level); confirm with your PSP and assessor.
3. Model money as integer minor units plus ISO 4217 currency; never floats. Respect currencies with 0 or 3 decimals.
4. Server-side flow: create your order (status `pending_payment`), create the PSP payment or intent with the amount computed on the server, your order id in metadata, and an idempotency key. The client only completes the authentication step the PSP requires.
5. Support strong customer authentication flows (for example 3-D Secure) where regulations or issuers require them; let the PSP drive the challenge.
6. Treat webhooks as the source of truth: verify the signature on the raw body, deduplicate by event id, and move the order to `paid` only on a confirmed success event or a server-side fetch of the payment status. Never trust the browser redirect alone.
7. Order state machine with explicit transitions: `pending_payment`, `paid`, `failed`, `refunded`, `partially_refunded`, `disputed`. Reject invalid transitions.
8. Refunds and captures go through the server with idempotency keys and an audit log of who triggered them.
9. Subscriptions: store the PSP customer and subscription ids; drive access from webhook events (renewed, payment failed, cancelled) with a grace period and dunning emails.
10. Reconcile daily: compare your ledger with PSP settlement or balance reports by transaction id and amount; alert on any mismatch.
11. Secrets: API keys from env or a secret manager (`<PSP_SECRET_KEY>`), separate test and live keys, restricted-permission keys where the PSP offers them.

## Checks (done when)
- No raw card number ever reaches your servers or logs (verified by log search and network review).
- Orders become paid only from verified webhooks or server-side status checks.
- Replaying the same webhook or retrying a payment request causes no double charge or double fulfilment.
- Daily reconciliation runs and reports zero unexplained mismatches.
- Test cards for success, decline, authentication challenge and refund pass in the sandbox.

## Pitfalls
- Trusting a client-sent amount or a success redirect: always compute and confirm on the server.
- Floating point money maths: rounding errors accumulate. Use integers or decimal types.
- Ignoring disputes and chargebacks: handle those webhooks and keep evidence.
- Mixing test and live keys across environments: separate and label them.
- Escalate to a professional when: setting tax rules, handling regulated payment methods or stored value, cross-border payouts, or a PCI DSS assessment; also when chargebacks or fraud losses rise.
