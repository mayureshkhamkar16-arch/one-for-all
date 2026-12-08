# 13: Specialist skills: when one-for-all hands off (router)

one-for-all stays the **orchestrator**: intake, brain pass, research, plan, release gates, learning ledger. For deep work in a niche it hands off to a specialist skill, then pulls the result back into the gates. Don't duplicate specialist content here; open the specialist.

## The specialists (13) - each runs as its own agent (`agents/<id>.md`)
| Skill | Use it when | Stage | Overlap / fallback domain file here |
|---|---|---|---|
| `security-master` | threat model, hardening, rate limiting, bot defence, headers/CSP, review, **hacked-site response** | discover + harden gate (alone first on INCIDENT) | `domains/security.md`, 01b |
| `legal-compliance` | privacy and consent, consumer law, tax display, dark patterns, accessibility law, IP, minors, breach duties; regional packs (India DPDP/GST/FSSAI, EU, UK, US, Gulf) | discover + harden gate | `09-legal-compliance.md`, `legal/*` |
| `docs-master` | PRD/SRS/BRD, diagrams (C4/ERD/sequence/wiring), law register, runbooks, launch docs | discover + launch | `domains/sdlc-docs.md`, 01d |
| `design-master` | UX/UI direction, IA, tokens, components, responsive system | design | `domains/design.md`, 04, 05 |
| `lenisap-bits` | GSAP, ScrollTrigger, Lenis, React Bits, web 3D (device-tiered, reduced-motion safe) | design | skill `lenisap-bits` (fallback `domains/lenisap-bits.md`), 06 |
| `motion-master` | motion-graphics video (script, storyboard, SFX, VO, render) | design | `06`, `domains/motion-design-pro.md` |
| `creative-studio` | static creatives + image-AI prompts | design | `domains/graphics.md` |
| `backend-data-master` | APIs, DB, migrations, queues, caching, rate-limit implementation | build | `domains/backend-architecture.md`, `domains/database.md` |
| `ecommerce-master` | catalogue, cart, checkout, Razorpay/COD/UPI, inventory, orders | build | `domains/ecommerce.md` |
| `prompt-forge` | prompts/system prompts/evals for any AI, AI-feature safety | build | none |
| `qa-perf-a11y-master` | unit/e2e tests, WCAG 2.2, CWV/Lighthouse, load tests, device matrix, release QA | harden | 01c, 01d |
| `seo-playbook` | technical/on-page/schema SEO, local, AI-search, migrations | harden + launch | `domains/seo-master.md`, 01c |
| `devops-master` | CI/CD, hosting, DNS/TLS/WAF, rollback, backups, monitoring | ship | `domains/devops-deployment.md`, 01d |
Plugin skills (`searchfit-seo:*`, `design:*`, `engineering:*`, `canva:*`, `gsap-skills:*`) are optional helpers, not owners.

Stages, waves, dependencies and mode rules are encoded in `scripts/route.py` (unit-tested); agent execution, report schema and file ownership are in `14-orchestration-flow.md`; shared contracts in `15-universal-contracts.md`.

## Handoff protocol
1. **Detect**: run `scripts/route.py` (or match a row above) → say in one line: "Specialist: <skill> (deep work), one-for-all gates after."
2. **Pass context**, don't re-ask: owner profile (00), market/country, stack/hosting, brand assets, goal, deadline, what the user already said.
3. **Run the specialist's own workflow** (its SKILL.md, its freshness gate). Don't paste its references into this skill.
4. **Pull back**: map the specialist's output to one-for-all release gates (G6 SEO, G8 legal, G9 anti-slop, G10 content, G12 ledger) and record lessons in the ledger.
5. **Fallback**: if the specialist is not installed, use the matching domain file in this skill (quick reference), say it is the lighter version, and name the specialist that would go deeper.

## Typical combined flows
| Project | Order |
|---|---|
| New website / store | one-for-all (intake, design direction, build) → `docs-master` (PRD/ERD/wiring, law register) → `seo-playbook` (pre-launch SEO) → `creative-studio` (launch posts, OG image) → `docs-master` launch checklist |
| Site revamp | one-for-all AUDIT → `seo-playbook` (migration/redirects) → `docs-master` (mistake ledger) |
| Product/brand video | `motion-master` (storyboard, voice, SFX) → `prompt-forge` (prompts for AI video/voice/music tools) → `creative-studio` (cover/thumbnail) |
| Social campaign | `creative-studio` (concept, specs, image prompts) → `prompt-forge` (if prompting a non-image AI for copy) → one-for-all G10 content gate |
| AI feature inside an app | one-for-all (backend, security) → `prompt-forge` (system prompt, evals, injection safety) → `docs-master` (privacy/DPDP) |

## Rules
- Specialist wins on its niche details; one-for-all wins on cross-cutting gates (security, responsive, a11y, legal flags, honesty).
- Never claim a specialist's result without running its verification steps.
- When two skills disagree on a verified fact, prefer the one with the newer `as_of` date and a primary source; log the conflict in the ledger.
- Keep this router current: when a new specialist skill is built, add a row here and in SKILL.md.
| `mobile-master` | native or cross-platform apps, store review and release | build | `domains/mobile-apps.md` |
| `ai-engineering-master` | RAG, evals, LLMOps, guardrails for any model feature | build | `domains/ai-engineering.md` |
| `cloud-finops-master` | AWS, GCP, Azure architecture, landing zone, cost model | design + ship gate | `domains/cloud-finops.md` |
| `hardware-master` | firmware, PCB, BOM, bring-up, safety | build | `domains/hardware-firmware.md` |
| `growth-master` | analytics, experiments, lifecycle email, localization | launch | `domains/growth-lifecycle-i18n.md` |
| `voice-agent-master` | real-time voice agents and telephony | build | `domains/voice-agents.md` |
