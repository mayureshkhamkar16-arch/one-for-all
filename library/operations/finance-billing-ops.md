---
name: finance-billing-ops
description: Runs the finance side of billing: revenue reconciliation, payout matching, deferred revenue and month-end close checks for a subscription business.
category: operations
triggers: [month end close, reconcile payouts, revenue reconciliation, deferred revenue, billing ledger, payout mismatch, finance ops, accounts receivable]
agents: [backend-data-master, cloud-finops-master, runbook-generator]
---
# Finance Billing Operations

Billing data, processor payouts and the accounting ledger agree to the cent each month, with every difference explained. This is operational guidance, not accounting advice.

## When to use
- Closing a month and the processor balance does not match the ledger.
- Setting up a repeatable reconciliation between a billing provider and accounting.
- Revenue for annual plans must be recognized over time rather than on payment.
- Auditors or investors ask for a revenue roll-forward.

## Steps
1. Define three sources and freeze them for the period: billing system (invoices, credits, refunds), processor (charges, fees, payouts, disputes), ledger (journal entries).
2. Export each for the period in UTC with stable ids. Store raw exports read-only so the close can be re-run.
3. Reconcile in this order, as each layer depends on the last:
   - Invoices paid vs processor charges (match on charge or invoice id, not amount).
   - Processor charges minus fees, refunds and disputes vs payouts landing in the bank.
   - Payouts vs bank statement lines (amount and date within a few business days).
4. Keep money in integer minor units (cents) per currency. Never sum different currencies; convert only at a documented rate and date.
5. Build an exceptions list with a reason for each line: timing (paid on the 31st, payout on the 2nd), FX, fee, dispute, manual entry, unknown.
6. Recognize subscription revenue over the service period. An annual plan of 1200 paid on day 1 is 100 per month, with the rest held as deferred revenue.

```sql
-- monthly recognized revenue from service periods (illustrative)
SELECT date_trunc('month', d) AS month, SUM(amount_minor / months) AS recognized
FROM invoice_lines, generate_series(period_start, period_end - interval '1 day', interval '1 month') d
GROUP BY 1;
```

7. Post adjusting entries for each explained difference; anything unknown above a set threshold blocks the close.
8. Produce a one-page close pack: totals per source, exceptions, deferred revenue roll-forward (opening + billed - recognized = closing), sign-off.

## Checks (done when)
- Paid invoices, charges, payouts and bank lines tie with all differences listed and explained.
- No unexplained difference exceeds the agreed threshold.
- Deferred revenue roll-forward balances.
- Raw exports and the close pack are stored and dated.
- A second person reviewed and signed off.

## Pitfalls
- Matching on amount alone; two 49.00 charges will mis-pair. Match on ids.
- Using local time boundaries in one system and UTC in another, which shifts end-of-month transactions.
- Treating processor fees as negative revenue in one month and expenses in another; pick one treatment and keep it.
- Floating point money; use integers or decimal types.
- Escalate to a qualified accountant when revenue recognition involves bundles, usage pricing, multi-entity or audit, and before changing any policy that affects reported revenue.
