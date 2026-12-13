# 09: Legal and compliance guidance (global core)

Not a lawyer, not legal advice. This file turns legal knowledge into engineering guidance: what to build, what to avoid, what to document, and when a qualified lawyer must decide. The output is advice the owner can act on, not only warnings. Rules and dates change, so verify each cited rule from a primary source (UC-03) and say "verify" when you could not.

## 1. Jurisdiction resolution (do this first)
1. Market: take it from the request, locale, currency, hosting region, company address, or ask once. If unknown, assume global baseline and say so.
2. Applicable regimes = where the business is established + where users and customers are + where data is stored + sector rules (food, health, finance, kids, gambling, AI).
3. Load packs: `legal/other-regions.md` (EU, UK, US, Canada, LatAm, APAC, Gulf, Africa), `legal/india.md` (IN). A region without a pack gets the global baseline below plus a primary-source search; list it under "needs counsel or local research".
4. Live law check (mandatory before advice that ships, and before every launch): packs are a starting point, never the final word, because laws, rules and deadlines change. For every regime from step 2, search the regulator's site, the official gazette or the legislature for the current text and any change, pending rule or deadline since the pack was written. Record per rule: the source URL, the date checked, and a tag: VERIFIED (official source read today), REPORTED (secondary source only), UNVERIFIED (not found, or offline with `OFA_OFFLINE=1`; say so). Where sources disagree, follow the official one and note the conflict. Offer to watch those URLs for future changes with `.ofa/legal-alerts.yml` and `python3 scripts/legal_alerts.py --run` (references/53).

## 2. Advice format (every legal item)
`[Risk High|Med|Low] Topic` then four short lines:
- Why it applies: the feature and the rule family it touches.
- Do this: concrete implementation steps (pages, consent flows, fields, logs, contracts, retention).
- Avoid: the specific patterns that create exposure.
- Escalate when: the trigger that needs a lawyer or regulator contact.
Close the legal report with a priority list (fix now, before launch, after launch) and a one-line disclaimer. Give a recommended default when the law is unsettled and state the assumption.

## 3. Always-on guidance (adapt to the market)
- Privacy: data map, lawful basis or consent, notice at collection, retention schedule, deletion and export tooling, vendor agreements, breach runbook with the notification clocks of every applicable regime.
- Terms and policies: terms of service, privacy policy, cookie policy, refund and shipping policy for stores, contact details, and a named grievance or privacy contact where required.
- Commerce: price with taxes shown as the market requires, no hidden fees, honest scarcity and reviews, clear cancellation for subscriptions, invoices with the tax identifiers the market requires.
- Accessibility: build to WCAG 2.2 AA; several regions now enforce it commercially.
- Content and IP: license log for fonts, images, music, 3D, code; check trademarks and domains before naming.
- AI features: disclose AI interaction, avoid unverifiable claims, log prompts and outputs only as the privacy notice allows, check regional AI rules.
- Children: decide the age posture early; if minors may use the product, apply the strictest applicable rules.

## 4. Privacy engineering baseline (apply everywhere)
Data minimization (collect only what the purpose needs) ; purpose limitation + consent log (who, when, what version of notice) ; data map and retention schedule ; encryption in transit/at rest ; access controls + audit ; vendor list/DPAs ; deletion & export tooling ; cookie banner with real choice (reject as easy as accept), no non-essential scripts before consent ; anonymize/mask in logs and analytics (no PII in URLs, GA events, session replay) ; age gate if minors possible ; breach runbook with legal clocks (CERT-In 6h, DPDP Board, GDPR 72h).
## 5. Outreach, scraping & lead-gen tools (website-leadfinder-type projects)
- Only collect publicly available **business** contact data; personal data of individuals triggers DPDP/GDPR duties. Respect robots.txt and site ToS; rate-limit; no bypassing logins/captchas/paywalls; no credential-based access.
- Cold email: identify sender, honest subject, working unsubscribe, honor opt-outs promptly, physical/contact details; for EU/UK B2B rely on legitimate interest cautiously; SMS/WhatsApp require consent/DLT. Keep suppression lists.
- Don't impersonate other businesses, fake affiliations, or fabricate audit "findings"; make claims about a prospect's site verifiable.
## 6. Security testing legality
Test only systems you own or have written permission for; keep scope and dates in writing; no data exfiltration beyond proof; report responsibly; use staging copies for destructive tests. Unauthorized testing can violate IT Act s.43/66 and foreign laws.
## 7. Claims, reviews, content
Substantiate every claim (certifications, "100% organic", "No. 1", health benefits). Reviews: only genuine, verified purchasers; show negative reviews fairly; disclose incentives/sponsorships. Testimonials need written permission. AI-generated images/people must not mislead (label where required). User-generated content: moderation, takedown path, grievance officer.
## 8. Things Claude will not build (say so plainly, offer a safe alternative)
Phishing or lookalike pages of real organizations ; credential/payment harvesting under false pretenses ; fabricated receipts/records/reviews/testimonials/ratings ; deceptive dark patterns (fake urgency, hidden fees, forced consent) ; malware/ransomware/exploit code ; tools to target or doxx private individuals ; scrapers that defeat access controls or harvest personal data for abuse ; circumvention of payment/age/geo restrictions ; content that infringes IP at scale.
## 9. Legal gate checklist (G8): tick before launch
- [ ] Privacy policy, terms, cookie policy, refund and shipping policy (stores), contact and the required privacy or grievance contact are published and linked in the footer
- [ ] Consent banner gives a real choice; non-essential tags are blocked until consent; consent is logged with notice version
- [ ] Business identity is visible: legal name, address, registration and tax identifiers the market requires
- [ ] Prices include required taxes; all fees shown upfront; no dark patterns
- [ ] Product, label and packaging declarations present where the sector requires them
- [ ] Claims and badges are substantiated; reviews are genuine
- [ ] Licenses logged for images, fonts, music, 3D and code
- [ ] Logging, retention and an incident runbook that names each regime's notification deadline
- [ ] Children's data posture decided and implemented
- [ ] Marketing consent paths (email, SMS, messaging apps) compliant per market
- [ ] Cross-border data transfer mechanism chosen where users or vendors sit abroad
- [ ] Open items listed in the report with an owner and a counsel-needed flag
