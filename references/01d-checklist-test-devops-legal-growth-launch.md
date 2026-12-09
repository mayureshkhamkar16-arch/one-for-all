# 01d: Lifecycle Checklist: Testing, DevOps, Observability, Legal, Growth, Docs, Launch, Maintenance, Agency

Legend as in 01a. Deep detail: domains/devops-deployment.md, docs-master (core area, test cases), security-master (appsec area), legal-master:references/global/00-legal-compliance.md.

## 27. Testing & QA
- [M] Test pyramid: many unit, fewer integration, few E2E on revenue/critical paths - fast + confident
- [M] Unit tests for business rules (pricing, tax, stock, permissions, validation) - logic correctness
- [M] Integration tests with real DB (containers) + API contract tests - wiring correctness
- [M] E2E (Playwright) for signup/login, checkout/payment, inquiry form, admin CRUD - user-visible truth
- [M] Manual exploratory pass on real devices (iPhone Safari, mid-range Android, tablet, desktop) - what automation misses
- [M] Responsive pass at 320/375/768/1024/1440/1920 + landscape + zoom 200% - launch-blocking
- [M] Cross-browser: Chrome, Edge, Firefox, Safari (macOS + iOS), Samsung Internet - compatibility
- [M] Form tests: validation, errors, spam control, success states, email arrival, DB row - lead integrity
- [M] Payment tests: success, failure, cancel, timeout, duplicate webhook, refund, partial refund - money safety
- [M] Security tests: authz matrix (user A cannot touch user B), injection fuzz, upload abuse, rate-limit trips - see 12
- [M] Accessibility tests (axe + keyboard + screen reader spot-check) - see 24
- [M] Performance tests: Lighthouse CI, throttled mobile, bundle budgets - see 18
- [S] Load/stress/soak tests (k6/Locust) at 2-5x expected peak; find breaking point; test cold start - capacity truth
- [S] Visual regression (Playwright/Chromatic/Percy) for design-system components - accidental UI drift
- [S] Test data builders/factories; deterministic clocks; no sleeps - non-flaky tests
- [S] Mutation/coverage targets on critical modules (not a vanity global %) - meaningful coverage
- [S] Email rendering tests (Litmus/Email on Acid or manual Gmail/Outlook/Apple Mail) - template safety
- [S] Chaos-lite: kill DB/cache/queue in staging, verify graceful degradation - resilience
- [S] UAT with client using acceptance criteria; sign-off recorded - scope closure
- [S] Regression checklist run per release; bug severity/priority taxonomy - consistency
- [O] Contract tests with partners (Pact) - API compatibility
- [O] Synthetic monitoring reusing E2E scripts in prod - 24x7 coverage

## 28. Git, Code Quality & Collaboration
- [M] Git with protected main; PRs required; CI must pass; at least one review (or self-review checklist when solo) - change safety
- [M] Conventional commits / clear messages; small PRs; PR template with test + risk notes - readable history
- [M] Linter + formatter + typecheck (ESLint/Prettier/TS strict, PHPCS/PHPStan/Psalm for PHP) - consistency and early bugs
- [M] Pre-commit hooks (lint-staged, secret scan) - stops bad commits locally
- [M] `.gitignore` correct; no secrets/build artifacts/uploads in repo; history scanned if leaked - repo hygiene
- [S] Folder structure convention documented; feature-based modules - navigability
- [S] Dependency update cadence (Renovate/Dependabot weekly; security patches immediately) - supply-chain currency
- [S] Code review checklist (security, perf, a11y, tests, naming, rollbacks) - shared bar
- [S] Tech-debt log with owners and dates - conscious debt
- [S] Semantic versioning + changelog + release tags - traceable releases
- [S] Dev containers / `make setup` one-command onboarding - new dev productive in minutes
- [O] Monorepo tooling (Turborepo/Nx) with boundaries - multi-app scale

## 29. DevOps, Hosting & Deployment
- [M] Environments: local, preview/staging, production; config parity; staging `noindex` + basic auth - safe testing
- [M] CI: install, lint, typecheck, test, build, audit, secret scan - gate before deploy
- [M] CD: automated deploy from main/tag; preview deploy per PR; artifact immutability - repeatable shipping
- [M] Hosting fit: static/edge (Vercel/Netlify/Cloudflare Pages), PHP shared/VPS (Hostinger/cPanel), containers/cloud when needed - right-size cost/control
- [M] DNS: A/AAAA/CNAME/MX/TXT, TTL lowered before cutover, CAA, SPF/DKIM/DMARC - correct routing + mail
- [M] SSL/TLS auto-renew + expiry alert; HTTP->HTTPS; HSTS - trust and security
- [M] CDN + cache rules (static long TTL, HTML short/SWR) + cache purge procedure - speed and control
- [M] Secrets in platform vault/CI secrets; scoped per environment; rotation schedule - leak containment
- [M] Backups: app files + DB + uploads, 3-2-1 rule, restore tested, retention defined; RPO/RTO written - recoverability
- [M] Rollback plan tested (previous build, DB migration reversibility, feature flag off) - minutes not hours
- [M] Zero/low-downtime deploy (atomic symlink/blue-green/canary/rolling); maintenance page ready - no outage windows
- [M] Server hardening (PHP/Nginx/Apache): disable dir listing, hide versions, correct file perms (644/755; never 777), block `.env/.git/.htaccess` access, disable risky PHP funcs, `display_errors` off in prod - shared-host classics
- [M] Cron jobs configured + monitored (cPanel/hPanel/Vercel Cron/queue workers supervised) - scheduled work actually runs
- [S] IaC (Terraform/Pulumi) for non-trivial infra; Docker for parity - reproducible environments
- [S] Preview URLs protected; PR deploy comments with Lighthouse/screenshots - fast review
- [S] Cost monitoring + budget alerts; pricing-cliff awareness (bandwidth, function invocations, image transforms) - no surprise bills
- [S] Edge/region selection near users (Mumbai/Singapore/Dubai) - latency
- [S] Database migrations run as a deploy step with backup + lock timeout; expand/contract - safe schema change
- [S] WAF/rate limiting at edge; bot management - see 9
- [S] Email deliverability monitoring (DMARC reports) - spoof/deliverability visibility
- [O] Kubernetes - only if scale/ops maturity justifies
- [O] Multi-region/DR failover - high-availability products
- [O] Domain portfolio management (renewals, auto-renew, registrar lock, WHOIS privacy) - avoid expiry disasters

## 30. Observability & Operations
- [M] Uptime monitoring with multi-region checks on home, login, checkout, API health - know before customers
- [M] Error tracking (Sentry etc.) with release tags + source maps (private) + PII scrubbing - actionable errors
- [M] Structured logs with request IDs; central search; retention per law (CERT-In: 180 days in India for relevant logs - see 09) - forensics and compliance
- [M] Alerts routed to a human with runbook links; avoid alert fatigue - useful paging
- [M] Time sync (NTP) on servers - log correctness (also CERT-In direction)
- [S] APM/tracing (OpenTelemetry) for slow endpoints and dependency calls - pinpoint bottlenecks
- [S] SLOs/SLIs + error budget for critical journeys - objective reliability target
- [S] Dashboards: traffic, errors, latency, saturation, business KPIs (orders, leads) - health at a glance
- [S] Synthetic journeys (login, add-to-cart, checkout test mode) - functional monitoring
- [S] Domain/SSL expiry, DMARC, GSC coverage/CWV alerts - silent-failure watchdogs
- [S] Incident runbook: severity levels, comms template, owner, postmortem (blameless) - calm response
- [O] Status page for customers - transparency for B2B/SaaS

## 31. Legal, Privacy & Compliance (summary; details and cautions in legal-master:references/global/00-legal-compliance.md)
- [M] Privacy Policy, Terms, Cookie Policy, Refund/Shipping/Return (E), Grievance Officer details (India e-commerce/intermediaries) - mandatory trust and law
- [M] Cookie/consent banner: non-essential blocked until consent, equal Accept/Reject prominence, granular, revocable, consent logged - GDPR/ePrivacy/DPDP direction
- [M] Data inventory + lawful basis/consent record; collect only what's needed; retention + deletion process - privacy by design
- [M] Data-principal/user rights flows: access, correction, erasure, withdraw consent, grievance - DPDP/GDPR
- [M] Breach response plan (internal escalation, CERT-In 6h, DPDP Board notice, user notice) - legal duty
- [M] Dark-pattern audit against India's 13 specified patterns (false urgency, basket sneaking, drip pricing, subscription trap, etc.) - CCPA enforcement
- [M] E-commerce disclosures (India): seller details, price incl. taxes, country of origin, return/refund, expiry/best-before as applicable; Legal Metrology declarations on packaged goods; FSSAI license number for food - Consumer Protection (E-Commerce) Rules, LM, FSSAI
- [M] GST-compliant invoices (GSTIN, HSN, place of supply); export docs for B2B export (IEC, shipping bill, certificates) - tax/trade law
- [M] Content/IP: licensed images/fonts/music, OSS license compliance, trademark check for brand/domain names, no scraped content reuse - avoid takedowns
- [S] Accessibility statement; compliance with RPwD/ADA/EAA as applicable - see 24
- [S] Children's data: avoid or implement verifiable parental consent (DPDP rule on minors) - if audience may include under-18
- [S] Marketing consent: email opt-in, TRAI/DLT for SMS, WhatsApp opt-in, unsubscribe - messaging law
- [S] Vendor DPAs, cross-border transfer review, sub-processor list - processor obligations
- [S] AI disclosure/EU AI Act/IT Rules on synthetic media if applicable - emerging law
- [O] Cyber insurance, ISO 27001/SOC 2 path - enterprise sales

## 32. Analytics, Marketing & Conversion
- [M] GA4 + GTM (or privacy-friendly alternative) with consent mode; events for key actions; test in DebugView - reliable measurement
- [M] Conversion tracking mapped to business KPIs (lead, purchase, call, WhatsApp click) - optimize what pays
- [M] UTM convention + campaign naming doc - clean attribution
- [S] Meta Pixel/CAPI, Google Ads tag, LinkedIn Insight as needed, server-side where possible, consent-gated - ad measurement
- [S] Heatmaps/session replay (Clarity/Hotjar) with input masking - behavior evidence
- [S] Funnel + drop-off analysis; A/B testing with real sample sizes - data-driven changes
- [S] CTA hierarchy, trust blocks near decisions, social proof (real), risk reversal - conversion fundamentals
- [S] Lead routing: CRM sync, instant WhatsApp/email alert, SLA for response - leads convert on speed
- [S] Email list + automation (welcome, abandoned cart, post-purchase) - retention
- [S] Social share cards + link previews tested (WhatsApp, LinkedIn, X) - share CTR
- [O] Personalization, recommendations - mature catalogs
- [O] Referral/loyalty programs - retention loops

## 33. Documentation & Handoff
- [M] README: what, stack, setup in <10 min, env vars, scripts, deploy, rollback - onboarding
- [M] `.env.example`, architecture diagram (C4), ADRs for big decisions, ERD - shared understanding
- [M] Credentials handover via password manager; ownership transfer of domain/hosting/GSC/GA/email to client - no hostage risk
- [S] Runbook: deploy, rollback, backup restore, cron list, incident steps, who to call - ops continuity
- [S] Admin manual (text + short videos) + training session - client self-sufficiency
- [S] API docs/Postman collection; changelog - integrators
- [S] SDLC doc set when contract demands it (PRD/SRS/test cases) - templates in docs-master:references/core/01-sdlc-lifecycle-and-docset.md
- [O] Design system site/Storybook - reuse

## 34. Pre-Launch Gate (48 hours before)
- [M] Content final: no lorem ipsum, placeholder images, fake reviews, TODOs, test data in prod
- [M] All forms, payments, emails, webhooks tested on production-like config (test mode, then 1 live low-value transaction)
- [M] SEO: titles/meta/canonicals, noindex removed from prod, robots/sitemap correct, redirects mapped, 404 page, JSON-LD validated
- [M] Analytics/pixels firing, consent behaving, conversions recorded
- [M] Security: headers verified (securityheaders.com style check), TLS grade, no exposed `.env/.git/phpinfo/debug`, admin locked, rate limits on
- [M] Performance and a11y budgets met on mobile
- [M] Backups taken and restore verified; rollback rehearsed; DNS TTL lowered
- [M] Legal pages live; cookie banner live; grievance/contact visible
- [M] Monitoring/alerts live; on-call person named for launch day
- [S] Soft launch to small audience; freeze window; launch announcement assets ready
- [S] Social previews, favicon, app icons, OG verified

## 35. Launch Day & Post-Launch (first 30 days)
- [M] Cutover plan + smoke test list executed immediately after deploy (home, search, add-to-cart, checkout, form, login)
- [M] Submit sitemap in GSC/Bing; request indexing for key pages; verify canonical host
- [M] Watch errors, uptime, logs, payments, email delivery for 7 days (daily check list)
- [M] Fix crawl errors/404s from GSC; confirm redirects; monitor rankings/traffic vs baseline
- [S] Collect real user feedback (survey/chat/heatmaps); triage into backlog
- [S] Day-7 and day-30 review: CWV field data, conversion rate, bounce, top exits, support tickets
- [S] Reviews/citations/GBP updates; content publishing cadence starts
- [S] Dependency/security patch cycle (monthly), backup restore drill (quarterly), accessibility + SEO audit (quarterly)

## 36. Maintenance & Growth (ongoing)
- [M] Monthly: updates, security patches, backup check, uptime/error review, broken link scan, SSL/domain expiry check
- [M] Quarterly: full audit (security, performance, SEO, a11y, legal changes), cost review, restore drill
- [S] Content refresh + new pages from GSC queries; internal-link updates - compounding SEO
- [S] CRO experiment cadence (1-2/month) with documented outcomes - steady gains
- [S] Roadmap review with client; deprecate dead features - avoid bloat
- [S] Track standards changes (OWASP, WCAG, Core Web Vitals, privacy law, payment rules) - keep this skill current (references/08)

## 37. Agency / Client-Work Layer (agency and freelance)
- [M] Proposal/SOW with scope, exclusions, revision limits, timeline, payment milestones, IP transfer on final payment, change-request rule - scope creep and payment protection
- [M] Client onboarding checklist: brand assets, accounts/access (in client's name), content owner, approvers, goals - smooth start
- [M] Written acceptance criteria and sign-off per milestone - dispute prevention
- [S] Maintenance retainer packages (security updates, backups, small edits, reporting) - recurring revenue and safety
- [S] Case study capture at launch (before/after metrics, screenshots, quote with permission) - sales proof
- [S] Handover + training + 30-day warranty terms - professional close
- [O] White-label/partner program - scale
