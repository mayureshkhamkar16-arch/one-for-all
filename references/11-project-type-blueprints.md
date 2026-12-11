# 11: Project-Type Blueprints (what each kind of build must contain)

Use after intake to pre-fill the plan. Each blueprint = stack options · core pages/modules · must-have features · type-specific risks · motion level (06) · perf/SEO notes. Always combine with the checklists (01a-d) and gates G1-G12.

## 1. Brochure / local business site
Stack: static HTML+Tailwind or React/Next SSG on Vercel/Netlify; or WordPress+Elementor/light theme on LiteSpeed host if owner edits often.
Pages: Home, About (people + story), Services (one page each), Gallery/Work, Testimonials (real), Blog (optional), Contact (form + map + WhatsApp), Legal.
Must: lead form -> DB + email + WhatsApp alert, click-to-call, GBP + LocalBusiness schema, NAP consistency, fast mobile, trust proof, FAQ, sitemap/robots, GA4+GSC, cookie banner.
Risks: stock-photo sameness, slow sliders, form email going to spam, no local SEO. Motion: level 1 (2 for creative businesses). Perf: LCP < 2s on 4G.

## 2. E-commerce store (D2C)
Stack: custom PHP/MySQL or Next + headless commerce; or WooCommerce/Shopify when speed-to-market wins. Payment: Stripe, Adyen or PayPal, or the market's local gateway (for example Razorpay or Cashfree in India, Mercado Pago in Latin America), via hosted fields/checkout.
Modules: catalog (variants by weight/pack, SKU, price per unit), search/filter, product page (origin/batch/lab reports/food-safety license where required), cart, guest checkout, postal-code serviceability + delivery date, payments (cards, wallets, local methods, COD with OTP where common), order state machine, admin (orders, inventory, coupons, invoices), customer account (orders, addresses, reorder), emails/WhatsApp, tax invoice PDF (VAT, GST or sales tax), shipping integration + tracking, reviews, wishlist, policies, blog/recipes for SEO.
Must: server-side totals, webhook-confirmed payments, stock reservation + overselling protection, idempotency, rate limits (OTP, coupon, login), fraud checks (COD), abandoned cart (consent), Product/Offer/Breadcrumb schema, Merchant Center feed, analytics purchase events, dark-pattern audit, packaging and food labelling display rules of each market sold to.
Risks: payment/inventory race conditions, fake urgency temptations, slow image-heavy PLP, tax invoice errors, COD returns. Motion: level 1-2 on home/story, level 0-1 on cart/checkout. Perf: PLP LCP < 2.5s with lazy images; INP < 200ms on filters.

## 3. B2B export / catalogue + RFQ (B2B)
Stack: WordPress or Next SSG with CMS; PHP form backend. Multi-language (EN/AR; RTL ready).
Pages: Home (credibility), Products (spec sheets: variety, grade, moisture, broken %, packing, MOQ, incoterms, ports), Quality & Certifications, Infrastructure/Sourcing (farm-to-port story), Markets served, Gallery (real packing/loading), Downloads (catalogue PDF, certificates), RFQ/Inquiry (multi-step with product/qty/destination), Blog/Market insights, Contact (WhatsApp, email, address).
Must: RFQ saved to DB + CRM/email + WhatsApp, document download with optional lead gate (minimal friction), country/product SEO landing pages with unique content, Organization + Product (without price) schema, hreflang, trust signals (IEC, APEDA/RCMC, FSSAI, lab reports), fast global CDN, formal tone, contact within 1 click.
Risks: thin duplicate country pages, unverifiable badges, slow loads in Gulf, spam RFQs. Motion: level 1-2 (map/route storytelling). Perf: static + CDN; images in AVIF/WebP.

## 4. Agency / portfolio showpiece (agency brands)
Stack: Next/React + Tailwind + GSAP/Lenis (+ R3F where justified). Pages: Home (signature moment), Work (case studies), Services/Packages, Process, About/Team, Blog, Contact/Brief form, Pricing guide (optional).
Must: proof (metrics, before/after, testimonials with permission), clear packages, brief-intake form with budget/timeline, fast despite effects, accessible alt paths, SEO for service+city queries, security hygiene (it's your shop window), case-study template.
Risks: effects over substance, poor mobile perf, accessibility failures that signal sloppiness. Motion: level 3-4 on showpiece sections with fallbacks. Perf budget enforced; 3D lazy-loaded after LCP.

## 5. SaaS / web app / dashboard
Stack: React/Next + API (Node/PHP/Python) + Postgres/MySQL + Redis; auth (sessions or OIDC), billing (Stripe Billing, Paddle or a regional provider), email, jobs/queues.
Modules: marketing site, signup/onboarding, auth + MFA, dashboard, CRUD, roles/permissions, billing/plans/invoices, notifications, settings, audit log, admin console, API keys/webhooks (if platform), docs/help center, status page.
Must: multi-tenant isolation tests, RBAC matrix, rate limits per user/plan, idempotent billing webhooks, data export/delete, observability + SLOs, backups/restore drills, onboarding empty states, accessibility of complex widgets, security headers/CSP, pen-test before launch.
Risks: authz bugs (IDOR), billing edge cases, noisy-neighbor performance, migration downtime. Motion: level 0-1 in-app, level 2 on marketing.

## 6. Content / blog / news / documentation
Stack: Next/Astro MDX, headless CMS, or WordPress. Must: article templates with Article schema, author pages (E-E-A-T), categories/tags without thin pages, internal linking modules, TOC, reading progress, fast typography, RSS, newsletter, image pipeline, search, related posts, ad/affiliate disclosure, AMP not required. Risks: thin/duplicate content, intrusive interstitials, CLS from ads. Motion: level 0-1.

## 7. Marketplace / directory / listings
Must: search/filter facets with crawl control (canonical + noindex rules), listing schema, verification/trust system, reviews moderation, messaging, payments/escrow compliance, reporting/abuse flow, anti-scraping, KYC where required, seller dashboards. Risks: spam, fraud, legal liability (intermediary rules), duplicate pages. Plan moderation and takedown from day one.

## 8. Landing page / campaign micro-site
Must: single goal, message match with ad, hero + proof + offer + FAQ + CTA, form with minimal fields, instant load (< 1.5s LCP), tracking (UTM, pixels, conversions), A/B variants, thank-you page for conversion tracking, noindex if paid-only. Motion: level 1-3 depending on brand; never hurt LCP.

## 9. Booking / service / appointment
Must: availability calendar, timezone handling, double-booking prevention (DB constraints/locks), reminders (email/WhatsApp), cancellation/reschedule rules, deposits/payments, staff/resource model, Google Calendar sync, no-show handling, accessibility of date pickers.

## 10. Education / LMS / kids-adjacent (Gen Alpha)
Must: progress tracking, gamification with honest feedback, parent/guardian consent flows (DPDP minors), no behavioral ads, content moderation, accessibility (captions, keyboard, dyslexia-friendly options), offline/low-bandwidth modes, safe communication features. Motion/SFX: playful level 2-3, muted by default with clear control.

## 11. Realtime / communication / accessibility-tech (SignBridge-type)
Must: WebRTC (STUN/TURN, simulcast), low-latency pipelines, on-device ML where privacy matters (WASM/WebGPU), captions/transcripts, device permission UX, bandwidth adaptation, consent for recording, abuse controls, accessibility-first UI (large targets, high contrast, visual alerts), fallback text chat, E2E considerations, monitoring of call quality (jitter/packet loss), privacy policy specific to AV data.

## 12. Internal tool / admin panel
Must: SSO or strong auth + MFA, granular roles, audit logs, CSV import/export with validation, bulk actions with undo, search, pagination, keyboard shortcuts, error-tolerant forms, backups, IP allow-list/VPN. Motion level 0. Prefer boring stable stack and component library (shadcn/MUI).

## 13. API / backend service only
Must: OpenAPI contract, versioning, authN/Z, rate limits + quotas, idempotency, pagination, error schema, observability (traces/logs/metrics), migrations, CI with contract tests, SDK/Postman, SLAs, security scanning, deprecation policy, sandbox keys.

## 14. WordPress/Elementor rebuilds (site-specific pointers in references/12)
Must: staging, backups before changes, minimal plugin set, hardened admin, caching + image optimization, SEO plugin configured, schema, redirects for changed URLs, forms with DB storage + spam control, ownership transfer of accounts.
