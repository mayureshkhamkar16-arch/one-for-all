---
name: customer-billing-ops
description: Resolves customer billing tickets such as double charges, refunds, plan changes and failed cards, with an audit trail and safe money movements.
category: operations
triggers: [billing ticket, refund request, double charged, charged twice, change my plan, card declined, proration question, billing support]
agents: [integrations, ecommerce-master, runbook-generator]
---
# Customer Billing Operations

Every billing ticket ends with a verified account state, a correct money movement (or a documented reason for none) and a reply the customer can understand.

## When to use
- A customer reports a duplicate, unexpected or wrong charge.
- A refund, credit or plan change has to be issued by support.
- A card keeps failing and the customer asks why.
- You are writing the billing section of a support runbook.

## Steps
1. Identify the account from the ticket using two signals (email plus last 4 digits or invoice number). Never act on a name alone, and never ask the customer to send a full card number.
2. Pull the facts from the billing system, not the ticket: subscription status, last 3 invoices, payment attempts, refunds already issued, open disputes.
3. Classify the case:
   - Duplicate charge: two successful payments for one invoice or two invoices for one period.
   - Unrecognized charge: compare the statement descriptor and amount with invoices before assuming fraud.
   - Proration surprise: recompute the proration by hand and explain the line items.
   - Decline: read the decline reason code from the processor; do not guess.
4. Check for an open dispute or chargeback first. If one exists, do NOT refund; the processor will move the money and a refund would pay twice.
5. Choose the remedy using a written policy table:

| Case | Default remedy | Approval needed |
| --- | --- | --- |
| Confirmed duplicate | Full refund of the duplicate | None |
| Goodwill under a set limit | Account credit | None |
| Goodwill above the limit | Refund or credit | Team lead |
| Plan downgrade mid-cycle | Credit at next invoice | None |

6. Execute money movements through the billing provider's API or dashboard with an idempotency key built from the ticket id, so a retry never refunds twice.
7. Record in the ticket: invoice ids, refund or credit id, amount, currency, reason code, approver.
8. Reply with: what happened, what you did, the amount, when it lands (refunds often take several business days to show), and the next invoice date.
9. Tag the ticket with a root-cause label (proration, retry, descriptor, fraud) so weekly review can fix the source.

## Checks (done when)
- The account was verified with two independent signals.
- No open dispute existed before a refund was issued.
- The refund or credit id is recorded in the ticket with amount and currency.
- A second lookup shows the expected balance and subscription state.
- The customer reply states amount, timing and next billing date.

## Pitfalls
- Refunding while a chargeback is open, which pays the customer twice. Always check disputes first.
- Issuing refunds by hand in two tools (dashboard and accounting) and drifting; one system of record, sync the other.
- Mixing currencies: refund in the original charge currency, never a converted amount.
- Promising a date the bank controls; say "usually" and give the typical range.
- Pasting card or bank details into tickets; redact and reference the processor's ids instead.
- Treating every unknown charge as fraud; most are an unfamiliar statement descriptor, so show the invoice first.
