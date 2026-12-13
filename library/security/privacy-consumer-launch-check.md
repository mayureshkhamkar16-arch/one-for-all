---
name: privacy-consumer-launch-check
description: Pre-launch privacy, consumer-law and lawsuit-risk check for any app or site: age, consent, trackers, email, user rights, subscriptions, accessibility, licences, AI disclosure, terms. Fixes what code can, flags the rest.
category: security
triggers: [privacy check before launch, gdpr check, dpdp check, cookie consent, consent banner, can i get sued, lawsuit risk, legal launch checklist, coppa, privacy policy check, consumer law check, unsubscribe link, account deletion, data export]
agents: [legal-compliance, security-master, qa-perf-a11y-master, backend-data-master]
---
# Privacy, consumer-law and lawsuit-risk launch check

Every item gets PASS, FAIL or NOT APPLICABLE with file and line, a risk level, and a fix. Fix in code what is safe to fix and show the diff; ask before anything that changes what the product does or how people sign up; mark what code cannot fix "needs a lawyer". This lowers legal risk; no checklist can promise nobody will ever sue, so say that once, plainly.

## When to use
- Before launch, before marketing to a new country, and before adding payments, tracking, AI or user uploads.
- Together with `prelaunch-security-audit` (area 12) and the `legal-compliance` agent for jurisdiction detail (references/09, references/legal/).

## Steps
1. Read the whole codebase first (frontend, backend, config, email templates, analytics and third-party scripts). Change nothing yet.
2. Resolve every country that applies: where the business is established, where users are, where data is stored, plus sector rules (references/09 section 1). Then run the live law check for each (references/09 section 1 step 4): search the regulator, official gazette or legislature for the current law and any pending change, and record source, date checked and VERIFIED, REPORTED or UNVERIFIED. The ages, deadlines and rules named below are common examples to verify, never the final word for a country.
3. Check every item below against each country's current law; give a table: issue, country, file and line, risk (high, medium, low), source and tag, fix.
4. Fix what is safe in code; list what is not, marked "needs a lawyer", with the country.

## Items
Children and age
1. Sign-up asks for age or birth date where minors may use the app.
2. Under the local age (18 under India's DPDP Act, 13 under US COPPA, 13 to 16 under GDPR by country): blocked, or verifiable parental consent first.
3. No tracking, behavioural monitoring or targeted ads for children.

Consent, notice and policy
4. A plain-language privacy policy linked at sign-up and in the footer: what is collected, why, who receives it (including AI and analytics providers), how long it is kept, how to reach you.
5. Consent before collecting personal data, separate per purpose, never a pre-ticked box.
6. Withdrawing consent is as easy as giving it.
7. US users: an opt-out of selling or sharing data where state law applies.

Data leaving the app
8. List every third-party domain the app calls (fonts, CDNs, analytics, pixels, embeds, maps, chat widgets, AI APIs).
9. Self-host fonts; no requests to font CDNs that log visitor IPs.
10. Embeds (video, maps, social posts) load only after a click or consent.

Cookies, analytics, session replay
11. A banner that blocks every non-essential cookie, analytics script and ad pixel until accepted, with Reject as easy as Accept, and a footer link to change the choice.
12. Session replay and heatmaps off until opt-in, all inputs masked, never recording password, payment or ID fields.
13. Chat widgets and form-capture tools that send typed text to a third party are disclosed and consented.

Email and messages
14. Marketing email has a working unsubscribe and the sender's postal address; unsubscribes are honoured promptly (US: within 10 business days).
15. Marketing and transactional mail are separate; no marketing without opt-in; SMS and WhatsApp marketing only to opted-in numbers (India: registered sender and templates).

User rights and data lifecycle
16. Users can download their data and delete their account; deletion removes data from the database, file storage and connected tools, and backups age out on a schedule.
17. A retention rule deletes data no longer needed.
18. A written breach plan: who decides, how users are told, and how the regulator is told in time (GDPR: the authority within 72 hours; India's DPDP Rules: the Data Protection Board and affected users).

Payments and subscriptions
19. Price, billing period, auto-renewal and how to cancel are next to the subscribe button; cancelling online is as easy as signing up where law requires it.
20. Card data is never stored by the app; the payment provider holds it.
21. A refund policy, and tax invoices where required (for example GST in India).

Content, AI and intellectual property
22. User uploads: terms of service, a report button, and a copyright takedown process with a named contact.
23. AI: users are told when they talk to AI or see AI-generated content; personal data sent to AI APIs is in the privacy policy; provider retention settings checked.
24. Every font, image, icon, video, sound and code library has a licence for this use, recorded in a credits or notices file; no competitor's trademarks in names, logos or ads.
25. Marketing claims are true and provable (no invented user counts, reviews, awards or "100% secure").

Accessibility and terms
26. WCAG 2.2 AA on the main flows (sign-up, checkout, core feature): accessibility complaints and lawsuits are common in the US, and the European Accessibility Act applies to many consumer services in the EU.
27. Terms of service with acceptable use, a limitation of liability and warranty disclaimer as far as local law allows, governing law, and contact details; medical, financial or legal output carries a "not professional advice" notice.
28. No dark patterns: no fake urgency or scarcity, hidden costs, forced continuity, confirm-shaming or pre-ticked add-ons (India's dark-pattern guidelines, EU and US consumer law).

## Checks (done when)
- Every country that applies is listed with the date its law was checked and the source; nothing VERIFIED without an official source read today.
- Every item has a status with evidence and a risk level.
- Safe fixes are applied with a diff; product-changing fixes waited for approval.
- A "needs a lawyer" list covers policy wording, registrations and anything jurisdiction-specific.

## Pitfalls
- A banner that shows but still loads trackers before the click.
- Deleting the account row but leaving files, analytics profiles and email lists.
- Copying another company's privacy policy or terms: it describes their data, not yours.
