---
name: returns-reverse-logistics
description: Runs returns from request to refund: eligibility rules, labels, receiving inspection, grading, restock or disposal, and refund timing that limits fraud.
category: operations
triggers: [return request, returns policy, rma, refund after return, restock returns, return label, reverse logistics, return fraud]
agents: [ecommerce-master, integrations, legal-compliance]
---
# Returns and Reverse Logistics

Returns follow one flow with clear eligibility, every returned unit is inspected and graded, and refunds are issued at a defined trigger with a full audit trail.

## When to use
- Designing or rewriting a returns policy and portal.
- Returns pile up in the warehouse without processing.
- Refund disputes or return fraud are rising.
- Recovery value from returned goods is low.

## Steps
1. Write the policy: return window in days from delivery, condition required, non-returnable categories (hygiene, custom, perishables), who pays return shipping, refund method. Check local consumer law, which may set minimum withdrawal periods and refund deadlines.
2. Return request portal: customer selects order and items, reason code from a fixed list, condition, optional photos. Generate an RMA id.
3. Eligibility check automatically: within window, item returnable, not already returned, order not flagged.
4. Issue a return label or drop-off code linked to the RMA; record tracking.
5. Choose refund trigger by risk:
   - Low risk or high-value customer: refund on carrier scan.
   - Default: refund after receiving inspection.
6. Receiving: scan RMA, match items, inspect, grade (`A` resell as new, `B` open box, `C` refurbish or parts, `D` dispose or recycle), photograph if grade differs from claim.
7. Disposition per grade: restock to sellable inventory, move to outlet, return to vendor, liquidate or recycle. Update inventory in the same transaction as the grade.
8. Refund to the original payment method; partial refund only per written policy (for example missing parts) with photos.
9. Report monthly: return rate by SKU and reason, time from receipt to refund, recovery value, fraud cases.

## Checks (done when)
- Policy text, portal rules and refund logic match.
- Each return has an RMA, tracking, grade, disposition and refund record.
- Inventory reflects regraded units on the day of inspection.
- Refunds go to the original method within the stated time.
- Top 10 SKUs by return reason are reviewed with product or listing fixes.

## Pitfalls
- Refunding before inspection for every return, inviting empty-box fraud.
- Free-text reasons that cannot be analyzed; use fixed codes plus a comment.
- Restocking damaged goods as new, causing repeat returns.
- Holding returns unprocessed for weeks, missing resale windows for seasonal items.
- Escalate to legal counsel when setting return windows, restocking fees or refund deadlines in a new country, since consumer rules differ widely.
