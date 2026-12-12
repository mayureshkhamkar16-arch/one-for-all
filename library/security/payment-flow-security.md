---
name: payment-flow-security
description: Secures checkout and payment flows with tokenized card capture, verified webhooks, idempotency and server-side amounts to stop fraud and double charges.
category: security
triggers: [payment security, checkout security, webhook signature, idempotency key, pci dss, payment fraud, double charge, refund abuse, card testing]
agents: [security-master, ecommerce-master, backend-data-master]
---
# Payment flow security

A checkout where card data never touches your servers, prices and amounts come from the server, webhooks are verified, and retries can never charge twice.

## When to use
- Building or changing checkout, subscriptions, wallets, refunds or payouts.
- Integrating a payment service provider or a new local payment method.
- After card testing attacks, chargebacks spikes or double-charge complaints.
- Preparing for a PCI DSS self-assessment.

## Steps
1. Reduce card data scope: use the provider's hosted page, hosted fields or redirect so card numbers go straight to the provider. Your systems store only tokens and the last four digits.
2. Compute the amount on the server from your own catalog, cart and tax rules, in integer minor units (cents, paise, pence) with currency. Ignore any price or total sent by the client.
3. Create the payment intent or order server-side with an idempotency key tied to the cart or order id, and reuse the same key on retries.
4. Treat the browser redirect after payment as a hint only. Mark orders paid only after a verified webhook or a server-to-server status check.
5. Verify webhooks: check the signature with the provider's library over the raw request body, enforce the timestamp tolerance, use a secret from env (`<WEBHOOK_SECRET>`), and reject on failure.
6. Make webhook handling idempotent: store processed event ids with a unique constraint and process each once; handle out-of-order events by checking current state.
7. Match amounts: confirm the paid amount and currency equal the order total before fulfilment.
8. Protect state transitions in one database transaction with row locking, so concurrent requests cannot fulfil, refund or redeem twice.
9. Use strong customer authentication or 3-D Secure where required or risky; the provider's risk tools help with card testing.
10. Rate limit payment attempts per user, card fingerprint and IP; add bot checks on checkout.
11. Restrict refunds and payouts: role-based approval, limits per user and per day, refunds only to the original method, full audit log.
12. Reconcile daily: provider settlement reports against your orders; alert on mismatches.

## Checks (done when)
- No card number, CVC or full track data is stored or logged anywhere (grep logs and DB).
- Changing the client-side price does not change the charged amount (tested).
- Unsigned or replayed webhooks are rejected (tested).
- Retrying the same checkout request never creates a second charge (tested).
- Refunds require authorization and are logged; daily reconciliation runs.

## Pitfalls
- Parsing the webhook body to JSON before verifying, which breaks the signature check; verify the raw bytes.
- Using floats for money.
- Fulfilling on the success redirect, which attackers can call directly.
- Logging full provider payloads that include personal data without redaction.
- Compliance scope and liability questions (PCI DSS level, local payment rules) need a qualified assessor or counsel; escalate rather than guess.
