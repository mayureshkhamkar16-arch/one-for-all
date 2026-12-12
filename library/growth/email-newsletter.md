---
name: email-newsletter
description: Sets up and runs an email newsletter with consented signups, authentication, a repeatable format and deliverability monitoring; use for owned audience growth.
category: growth
triggers: [newsletter, email newsletter, email list, email marketing, deliverability, spf dkim dmarc, unsubscribe, open rate, subscriber growth]
agents: [growth-master, integrations, legal-compliance]
---
# Run an email newsletter

Builds an owned audience with a newsletter that reaches the inbox, respects consent, and earns opens through a consistent, useful format.

## When to use
- Starting a newsletter for a product, creator or community.
- Open rates are falling or emails land in spam.
- Signups exist but nobody is sure they gave valid consent.
- Planning a regular editorial cadence for email.

## Steps
1. Pick an email service provider that supports double opt-in, segmentation, one-click unsubscribe and data export. Keep API keys in env, for example `ESP_API_KEY="<API_KEY>"`.
2. Authenticate the sending domain, ideally a subdomain such as `news.example.com`:
   - SPF: a TXT record listing the provider's sending service.
   - DKIM: publish the provider's public key records.
   - DMARC: start with `v=DMARC1; p=none; rua=mailto:dmarc@example.com`, review reports, then move to `p=quarantine` or `p=reject`.
3. Meet bulk sender expectations of major mailbox providers: aligned authentication, one-click unsubscribe headers (`List-Unsubscribe` and `List-Unsubscribe-Post: List-Unsubscribe=One-Click`), and a spam complaint rate kept well under 0.3%.
4. Collect consent properly: clear signup form stating what and how often, double opt-in where required or wise, a record of when and where each person subscribed, and a physical or postal address in the footer where law requires it.
5. Design a repeatable format: a consistent subject pattern, one main story, 2 to 4 short items, one call to action, and a plain-text version. Keep total length scannable in under 3 minutes.
6. Write a welcome sequence of 2 to 3 emails: deliver what was promised, set expectations, ask a reply question to boost engagement.
7. Send on a fixed cadence and time. Test subject lines on a small share of the list before sending to the rest, if the provider supports it.
8. Track clicks, replies, unsubscribes, complaints and bounces. Treat open rates as rough, because privacy features inflate them.
9. Clean the list: remove hard bounces immediately, and run a re-engagement email for subscribers with no clicks for 90 to 180 days, then suppress non-responders.
10. Grow with a signup form on high-traffic pages, a lead magnet that matches the newsletter topic, and cross-promotion with similar newsletters.

## Checks (done when)
- SPF, DKIM and DMARC pass for the sending domain in a test email header.
- One-click unsubscribe works and removes the address within the provider.
- Each subscriber has a stored consent source and timestamp.
- Complaint rate stays well under 0.3% and hard bounces are suppressed.
- A welcome sequence fires for new subscribers.

## Pitfalls
- Importing purchased or scraped lists breaks consent laws and wrecks deliverability.
- Jumping straight to `p=reject` before checking DMARC reports can block legitimate mail.
- Judging success on opens alone; clicks and replies are more reliable.
- Sending to old inactive subscribers suddenly causes spam-trap hits; re-engage first.
- Image-only emails are often filtered and inaccessible; keep real text and alt text.
