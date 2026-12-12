---
name: carrier-management
description: Selects, contracts and monitors shipping carriers with lane scorecards, rate shopping, invoice audits and service level reviews.
category: operations
triggers: [choose carrier, shipping rates, carrier scorecard, freight invoice audit, rate shopping, carrier contract, on time delivery, multi carrier]
agents: [integrations, ecommerce-master, cloud-finops-master]
---
# Carrier Management

Each lane uses the carrier that meets the service target at the best landed cost, invoices are audited, and carrier performance is reviewed against data.

## When to use
- Shipping costs rise faster than order volume.
- One carrier handles everything and there is no fallback.
- Carrier invoices are paid without checking.
- Negotiating or renewing carrier contracts.

## Steps
1. Build a shipment dataset: origin, destination zone, weight, dimensions, service, carrier, cost billed, promised and actual delivery date.
2. Compute dimensional weight per carrier rule (length x width x height divided by the carrier's divisor) and billable weight = max(actual, dimensional). Right-size packaging where dim weight dominates.
3. Scorecard per carrier and lane each month:
   - On-time delivery percent.
   - First-attempt delivery percent.
   - Damage and loss rate.
   - Cost per shipment and per kg.
   - Claim recovery rate and days to pay.
4. Rate shop at label time across contracted carriers with rules: cheapest that meets the promised date, excluding carriers below the lane's on-time threshold.
5. Keep at least two carriers for major lanes so you can shift volume during disruptions or peak capacity limits.
6. Audit invoices automatically: compare billed vs quoted rate, surcharges (fuel, residential, address correction, oversize), duplicate tracking numbers, and late deliveries eligible for refunds under the contract. Dispute within the contract deadline.
7. Negotiate with your data: volume by lane, weight band and service, plus scorecard results. Ask for surcharge caps and clear service credits, not only base discounts.
8. Hold a quarterly business review per carrier with the scorecard and agreed actions.

## Checks (done when)
- Each active lane has a primary and backup carrier.
- The monthly scorecard is produced from shipment data, not carrier self-reporting alone.
- Invoice audit flags surcharges and duplicates, and disputes are tracked to resolution.
- Rate shopping respects service thresholds.
- Contract renewal dates and dispute deadlines are on the calendar.

## Pitfalls
- Negotiating base rate discounts while accessorial surcharges eat the savings.
- Ignoring dimensional weight; light bulky boxes cost far more than expected.
- Trusting carrier-reported on-time numbers without your own delivery scans.
- Single-carrier dependence that fails at peak capacity limits.
- Missing dispute windows on invoices; automate the audit weekly.
