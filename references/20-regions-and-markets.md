# 20: Regions and markets (global by default)

one-for-all serves any country. The core is market-neutral; regional knowledge lives in packs. Resolve the market first (request, locale, currency, company address, hosting region, or one question). Unknown means global baseline, assumption stated.

## What a market changes
| Area | Decide per market |
|---|---|
| Law | privacy regime, consumer rules, sector rules (legal-master:references/global/00-legal-compliance.md, legal packs) |
| Tax | price display tax-inclusive or tax-exclusive, VAT/GST/sales-tax registration, invoice fields |
| Payments | local rails and cards, strong customer authentication rules, wallets, cash on delivery, recurring-payment rules |
| Language and format | languages, RTL, number, date, currency, phone and address formats, name fields |
| Delivery | carriers, address quality, customs and duties for cross-border |
| Messaging | email deliverability rules, SMS and messaging-app consent rules |
| Culture | color and imagery meanings, holidays, trust signals, support hours |
| Infra | data residency, CDN regions, latency to users, uptime expectations |

## Packs
- India: `legal-master:references/india/00-guide.md`, `legal-master` (india area) and `ecommerce-master` (UPI, GST, COD), notes in `domains/ecommerce.md`.
- EU, UK, US, Gulf starting points: `legal-master:references/global/other-regions.md`.
- Everything else: global baseline in `legal-master:references/global/00-legal-compliance.md`, then a primary-source search per rule. Names to start from, all UNVERIFIED until checked (UC-03): Brazil LGPD, Canada PIPEDA, Singapore PDPA, Australia Privacy Act, Japan APPI, South Korea PIPA, China PIPL, South Africa POPIA, Switzerland nFADP, Saudi and UAE PDPL.

## Global commerce defaults (verify per market)
- Use a payment provider that supports the target market's methods; keep card data off your servers (hosted fields or redirect). Handle webhooks with signature checks, idempotency and reconciliation.
- Store money as integer minor units with an ISO 4217 currency code. Never floats.
- Show tax the way the market expects; keep tax identifiers and legal entity details in the footer and on invoices.
- Localize with ICU/Intl APIs; never build date, number or currency strings by hand. Support RTL with logical CSS properties.
- Shipping: show cost and delivery estimate before payment; for cross-border, state who pays duties.
- Time: store UTC, display local.

## Known gaps (add a pack when a real project needs it)
Regional payment and tax playbooks beyond India and the EU/US basics; sector packs for health data, financial services, education and children's apps; local SEO and marketplace rules outside India.
