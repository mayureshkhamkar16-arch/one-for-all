---
name: subscription-dunning
description: Designs and runs a dunning flow for failed subscription payments with smart retries, customer emails, grace periods and clean cancellation.
category: operations
triggers: [dunning, failed payment, payment retry, involuntary churn, card expired, past due, grace period, recover revenue]
agents: [integrations, growth-master, backend-data-master]
---
# Subscription Dunning

Failed renewals are retried on a fixed schedule, customers get clear emails with a working update link, and accounts move through past due to canceled predictably.

## When to use
- Involuntary churn from declined cards is a visible share of total churn.
- You are launching subscriptions and need a failed-payment policy.
- Customers complain they were cut off without warning.
- Retries are hammering the processor with no pattern.

## Steps
1. Listen for the processor's failed invoice payment webhook (for example `invoice.payment_failed` in Stripe). Verify the signature, store the event id and process idempotently.
2. Classify the decline. Hard declines (stolen card, closed account, do not honor repeatedly) should not be retried blindly; soft declines (insufficient funds, processing error) are retryable.
3. Set a retry schedule within a fixed window, for example day 1, 3, 5, 7 after failure, at the customer's local morning. Many processors offer built-in smart retries; use one engine, not two.
4. Send dunning emails tied to attempts, not to a timer:
   - Attempt 1 failed: friendly notice, amount, update link.
   - Middle attempt: reminder with what stops working and when.
   - Final notice: exact cancellation date.
5. Make the update link a hosted, authenticated payment-update page that expires. Never ask for card numbers by email or chat.
6. Pre-dunning: email 7 to 14 days before a saved card expires. Enable card account updater if the processor supports it.
7. Define states and access: `active` -> `past_due` (full access during grace) -> `unpaid` or limited access -> `canceled`. Store the state in your app from webhooks, not by polling.
8. On recovery, clear the state, send a receipt and keep the original billing anchor unless policy says otherwise.
9. Track weekly: failure rate, recovery rate by attempt, recovered revenue, days to recover, involuntary churn.

```text
recovery_rate = recovered_invoices / failed_invoices  (same cohort, same window)
```

## Checks (done when)
- A test failed payment (processor test card or CLI trigger) walks through every state and email.
- Webhook replays do not send duplicate emails or double-transition state.
- Every email contains a working, expiring update link and the exact amount.
- Hard declines stop automatic retries.
- Recovery dashboard shows rate by attempt for the last cohort.

## Pitfalls
- Running your own retries on top of the processor's, which multiplies attempts and can trigger fraud flags.
- Cutting access on the first failure; most recoveries happen within the grace window.
- Sending emails from a no-reply address; customers reply with questions, so route replies to support.
- Using local server time for schedules; store UTC, send in customer time zone.
- Consumer protection and card network rules on retries and cancellation notices differ by region; escalate to legal counsel before changing cancellation terms.
