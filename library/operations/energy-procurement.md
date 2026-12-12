---
name: energy-procurement
description: Plans business electricity and gas buying with load profiles, tender comparisons, fixed versus indexed pricing, hedging basics and contract risk checks.
category: operations
triggers: [energy contract, electricity tender, gas procurement, fixed vs variable tariff, energy hedging, power purchase agreement, energy costs, load profile]
agents: [research-streams, cloud-finops-master, legal-compliance]
---
# Energy Procurement

The organization buys energy with a known load profile, a written risk policy, comparable supplier offers and a contract whose terms are understood. This is guidance, not financial or legal advice.

## When to use
- An energy contract renews within 6 to 12 months.
- Energy costs are a material share of operating costs.
- Considering fixed, indexed or blended pricing, or a renewable supply deal.
- Budget volatility from energy prices worries finance.

## Steps
1. Gather 12 to 24 months of interval meter data (hourly or half-hourly where available) per site, plus invoices. Note peak demand, consumption by time band and seasonality.
2. Separate the bill into commodity, network or transmission charges, capacity charges, taxes and levies. Only some of these are negotiable with suppliers.
3. Write a risk policy: budget tolerance, who can approve contracts, allowed products (fixed, indexed, block purchases), maximum term.
4. Choose a pricing structure:
   - Fixed: budget certainty, risk of locking in at a high point.
   - Indexed or pass-through: follows the market, needs monitoring.
   - Layered or tranche buying: buy portions of volume over time to average price.
5. Tender with a standard request: sites and meter ids, volume and profile, start date, term, pricing structure, green certificate requirement, payment terms. Ask for prices valid at the same time so they are comparable.
6. Compare offers on total expected cost for your profile, not unit rate alone. Include volume tolerance bands and penalties for using more or less.
7. Review contract terms: volume tolerance, change of law clauses, credit and security requirements, termination, renewal and notice periods.
8. If buying renewable energy, check what is claimed (certificates, direct supply, long-term agreement) and how it is verified.
9. Reduce demand alongside buying: shift flexible loads off peak, fix base-load waste found in night-time data.

## Checks (done when)
- Load profiles per site are documented from meter data.
- Offers are compared on total cost against the same profile and date.
- Volume tolerance, renewal and termination terms are summarized in plain language.
- The chosen product fits the written risk policy and was approved by the named approver.
- Contract end and notice dates are on the calendar.

## Pitfalls
- Comparing unit rates only and missing standing, capacity or network charges.
- Letting contracts roll onto out-of-contract rates by missing the notice date.
- Signing tight volume bands while planning site changes.
- Speculating instead of hedging; the policy defines limits.
- Escalate to an energy consultant, broker or lawyer when: signing long-term or power purchase agreements, entering derivative or hedging products, buying for many sites or countries, or when credit security demands appear.
