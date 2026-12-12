---
name: lead-intelligence
description: Builds and scores a lead list from firmographic, intent and product signals with lawful data handling; use before outbound or sales prioritization.
category: growth
triggers: [lead scoring, lead list, prospecting, ideal customer profile, intent signals, enrichment, sales leads, account research, pql]
agents: [growth-master, legal-compliance, backend-data-master]
---
# Lead intelligence and scoring

Creates a prioritized list of accounts and contacts with a transparent score, sourced and stored in line with privacy law, so sales and outbound focus on the best fits.

## When to use
- Starting outbound and needing a target account list.
- Sales spends time on leads that rarely close.
- Product signups should be ranked for sales follow-up (product-qualified leads).
- Preparing account research before key meetings.

## Steps
1. Write the ideal customer profile from closed-won data: industry, size, region, tech stack, buying role, and trigger events (funding, hiring, new leader, expansion). List disqualifiers.
2. Choose lawful sources: your CRM, product analytics, public company websites, job posts, public filings, and licensed data providers whose terms permit your use. Record source and collection date per field.
3. Check privacy rules for each region you target (for example GDPR in the EU and UK, and local laws elsewhere) on lawful basis, notice and opt-out for business contact data. Escalate to a privacy professional when rules are unclear.
4. Define the score with three parts, each 0 to 100:
   - Fit: how closely the account matches the ICP.
   - Intent: recent signals such as pricing page visits, docs reads, event attendance, relevant hiring.
   - Engagement or product usage: signup, activation events, seats added, usage limits hit.
   Combine with weights, for example `score = 0.4*fit + 0.3*intent + 0.3*usage`, and set tiers (A at 75 and above, B 50 to 74, C below 50).
5. Calibrate on history: score last year's leads and check that tier A converted at a clearly higher rate than C. Adjust weights until it does.
6. Enrich only the fields sales uses; minimize personal data and set a retention period for unconverted leads.
7. Write a one-paragraph account brief for tier A: what they do, why now, likely pain, who to contact, suggested opener.
8. Route: tier A to account executives within 24 hours, B to nurture or sales development, C to marketing automation.
9. Review monthly: conversion by tier, false positives, and decay of old intent signals (expire intent after 30 to 90 days).

## Checks (done when)
- Every field has a source and collection date.
- The score is documented and tier conversion rates are measured on historical data.
- Opt-out and deletion requests are honored across CRM and tools.
- Tier A leads get contact within the agreed time.
- Personal data retention limits are configured.

## Pitfalls
- Scraping personal data in breach of site terms or privacy law; use lawful and licensed sources.
- Black-box scores nobody trusts; keep the formula simple and visible.
- Stale intent signals inflate scores; apply expiry.
- Buying large contact lists leads to bounces, spam complaints and domain reputation damage.
- Never revisiting the ICP as the product moves upmarket or into new regions.
