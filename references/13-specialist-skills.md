# 13: Specialist skills: when one-for-all hands off (router)

one-for-all stays the **orchestrator**: intake, brain pass, research, plan, release gates, learning ledger. For deep work in a niche it hands off to a specialist skill, then pulls the result back into the gates. Don't duplicate specialist content here; open the specialist.

## The specialists (13) - each runs as its own agent (`agents/<id>.md`)
| Skill | Use it when | Stage | Overlap / fallback domain file here |
|---|---|---|---|
| `security-master` | threat model, hardening, rate limiting, bot defence, headers/CSP, review, **hacked-site response** | discover + harden gate (alone first on INCIDENT) | `domains/security.md`, 01b |
| `legal-compliance` | privacy and consent, consumer law, tax display, dark patterns, accessibility law, IP, minors, breach duties; regional packs (EU, UK, US, Canada, LatAm, APAC, Gulf, Africa, India) | discover + harden gate | `09-legal-compliance.md`, `legal/*` |
| `docs-master` | PRD/SRS/BRD, diagrams (C4/ERD/sequence/wiring), law register, runbooks, launch docs | discover + launch | `domains/sdlc-docs.md`, 01d |
| `design-master` | UX/UI direction, IA, tokens, components, responsive system | design | `domains/design.md`, 04, 05 |
| `lenisap-bits` | GSAP, ScrollTrigger, Lenis, React Bits, web 3D (device-tiered, reduced-motion safe) | design | skill `lenisap-bits` (fallback `domains/lenisap-bits.md`), 06 |
| `motion-master` | motion-graphics video (script, storyboard, SFX, VO, render) | design | `06`, `domains/motion-design-pro.md` |
| `creative-studio` | static creatives + image-AI prompts | design | `domains/graphics.md` |
| `backend-data-master` | APIs, DB, migrations, queues, caching, rate-limit implementation | build | `domains/backend-architecture.md`, `domains/database.md` |
| `ecommerce-master` | catalogue, cart, checkout, payments for any market (Stripe, Adyen, PayPal, Razorpay, local methods, COD), inventory, orders | build | `domains/ecommerce.md` |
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

## Meta agents added in v2.5 to v2.9 (each is `agents/<id>.md`, no sibling skill folder)

| Agent id | Use it when | Stage |
|---|---|---|
| `design-critic` | adversarial design review, 10-axis score, max 3 revision rounds | design |
| `design-jury` | 10-persona voting council on any design output | design |
| `legal-jury` | 10-jurisdiction voting council on policies, contracts, consent | discover + harden |
| `security-jury` | 8-persona security voting council, ship bar greater than or equal to 8.0 | harden gate |
| `product-jury` | 6 PM archetypes voting on specs and PRDs | discover + design |
| `code-review-jury` | 6 dev personas on PR diffs with line findings | build + harden |
| `launch-jury` | 6 GTM personas on launch assets with risk register | launch |
| `pricing-jury` | 6 pricing strategists on pricing pages | design + launch |
| `ux-research-jury` | 6 user types on UI flow with friction log (also A/B prediction mode) | design + harden |
| `qa-jury` | 6 fake customers driving Playwright on a live URL | harden + ship |
| `reverse-engineer` | infer stack, infra, data model from a public URL | discover |
| `benchmark-suite` | measure OFA self-metrics for README | ship |
| `red-team-self` | 6 attack lenses on OFA output before ship | harden |
| `mcp-server` | expose OFA as MCP server to Cursor, Claude Desktop, VS Code | ship |
| `project-memory` | learn this repo over time (stack, risky files, patterns, wins) | intake |
| `figma-export` | HTML plus Tailwind to Figma JSON for designer handoff | design |
| `research-streams` | on-demand HN / GitHub / Awwwards / PH / Mobbin digest | discover |
| `changelog-auto` | commits to keep-a-changelog entry, Conventional Commits aware | ship |
| `observability-watchdog` | post-ship error, latency, cost, complaint nudges | launch |
| `brief-diff` | three interpretations of the prompt as concrete diffs | intake |
| `competitor-radar` | weekly diff of 5 competitor pages | discover |
| `legal-change-alerts` | watch public legal registers, suggest PR on change | harden |
| `runbook-generator` | on-call runbook per S1 alert with copy-paste commands | ship |
| `scaffold-from-screenshot` | layout spec to semantic HTML or React, via unslop plus critic plus jury | design |
| `migration-safety` | DB migration reversibility, locking, online DDL, expand-contract | harden |
| `integrations` | native GitHub, Slack, Linear, Notion via env-only keys | ship |
| `offline-mode` | air-gapped mode via `OFA_OFFLINE=1`; every public network call refuses | intake |
| `test-swarm` | 200-persona test swarm on the user's own app, every test type, auto-fix loop | harden + verify |
| `speed-engineer` | Finds the slow code, rewrites it and proves the same answers plus a measured speed-up (`scripts/speed.py`, references/65) | harden |
| `project-brain` | one common project brain (Obsidian vault + code graph), adapts to the user | intake + learn |
| `slop-guard` | anti-slop and code-reuse gate after every write during build | build |
| `seo-gap` | keyword and competitor gap from live pages | discover |
| `skill-finder` | best skills for a need from this repo, installed skills, Anthropic and GitHub, scanned before install (`scripts/skill_finder.py`) | intake |
| `self-update` | keeps OFA's own references and versions current, verified | intake (weekly) |
| `grill-me` | relentless interview that stress-tests a plan until every decision is settled | intake |
| `audit` | branch audit before push and as a release gate; deep dives per area | harden |
| `spec-writer` | gated spec before code: assumptions, success criteria, boundaries | discover |
| `spec-synth` | turns the conversation and codebase into a spec without interviewing | discover |
| `ticket-slicer` | tracer-bullet tickets with blocking edges | design |
| `spec-runner` | implements a spec ticket by ticket on one integration branch | build |
| `slice-builder` | thin vertical slices, green build between slices | build |
| `tdd-loop` | red to green, one test at a time through public interfaces | build |
| `debug-loop` | feedback loop first, reproduce, hypothesise, fix with a regression test | build |
| `two-pass-review` | two-axis review: standards and spec, side by side | harden |
| `language-reviewer` | idiom, safety and speed review per language, loading only the matching rules packs | harden |
| `doubt-reviewer` | fresh-context adversarial review of one decision | harden |
| `deep-modules` | deep modules: small interfaces, clean seams | design |
| `api-contract` | stable interfaces, one error format, idempotency, pagination | design |
| `ci-pipeline` | CI/CD quality gates, preview deploys, rollback workflow | ship |
| `git-workflow` | atomic commits, trunk-based branches, semver releases | ship |
| `context-curator` | project rules file and context budget for agents | intake |
| `source-verifier` | code grounded in official docs for the exact versions | build |
| `deprecation-planner` | removals and migrations: replacement first, expand-backfill-contract | build |
| `devtools-check` | real-browser verification via Chrome DevTools MCP | harden |
| `visual-receipts` | PNG screenshot per design output via headless chromium | harden |

