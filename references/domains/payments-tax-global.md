# Payments and tax playbook: global (beyond India, EU and US basics)

Use with `domains/ecommerce.md`. Everything below is a starting point tagged REPORTED; verify each rail, rate, threshold and mandate from a primary source before building (UC-03). Provider names are examples, not endorsements.

## 1. Method
1. Resolve markets (references/20). For each: customer payment preferences, tax regime, invoicing rules, refund and chargeback norms, currency.
2. Choose rails per market, not one global default. Cards alone lose sales where wallets, bank transfers or cash vouchers dominate.
3. Decide who carries tax and compliance: you register and remit, or a merchant-of-record service does (it sells on your behalf and handles tax; check fees, supported countries and payout terms).
4. Build the money core once (integer minor units, idempotency, webhooks, reconciliation), then add rails as adapters.

## 2. Rails by region (examples to verify)
| Region | Common rails | Notes |
|---|---|---|
| EU and UK | cards with strong customer authentication (3-D Secure 2), SEPA debit and credit transfer, iDEAL (NL), Bancontact (BE), PayPal, Klarna | consumer prices shown tax-inclusive; SCA exemptions exist, do not assume |
| US | cards, ACH, Apple Pay, Google Pay, PayPal, buy-now-pay-later | prices shown tax-exclusive; sales tax is state and locality based |
| Canada | cards, Interac e-Transfer | GST, HST, PST or QST depending on province |
| Brazil | Pix, boleto, cards with installments | tax IDs (CPF, CNPJ) on invoices; electronic invoice (NF-e) rules |
| Mexico | cards, OXXO cash vouchers, SPEI | electronic invoice (CFDI) expectations |
| Southeast Asia | QRIS (ID), PromptPay (TH), PayNow (SG), GCash (PH), e-wallets, cards | wallet share varies by country |
| East Asia | Alipay and WeChat Pay (CN), konbini and PayPay (JP), KakaoPay and Naver Pay (KR) | China usually needs a local entity and licensing |
| Gulf | mada (SA), KNET (KW), cards, cash on delivery | VAT and e-invoicing rules differ per country (for example Saudi e-invoicing) |
| Africa | M-Pesa and other mobile money, cards, bank transfer | provider coverage is patchy; confirm per country |
| Australia and NZ | cards, bank pay-by-ID, BNPL | GST applies; confirm thresholds |

## 3. Tax engineering rules
- Keep tax logic out of UI code: a tax service takes (seller, buyer, ship-to, product tax class, date) and returns lines, rates, jurisdictions, and reasons. Store the result on the order; never recompute history.
- Validate buyer tax IDs where B2B treatment depends on them (for example EU VAT ID check); keep proof of validation.
- Rounding: follow the regime (per line or per invoice) and store both; test with 0-decimal (JPY) and 3-decimal (KWD) currencies using ISO 4217 exponents.
- Invoice numbering is usually legally sequential and gap-controlled; credit notes reference the original invoice.
- E-invoicing mandates exist in many countries (for example India, Italy, Mexico, Brazil, Saudi Arabia, Poland); check the target market before launch and plan for clearance APIs and archive duties.
- Cross-border B2C in the EU can fall under a one-stop-shop scheme; US sellers track economic nexus per state. Use a tax engine and review thresholds regularly.
- Duties and customs: decide DDP (you pay duties) or DAP (buyer pays); show it before payment. B2B export uses Incoterms and HS codes.

## 4. Operational rules
- Show price, tax, shipping and total in the buyer's currency before payment; state the settlement currency if different. FX markup must be disclosed.
- Subscriptions: explicit consent, trial end date and price shown, easy cancel, renewal reminders where regulations require; recurring-payment rules differ by country and network.
- Refunds go back to the original method by default; partial refunds and tax adjustments must produce credit notes.
- Chargebacks: keep evidence (order, delivery proof, IP, logs), respond inside the network window, track rate per provider.
- Payouts and reconciliation: daily match of provider reports to orders; unmatched items alert finance.
- Fraud: velocity limits, address and device signals, 3-D Secure where it helps, manual review queue, block lists with appeal path.

## 5. Gate (G7 addition)
For each market: rails tested end to end in sandbox, tax lines verified on three sample baskets, invoice and credit-note samples reviewed, webhook replay safe, refund and chargeback paths exercised.
