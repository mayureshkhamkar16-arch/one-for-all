---
description: Build or audit an online store: catalogue and SKUs, tax-correct pricing in integer minor units, cart and checkout, oversell-proof inventory, shipping, returns and compliance.
---

Run the `ecommerce-master` agent on `$ARGUMENTS` (a store to build, a checkout to fix, or a market to launch in).

1. Market first: currency, tax rules, payment methods, consumer-protection rules for each target country.
2. Money in integer minor units only (cents, paise); tax computed server-side.
3. Checkout: server-side amounts, verified payment webhooks, idempotent order creation, stock reserved at checkout.
4. Shipping, returns, refunds and order emails; abandoned-cart flow only with consent.
5. Report the order path tested end to end with test-mode payments.
