---
name: ecommerce
description: "Industry-standard e-commerce engineering reference - payment gateway integration and PCI scope, checkout UX, inventory/stock concurrency (overselling prevention), order state machines, and cart/catalog data modeling. Use when building any storefront, checkout flow, payment integration, or inventory-affecting feature - directly relevant to the example store and similar storefront work."
---

E-Commerce Master Reference

Builds directly on `backend-architecture.md` (API/service patterns),
`database.md` (schema/indexing/transactions), and `security.md` (input
validation, injection prevention - every payment/checkout endpoint
described here must also satisfy that file in full). This file covers the
patterns specific to selling things online: payments, checkout, inventory
correctness, and order lifecycle.

---

## PART 1: PAYMENT GATEWAY INTEGRATION & PCI SCOPE

### 1.1: The single most important decision: how much PCI DSS scope to take on

PCI DSS (Payment Card Industry Data Security Standard) compliance burden is
directly proportional to how much raw card data ever touches your own
servers. Three integration models, in order of increasing control AND
increasing compliance burden:

| Model | How it works | PCI scope | UX tradeoff |
|---|---|---|---|
| **Hosted payment page** (redirect) | Customer leaves your site, pays on the gateway's own page, returns | Lowest - you never see card data at all | Redirect introduces a drop-off point; lengthy/complex checkout flows are cited as a factor in ~18% of cart abandonment |
| **Embedded/hosted fields** (iframe) | Payment fields visually appear on YOUR checkout page, but are rendered inside an iframe served directly by the gateway (Stripe Elements, Square, etc.) | Contained - your servers still never directly handle raw card data, even though the customer never leaves your site | **Best balance for most projects** - full on-site checkout UX with materially reduced compliance burden |
| **Native/direct API** | Card data submitted directly to the gateway via API, full custom UI control | Highest - card data passes through your environment even briefly, full relevant PCI DSS requirements for that scope apply to you | Only justified by a specific need for complete UI/flow control that hosted fields can't provide |

**For a project this size (small storefront), the embedded/
hosted-fields model is almost always the right default** - it gets the
full on-site checkout experience (no redirect drop-off) while keeping raw
card data out of your own servers entirely, which dramatically reduces both
PCI compliance burden and the consequences of any breach on your own
infrastructure (there's no card data on your servers to steal in the first
place).

### 1.2: Non-negotiables regardless of integration model

- **Only use a PCI-DSS-compliant gateway** - verify current Attestation of
  Compliance, don't just take a vendor's word for it
- **Tokenization** - the gateway returns a token representing the payment
  method; your systems store and reuse the token, never the raw card
  number (PAN). Network tokenization specifically has been shown to both
  reduce fraud and improve authorization rates (Visa reports a 28% fraud
  reduction and 3% authorization-rate improvement where tokenization is
  used) - this isn't just a compliance checkbox, it has real conversion
  upside too.
- **The merchant remains responsible for their own environment's PCI
  compliance even when using a compliant gateway** - choosing a compliant
  provider is necessary but not sufficient; your own handling of tokens,
  webhooks, and any adjacent customer data still needs to follow
  `security.md` in full
- **3D Secure / Strong Customer Authentication** - required or
  strongly recommended in many jurisdictions (PSD2/SCA in the EU
  specifically); adds a step-up authentication challenge for
  higher-risk transactions, reducing fraud and chargeback liability
- **Never log raw card numbers, CVV, or full token values in application
  logs** - this is a direct extension of `security.md`'s "never log
  sensitive data" principle; log the transaction ID and outcome, not the
  payment details themselves

### 1.3: Payment failure UX (a real conversion factor, not just an edge case)

When a payment fails, show a specific, actionable reason - "Your bank
declined this card" or "Insufficient funds," not a generic technical error.
Give a clear next step (try another payment method, verify card details,
contact your bank) and **return the user to their cart with items still
intact** so they don't have to rebuild their order to retry. Roughly 17% of
shoppers have been found to abandon a cart specifically due to payment
security concerns or technical friction during checkout - failure-state UX
quality is a genuine revenue factor, not a nice-to-have.

---

## PART 2: CHECKOUT UX (the highest-value-per-pixel part of the entire site)

Checkout abandonment is consistently measured around **70%** across the
industry (Baymard Institute's ongoing benchmark) - treat checkout as a
high-friction, high-value workflow deserving deliberate design attention,
not a generic form.

### 2.1: Reduce friction, specifically

- **Minimize required form fields** - every additional field increases
  abandonment risk; only ask for what's genuinely required to complete the
  order
- **Guest checkout must be available** - forcing account creation before
  purchase is one of the most well-documented, avoidable causes of
  abandonment; offer account creation as an *optional* post-purchase step
  instead
- **Address autocomplete** - speeds data entry and reduces address-entry
  errors that cause delivery failures
- **Multiple payment methods** - cards plus at least one
  wallet/alternative method (relevant for Gulf/Asian export buyers
  specifically - verify which payment methods are actually standard/
  trusted in each target market rather than assuming card-only is
  sufficient)
- **Clear, real-time validation feedback** - show field-level errors as
  the user types/tabs away, not only after a failed submit attempt; explain
  *why* a field is invalid, not just that it is
- **Trust signals near the payment form** - gateway/SSL certificate/
  security badges genuinely measurably reduce hesitation at the exact
  moment a customer is entering sensitive information

### 2.2: Single-page vs. multi-step checkout

Both patterns are legitimate - the right choice depends on the actual
order complexity (shipping options, multiple addresses, gift options) more
than a universal "single-page always wins" rule. If using multi-step,
always show clear progress (step X of Y) so the customer knows how much is
left - an unclear "how much further" feeling reads as friction even when
the actual field count is low.

---

## PART 3: INVENTORY & CONCURRENCY (preventing overselling)

### 3.1: The core problem, precisely

```
Stock = 1
Request A → reads stock = 1
Request B → reads stock = 1     (both read before either writes)
Request A → proceeds, decrements to 0
Request B → proceeds, decrements to -1   ← OVERSOLD
```
This happens because "read stock, check availability, decrement" is not
atomic by default - two concurrent requests can both read the same
starting value before either commits its write. This is the single most
common, most damaging inventory bug in e-commerce systems, and it is
**purely a concurrency-handling problem, not a missing-feature problem** - 
the fix is architectural, not "add more stock checks."

### 3.2: The fix: explicit reservation, not read-then-write

Separate **available** quantity from **reserved** quantity in the schema:

```sql
inventory (
  product_id, warehouse_id,
  available_quantity  INT NOT NULL,
  reserved_quantity   INT NOT NULL DEFAULT 0,
  -- available_quantity does NOT include reserved_quantity
)
```

- **Reserve stock the moment purchase intent becomes real** - at
  add-to-cart or at checkout-initiation (pick one consistently for the
  product type), not only after payment fully completes. Decrement
  `available_quantity` and increment `reserved_quantity` together, in a
  single atomic database transaction.
- **Reservations must be time-bounded** - a cart reservation that never
  expires permanently locks stock away from other customers even if that
  customer abandons the cart. Release the reservation (return quantity to
  `available_quantity`) automatically after a defined window (commonly
  15-30 minutes) if checkout/payment doesn't complete.
- **Use the database's own atomicity, not application-level locking** - a
  single `UPDATE ... WHERE available_quantity >= :requested_qty` combined
  with checking the affected-row-count (rather than a separate `SELECT`
  followed by an `UPDATE`) closes the read-then-write race window
  structurally, using the database transaction itself as the concurrency
  guard, rather than trying to coordinate it in application code.
- **A small safety buffer per SKU** helps absorb any remaining sync lag
  (e.g. across multiple sales channels) - hold back a small quantity so
  near-simultaneous checkouts or cross-channel sync delay don't push actual
  fulfillable stock negative.
- **Explicit backorder policy per product** - decide deliberately, per
  product, whether out-of-stock means "hide the listing," "show as
  unavailable but visible," or "allow backorder with an estimated
  availability date" - don't let this be an accidental default.

### 3.3: SKU discipline

- A SKU should be **short, unique, stable, and human-readable** - a
  pattern like `CAT-STYLE-COLOR-SIZE` lets a warehouse/fulfillment person
  read meaning at a glance without a lookup
- **Never encode anything that changes (price, current supplier) into the
  SKU itself** - a SKU is an identifier, not a data field; if the thing it
  encodes changes, the SKU either becomes wrong or has to change, and
  changing a SKU on a live product silently corrupts historical order/
  analytics data tied to the old value
- **Never reuse a retired SKU for a different item** - same reasoning;
  historical order records reference the SKU, and reuse makes old orders
  look like they were for the new product
- Keep **product** (marketing-facing concept), **variant** (a specific
  purchasable combination - size/color), and **SKU** (the actual
  inventory-tracked unit) as distinct concepts in the schema - conflating
  them is a common root cause of overselling, mispricing, or duplicated
  listings down the line

---

## PART 4: ORDER LIFECYCLE / STATE MACHINE

### 4.1: Model order status as an explicit, constrained state machine

```
pending → payment_processing → paid → fulfilling → shipped → delivered
                              ↘ payment_failed
              ↘ cancelled (allowed from pending/payment_processing only)
paid → refund_requested → refunded
```
- Define **which transitions are actually valid** and reject/ignore any
  attempted transition outside that set - this prevents, for example, a
  webhook race condition from moving a `refunded` order back to `paid`, or
  a `cancelled` order from later being marked `shipped`
- Every state transition should be **logged with a timestamp and the
  triggering event** (this event log is what customer support and
  reconciliation work actually depend on when something goes wrong)

### 4.2: Payment webhook handling (a common, serious source of bugs)

- **Webhooks can be delivered more than once** - the same "payment
  succeeded" event can arrive twice due to network retries on the gateway's
  side. Webhook handlers must be **idempotent**: processing the same
  webhook event twice must not double-fulfill the order, double-charge
  anything, or double-send confirmation emails. Use the gateway's own event
  ID to detect and skip already-processed events.
- **Verify webhook signatures** - every major payment gateway signs its
  webhook payloads; verify the signature before trusting the payload
  content, or an attacker who discovers the webhook URL could forge a fake
  "payment succeeded" event
- **Webhooks are the source of truth for payment status, not the
  client-side redirect after checkout** - a customer's browser closing,
  losing connection, or a client-side redirect failing after payment
  should never be the only mechanism marking an order as paid; the
  server-side webhook confirms it independent of what happens in the
  customer's browser afterward

---

## PART 5: CART & CATALOG DATA MODEL

### 5.1: Core entities (typical relational shape)

```
products - the marketing-facing concept (name, description, category)
product_variants - specific purchasable combinations (size, color) → maps to a SKU
inventory - available/reserved quantity per variant per warehouse (Part 3.2)
carts - one active cart per session/user, with an expiry
cart_items - line items referencing product_variants + quantity
orders - created at checkout, immutable once paid (see below)
order_items - snapshot of what was purchased, NOT a live reference
```

### 5.2: Order line items must be a snapshot, not a live reference

`order_items` should copy the product name, price, and relevant details **at
the time of purchase**, not just store a foreign key to the live
`product_variants` row. If the product's price or name changes after an
order is placed, the historical order record must still show what the
customer actually paid and ordered - a live reference would silently
rewrite historical orders every time the current product data changes.
This connects directly to `database.md` Part 3.3 (money as `DECIMAL`, never
`FLOAT`) - the snapshotted price field is exactly where that discipline
matters most.

### 5.3: Cart expiry

Carts (and their associated stock reservations, Part 3.2) should expire
after a defined period of inactivity - this both frees reserved stock back
to available inventory and keeps the cart table from accumulating
indefinite abandoned-cart rows.

---

## PART 6: CONNECTION TO THE OTHER SKILL FILES

- Every checkout/payment/cart endpoint follows `security.md` in full - 
  input validation, rate limiting on checkout attempts, no sensitive data
  in logs, CSRF protection on state-changing cart/order actions
- The underlying schema/indexing/transaction discipline follows
  `database.md` - the inventory reservation pattern in Part 3.2 specifically
  depends on `database.md`'s indexing (fast lookups on `product_id`) and
  transaction-atomicity guidance
- The API endpoints for cart/checkout/order operations follow the REST
  design and error-handling conventions in `backend-architecture.md`
- Checkout page performance (Core Web Vitals, especially on mobile,
  where a meaningful share of e-commerce traffic happens) connects to
  `seo-master.md` Part 1.3 and `design-master.md`'s performance discipline
 - a slow checkout page compounds the abandonment problem covered in
  Part 2 here

---

## Verification discipline

Cart-abandonment and conversion-rate figures cited here (roughly 70%
overall abandonment, 17-18% specifically attributed to payment
friction/security concern) come from industry benchmark research (Baymard
Institute and similar) that updates its own numbers periodically - treat
them as directional evidence for why checkout UX deserves attention, not
precise figures to design a specific target around. Payment regulation
specifics (PCI DSS version requirements, PSD2/SCA applicability) are
genuinely jurisdiction- and time-dependent - verify current requirements
against the payment gateway's own compliance documentation and, for
anything cross-border (relevant to Gulf and Asian export
buyers), the specific target market's current payment-regulation landscape
before finalizing a payment integration.