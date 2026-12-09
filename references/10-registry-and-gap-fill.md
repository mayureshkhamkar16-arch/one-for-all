# 10: Registry, Coverage Map & Gap-Fill (how this skill extends itself)

## 1. What lives where (one skill per field)
This skill is a thin hub. Field knowledge lives in the field skills; the hub keeps the lifecycle checklists (01a to 01d), the pipeline, the gates and a few domains that have no field skill yet.

| Field | Skill (areas) | Related hub domain notes |
|---|---|---|
| Design (UI, motion, 3D, creatives) | `design-master` (ui, web-motion, web-3d, creative) | none |
| Architecture and backend | `architecture-master` (craft, backend-data) | none |
| Security | `security-master` (appsec, llm, learning) | none |
| SEO and growth | `seo-playbook` (seo, growth) | none |
| Legal and compliance | `legal-master` (india, global) | legal-master:references/global/payments-tax-global.md |
| Documents and diagrams | `docs-master` (core, academic) | none |
| Data structures and algorithms | `dsa-master` | none |
| Video | `motion-director` | none |
| Prompts | `prompt-forge` | none |
| QA, DevOps, e-commerce | `qa-perf-a11y-master`, `devops-master`, `ecommerce-master` | `domains/devops-deployment.md`, `domains/ecommerce.md` |
| Mobile, AI engineering, hardware | bundled agents | `domains/mobile-apps.md`, `domains/ai-engineering.md`, `domains/hardware-firmware.md` |

Improve field references through the learning loop (08) with dated notes, or replace a section when a verified fact changes. Agent specs: `agents/`. Consistency gate after every change: `python3 scripts/check_suite.py`.

## 2. Coverage map (topic -> where it lives)
| Topic | Primary location | Deep detail |
|---|---|---|
| Planning, scope, personas, IA | 01a section 1-2, 02 | docs-master |
| Design system, UI states, forms | 01a section 3 | design-master ui area |
| Psychology, PNS, colour, culture | design-master ui/21 | design-master ui area |
| Frontend engineering | 01a section 4, 12 | design-master web-motion area |
| Content and UX writing | 01a section 5 | design:ux-copy plugin skill |
| Media pipeline | 01a section 6 | |
| Motion, 3D, SFX | design-master web-motion and web-3d areas | motion-director for video |
| Backend, API, DB | 01b section 7-8, 10 | architecture-master |
| Rate limiting and bot defence | 01b section 9 | security-master appsec area |
| Auth and security | 01b section 11-12 | security-master |
| Realtime, files, messaging, payments, AI features | 01b section 13-17 | architecture-master, ecommerce-master, security-master llm area |
| Performance | 01c section 18 | qa-perf-a11y-master |
| SEO, AI search, local | 01c section 19-23 | seo-playbook |
| Accessibility, i18n, PWA | 01c section 24-26 | design-master ui/09, qa-perf-a11y-master |
| Testing and QA | 01d section 27 | qa-perf-a11y-master, docs-master core |
| Git, DevOps, observability | 01d section 28-30 | devops-master |
| Legal, privacy, compliance | 01d section 31 | legal-master |
| Analytics and CRO | 01d section 32 | seo-playbook growth area |
| Docs, handoff, launch, maintenance, agency | 01d section 33-37 | docs-master |
| College documents (synopsis, report, UML) | docs-master academic area | |
| Algorithms and data structures | dsa-master | |
| PHP, MySQL, WordPress, Hostinger, React, Next specifics | 12 | |
| Research, learning, metacognition | 07, 08, 03 | |
| Any specialist domain | 13 (router), 14 (flow), 15 (contracts) | agents/ |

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
