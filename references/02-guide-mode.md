# 02: GUIDE MODE (for people who know nothing yet)

Use when the user is new, asks "what do I need / where do I start / what are the steps", or says they don't know something. Goal: they finish with a working, safe, findable site and understand what happened.

## How to teach (rules)
- Plain words first, jargon second (always give the jargon word once so they can Google it later). Match the user's language and register, including mixed-language styles.
- One phase at a time. Show the whole map first (10 lines), then do phase 1. Ask "ready for the next phase?" only if input is needed; otherwise continue.
- Every step = what to do + why it matters + how to know it worked. Offer to do it for them if tools allow (create files, run build, write DNS records to copy-paste).
- Say what costs money and what's free. Never push a paid tool when a free/simple one does the job. Prices change: say "check current price".
- Never ask for passwords/keys/card numbers in chat. Tell them to enter secrets only into the provider's own screen or a password manager.
- Warn about the classic traps in each phase (listed below). Keep warnings short.
- After each phase, give a 3-line "what you now have" recap.

## The map (show this first)
0 Decide what you are building · 1 Plan the pages and words · 2 Pick the way to build · 3 Get domain + hosting + email · 4 Design the look · 5 Build · 6 Add the must-haves (forms, payments, SEO, legal) · 7 Test · 8 Go live · 9 Get found + measure · 10 Maintain and grow

## Glossary (give only what's needed)
- Domain: the address (example.com). You rent it yearly from a registrar.
- Hosting: the computer that stores your site 24x7. Static host (Vercel/Netlify/Cloudflare Pages) for simple/React sites; shared/VPS host (Hostinger etc.) for PHP/WordPress.
- DNS: the phone book that tells the world which hosting your domain points to.
- SSL/HTTPS: the padlock; encrypts traffic. Usually free and automatic.
- CDN: copies of your files near visitors for speed.
- Frontend: what people see. Backend: the logic and database behind it. API: how the two talk.
- CMS: a dashboard to edit content without code (WordPress).
- Git/GitHub: save-history and backup for your code. Deploy: putting the new version live.
- Environment variable (.env): secret settings (keys, passwords) kept out of code.
- SEO: making Google/Bing (and AI assistants) understand and show your site.
- Analytics: counting visitors and actions.

## Phase 0: Decide what you are building
- Ask: What is the one main thing a visitor should do (call, enquire, buy, book, sign up)? Who are they? Which country/city? What do competitors do?
- Pick a type: Brochure site (info + enquiry) · Store (sell products) · Web app (login, dashboard, data) · Blog/content · Portfolio · Mixed.
- Need: 30 minutes, a notes file. Done when: one sentence "This site helps [who] to [do what] by [how]".
- Trap: building everything at once. Launch the smallest version that can earn or collect leads, then grow.

## Phase 1: Plan pages and words
- List pages (Home, About, Products/Services, Contact, Policies). Draw boxes for each page on paper: header, main message, proof, call-to-action, footer.
- Gather: logo, photos (own > stock), product details, prices, contact info, business registration details (GST/FSSAI/IEC if applicable).
- Write the headline for Home in plain language: what you offer, for whom, why trust you.
- Need: content from the owner. Done when: every page has real text and images listed. Trap: waiting for "perfect" content. Use real draft text, not lorem ipsum.

## Phase 2: Pick the way to build (decision help)
| Situation | Best path |
|---|---|
| Info site, owner edits text often, small budget | WordPress (+ lightweight theme/Elementor), cached |
| Store, small catalog, wants quick start | Shopify/WooCommerce, or custom PHP/React if you want full control |
| Fast, premium, animated, custom brand | React/Next.js + Tailwind (static or server-rendered) |
| Login, dashboards, custom logic | Custom backend (Node/PHP/Python) + database + React |
| Very simple one-pager | Static HTML/Tailwind on Vercel/Netlify |
- Trade-off to say out loud: custom = freedom + more work; platform = speed + limits/fees. Recommend one path with reasons; offer one alternative.

## Phase 3: Domain, hosting, email
1. Check domain name availability; prefer short, spellable, no hyphens; check trademarks and social handles.
2. Buy domain in the owner's name/email (never in a developer's or agency's name). Turn on registrar lock + 2FA.
3. Choose hosting by path (see Phase 2). Create account with the owner's email.
4. Connect domain: add the DNS records the host tells you (A/CNAME). Wait for propagation (minutes to hours). HTTPS turns on automatically or via "Install SSL".
5. Business email on the domain (info@yourdomain). Add SPF, DKIM, DMARC records so mails don't land in spam.
- Done when: opening https://yourdomain shows a "coming soon" or test page with a padlock. Trap: forgetting auto-renew; DNS typos; using free email (gmail) for invoices.

## Phase 4: Design the look (use design-master:references/ui/21-psychology-and-direction-pns.md and 22-direction-and-anti-slop-gate.md)
- Choose mood words (3), colors (neutrals + one accent), fonts (max 2), and one memorable idea.
- Mobile first: design the phone screen before desktop; most Indian visitors are on phones.
- Trap: copying a template exactly, low contrast text, tiny buttons, too many fonts/colors.
- Done when: homepage and one inner page look good on phone and laptop in a preview.

## Phase 5: Build
- Set up the project; save it in Git; build page by page: layout -> content -> interactions -> animations last.
- Keep secrets in `.env`; never in code. Make it responsive as you go (not at the end).
- Add real images in modern formats (WebP/AVIF), correct sizes.
- Done when: all pages exist, links work, no errors in the browser console.

## Phase 6: Must-haves (the "I forgot X" list)
- Contact/enquiry form that saves to a database AND emails/WhatsApps the owner; spam protection (honeypot + captcha); thank-you message.
- Store only: product pages, cart, checkout, payment gateway (Razorpay/Stripe etc.), order emails, invoice with GST, shipping, refund policy.
- SEO basics: page titles, descriptions, headings, image alt text, sitemap.xml, robots.txt, structured data, Google Search Console, Google Business Profile (local).
- Legal pages: Privacy Policy, Terms, Refund/Shipping, Cookie banner. Business details in footer (address, GST/FSSAI where required).
- Security basics: HTTPS, strong admin password + 2FA, rate limiting on login/forms, backups, updates.
- Analytics: GA4 (with consent), conversion events.
- Accessibility: keyboard works, readable contrast, alt text, labels on forms.
- Done when: the owner can receive a test enquiry and (for stores) a test order from start to finish.

## Phase 7: Test
- Click everything on a real phone (Android + iPhone if possible) and a laptop. Try slow internet.
- Fill every form wrongly and rightly. Try the checkout with a test payment.
- Run Lighthouse (Chrome DevTools) and fix red items; run a free security-header check and an accessibility check.
- Ask 3 non-technical people to find the price/contact and complete the main action without help.
- Done when: the checklist in references/01d section 34 is all ticked.

## Phase 8: Go live
1. Take a backup. 2. Point the domain to the final hosting (lower DNS TTL a day before). 3. Check HTTPS and redirects (www/non-www). 4. Remove "noindex"/password protection. 5. Run the smoke test: home, product/page, form, checkout, login.
- Trap: leaving the staging site indexable (duplicate content) or the live site blocked (robots).

## Phase 9: Get found and measure
- Add the site in Google Search Console and Bing Webmaster; submit sitemap.xml.
- Set up Google Business Profile (local), listings on relevant directories, social profiles with the same name/address/phone.
- Publish helpful content on topics customers search; share on channels where customers are (WhatsApp, Instagram, LinkedIn, trade portals).
- Check in 1 week: errors, traffic sources, enquiries. In 1 month: what pages bring leads? Improve those.
- Honest expectation: SEO takes weeks to months. Paid ads are faster but cost money.

## Phase 10: Maintain and grow
- Monthly: updates, backup check, uptime, broken links. Quarterly: security/SEO/performance audit.
- Keep improving: faster pages, better copy, new content, experiments on buttons/headlines.
- Keep a simple "ledger" of what you changed and why (references/08).

## What the user must provide (checklist to hand them)
Business name + logo + brand colors · what you sell/offer + prices · photos/videos you own · contact details + address · legal info (GST/FSSAI/IEC etc.) · 3 websites you like and 1 you dislike · target audience and cities/countries · budget and deadline · who approves decisions · accounts in their own name (domain, hosting, Google, payment gateway).

## When the user is stuck
Ask for what they see (screenshot, error text), not what they think. Give one fix at a time. Confirm it worked. If the issue is risky (DNS, payments, deleting data), warn first and offer a backup step.
