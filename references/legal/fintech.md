# Legal pack: fintech and payments products (guidance, verify per market)

Format per item: Do, Avoid, Escalate when.
- Licensing perimeter. Do: map each activity (holding funds, transmitting money, lending, issuing cards or e-money, investment advice, crypto services) to the licenses or partner arrangements required in each market; use a licensed partner or provider where you lack one. Avoid: touching customer funds without clarity. Escalate before any custody or lending.
- KYC and AML. Do: identity verification, sanctions and watchlist screening, transaction monitoring, suspicious activity escalation, record retention. Avoid: skipping checks for speed. Escalate on high-risk geographies or amounts.
- Card data. Do: keep card data out of your systems with hosted fields or redirects; know your PCI DSS scope and keep evidence. Avoid: logging card numbers or CVV. Escalate when you must process card data.
- Authentication. Do: strong customer authentication where required, device binding, step-up for risky actions. Avoid: SMS-only for high-value actions where better is expected.
- Data location and sharing. Do: check payment data localization and cross-border transfer rules per market; document processors. Avoid: copying regulated data to unapproved regions.
- Consumer protection. Do: clear fees, rates, cooling-off and cancellation, complaint handling, accessible statements, fair collection practices. Avoid: dark patterns around consent, fees or renewals.
- Marketing. Do: follow financial-promotion rules, risk warnings and required disclosures. Avoid: guaranteed returns or advice without a license. Escalate on any investment content.
- Resilience and records. Do: incident reporting duties, audit trails, reconciliations, retention schedules, vendor risk reviews. Avoid: single points of failure in money movement.
- Credit and scoring. Do: document data sources, test for unfair bias, provide explanations where required. Escalate before automated credit decisions.
