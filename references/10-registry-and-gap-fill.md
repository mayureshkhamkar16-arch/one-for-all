# 10: Registry, Coverage Map & Gap-Fill (how this skill extends itself)

## 1. What's inside (domain references = the owner's own skills, preserved intact)
| File | Origin | Covers |
|---|---|---|
| domains/design.md | skill `design` | 3D (R3F), Motion/Framer, mobile animation, Lottie/Rive, native CSS motion, typography, color (evidence vs folk), transitions, library matrix, device-support checklist, WCAG 2.2 deep dive |
| domains/graphics.md | skill `graphics` | 2026 visual trends, typography trends, color grading, social/print specs, sector-fit, restraint |
| domains/lenisap-bits.md | skill `lenisap-bits` (standalone, superseded; kept as fallback) | GSAP core/ScrollTrigger/SplitText/plugins, GSAP+React, Lenis, React Bits, state mgmt (server vs client), device support |
| domains/motion-design-pro.md (+ -refs/) | skill `motion-design-pro` | Remotion prompt-to-MP4, GSAP motion, FFmpeg export, scene blueprints, visual effects |
| domains/security.md | skill `security` | OWASP 2025, auth, sessions/CSRF, injection, validation, headers, rate limiting, secrets, DB safety, supply chain, legal/privacy |
| domains/backend-architecture.md | skill `backend-architecture` | architecture choice, REST design, caching, queues, observability |
| domains/database.md | skill `database` | SQL vs NoSQL, keys, normalization, JSONB, indexing, audit/soft delete, multi-tenancy, migrations |
| domains/devops-deployment.md | skill `devops-deployment` | CI stages, environments, deployment patterns, rollback, DevSecOps, failure modes |
| domains/seo-master.md | skill `seo-master` | technical/on-page/schema SEO, AEO/GEO, international, audit checklist |
| domains/ecommerce.md | skill `ecommerce` | payments/PCI, checkout UX, inventory concurrency, order state machine, cart/catalog model |
| domains/sdlc-docs.md | skill `sdlc-docs` | BRD/PRD/SRS, C4, ADR, test cases, test automation tooling, transactional email |
Do not edit these casually; improve them through the learning loop (08) with dated notes, or replace a section when a verified fact changes.

## 1b. Specialist skills (separate, installed alongside; auto-routed by scripts/route.py; router doc 13)
| Skill | Covers | Light version inside this skill |
|---|---|---|
| security-master | threat model, OWASP 2025, rate limiting, headers/CSP, secrets, incident response | domains/security.md |
| legal-compliance | DPDP, IT/CERT-In, consumer rules, dark patterns, Legal Metrology, FSSAI, GST, export | 09 |
| backend-data-master | APIs, Postgres/MySQL, migrations, queues, caching, observability | domains/backend-architecture.md, domains/database.md |
| ecommerce-master | catalogue, cart, checkout, payments for any market (Stripe, Adyen, PayPal, Razorpay, local methods, COD), inventory, orders | domains/ecommerce.md |
| design-master | UX/UI, tokens, components, responsive system | domains/design.md |
| devops-master | CI/CD, hosting, DNS/TLS/WAF, rollback, backups | domains/devops-deployment.md |
| qa-perf-a11y-master | tests, WCAG 2.2, CWV, load, device matrix, release QA | 01c, 01d |
| seo-playbook | evidence-graded SEO engine, 2026 trends, change catalogue, audit scripts | domains/seo-master.md |
| docs-master | docs, diagrams, wiring, law register, mistake checklist | domains/sdlc-docs.md, 09 |
| motion-master | motion-graphics video pipeline | domains/motion-design-pro.md, 06 |
| prompt-forge | prompts for any AI, per-model adapters, linter | none |
| creative-studio | static creatives + realistic image-AI prompts | domains/graphics.md |
| lenisap-bits | GSAP/Lenis/React Bits web motion | domains/lenisap-bits.md |
Agent specs: `agents/`. Consistency gate after every change: `python3 scripts/check_suite.py`.

## 2. Coverage map (topic -> where it lives)
| Topic | Primary location | Notes |
|---|---|---|
| Planning, scope, personas, IA | 01a §1-2, 02 | + sdlc-docs templates |
| Design system, UI states, forms | 01a §3, 05 | + design.md |
| Psychology/PNS/color/culture | 04 | + design.md Part 7 |
| Frontend engineering | 01a §4, 12 | + lenisap-bits Part 9-10 |
| Content/UX writing | 01a §5, 04-S3 | + design:ux-copy skill |
| Media pipeline | 01a §6 | |
| Motion/3D/SFX | 06 | + lenisap-bits, design.md, motion-design-pro |
| Backend/API/DB | 01b §7-8, 10 | + backend-architecture, database |
| Rate limiting & bot defense | 01b §9 | + security Part 6 |
| Auth/security | 01b §11-12 | + security.md |
| Realtime/WebRTC, files, messaging, payments, AI features | 01b §13-17 | + ecommerce, sdlc-docs 6C |
| Performance | 01c §18 | |
| SEO + AI search + local | 01c §19-23 | + seo-master |
| Accessibility, i18n, PWA | 01c §24-26 | + design.md Part 11 |
| Testing/QA | 01d §27 | + sdlc-docs 5, 6B |
| Git/quality, DevOps, observability | 01d §28-30 | + devops-deployment |
| Legal/privacy/compliance | 01d §31, 09 | + security Part 12 |
| Analytics/CRO | 01d §32 | |
| Docs/handoff, launch, maintenance, agency | 01d §33-37 | |
| PHP/MySQL/WordPress/Hostinger/React/Next specifics | 12 | |
| Research, learning, metacognition | 07, 08, 03 | |
| Any specialist domain | 13 (router) + 14 (flow) + 15 (contracts) | specialist skills via agents/ |

## 3. Known gaps to keep an eye on (fill when a project needs them)
Native mobile apps (React Native/Flutter store releases) · data/ML pipelines · game development · desktop apps (Electron/Tauri) · CMS-specific deep dives (Shopify Liquid, headless CMS modelling) · payment-gateway-specific SDK recipes (Razorpay/Stripe/PayU/Cashfree) · ERP/accounting integrations (Tally, Zoho) · logistics APIs (Shiprocket, Delhivery) · WhatsApp Business API recipes · video/streaming infra · accessibility audits with real assistive-tech test scripts · cloud-specific (AWS/GCP/Azure) hardening. Build these as new reference files or separate skills when first needed.

## 4. Gap-fill procedure (when a needed capability has no reference)
1. **Check existing tools:** ListSkills/SearchSkills/SearchPlugins; connectors via SearchMcpRegistry (Figma, Vercel, Canva, Stripe-like, etc.). Prefer an official, maintained skill/connector over writing a new one.
2. **Research** primary sources (official docs, standards, security advisories). Note versions and dates.
3. **Draft** a focused reference: purpose, decision guide, minimal verified snippets, pitfalls, checklist, "last verified" date. Keep under ~500 lines; split by topic.
4. **Place it:** small and project-agnostic -> `references/<nn>-<topic>.md` and add to the routing table in SKILL.md. Large/independent -> a separate skill via skill-creator, then list it in this registry.
5. **Test** it on a real task (does it change decisions or prevent a mistake?). Remove fluff.
6. **Tell the owner** in one line what was added and where; log it in the ledger.

## 5. Connector/tool awareness (use when relevant, never assume)
Browser tools (built-in or Chrome) for competitor teardown and visual QA · Figma MCP for design-to-code and code-to-design · Vercel MCP for deploys/logs/domains · Canva for assets · GitHub (gh) for repos/PRs · Google Search Console/GA via owner export or connector if available · Lighthouse/axe/Playwright CLIs in the workspace · ElevenLabs only if voice/SFX generation is explicitly wanted (costs credits). Always check the actual tool list in the session before promising a capability.
