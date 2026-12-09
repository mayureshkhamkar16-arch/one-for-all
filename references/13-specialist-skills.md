# 13: Specialist skills: when one-for-all hands off (router)

one-for-all is a thin **orchestrator**: intake, prompt refinement, brain pass, research, plan, release gates, learning ledger. It carries no field knowledge of its own. Each field lives in exactly one skill (one SKILL.md plus references and scripts) and one agent file here. Install the field skills you need; the router names the one to use.

## One skill per field (each runs as its own agent, `agents/<id>.md`)
| Skill | Field and areas | Stage | If not installed |
|---|---|---|---|
| `prompt-forge` | prompt refinement for any AI; always first | intake (always) | write the brief by hand with references/16 |
| `design-master` | all design: ui, web-motion, web-3d, creative | design | follow the hard rules in SKILL.md and checklist 01a; say it is the light version |
| `architecture-master` | architecture and system design: craft, backend-data (APIs, DB, queues, cloud cost) | design + harden gate | checklist 01b; name the skill that goes deeper |
| `security-master` | appsec, llm security tests, security learning | discover + harden gate (alone first on INCIDENT) | checklist 01b |
| `seo-playbook` | seo and growth (lifecycle, i18n) | harden + launch | checklist 01c |
| `legal-master` | legal and compliance: india, global | discover + harden gate | checklist 01d, state the limit |
| `docs-master` | documents and diagrams: core, academic (synopsis, project report, UML) | discover + launch | checklist 01d |
| `dsa-master` | data structures and algorithms | build, on request | none |
| `motion-director` | finished videos: motion graphics, 3D, reels | design | none |
| `qa-perf-a11y-master` | tests, a11y, performance, devices, release QA | harden | checklist 01c, 01d |
| `devops-master` | CI/CD, hosting, DNS/TLS, rollback, backups | ship | `domains/devops-deployment.md` |
| `ecommerce-master` | catalogue, cart, checkout, payments, inventory, orders | build | `domains/ecommerce.md` |
| `mobile-master` (bundled) | native and cross-platform apps, store release | build | `domains/mobile-apps.md` |
| `ai-engineering-master` (bundled) | RAG, evals, LLMOps, guardrails | build | `domains/ai-engineering.md` |
| `hardware-master` (bundled) | firmware, PCB, BOM, bring-up, safety | build | `domains/hardware-firmware.md` |

Merged skills (delete the old ones when you install the field skill): `design-master` replaces lenisap-bits, creative-studio and 3d-master; `architecture-master` replaces backend-data-master; `security-master` replaces security-learning-master; `legal-master` replaces legal-india; `motion-director` replaces motion-master and 3d-animation. Voice agents are not part of this skill set.

Plugin skills (`searchfit-seo:*`, `design:*`, `engineering:*`, `canva:*`, `gsap-skills:*`) are optional helpers, not owners.

Stages, waves, dependencies and mode rules are encoded in `scripts/route.py` (unit-tested); agent execution, report schema and file ownership are in `14-orchestration-flow.md`; shared contracts in `15-universal-contracts.md`.

## Handoff protocol
1. **Detect**: run `scripts/route.py` (or match a row above) and say in one line: "Specialist: <skill> (deep work), one-for-all gates after."
2. **Pass context**, do not re-ask: owner profile, market and country, stack and hosting, brand assets, goal, deadline, and the refined brief (`.ofa/brief.md`).
3. **Run the specialist's own workflow** (its SKILL.md and freshness gate). Do not paste its references into this skill.
4. **Pull back**: map the specialist's output to the release gates (G6 SEO, G8 legal, G9 anti-slop, G10 content, G12 ledger) and record lessons in the ledger.
5. **Fallback**: if the specialist is not installed, use the fallback in the table, say it is the lighter version, and name the specialist that would go deeper.

## Typical combined flows
| Project | Order |
|---|---|
| New website or store | prompt-forge (brief) -> `architecture-master` (decisions) -> `design-master` (direction, build) -> `docs-master` (PRD, ERD, law register) -> `seo-playbook` (pre-launch) -> `legal-master` -> `qa-perf-a11y-master` -> `devops-master` |
| Site revamp | one-for-all AUDIT -> `seo-playbook` (migration, redirects) -> `design-master` -> `docs-master` |
| Product or brand video | `motion-director` (storyboard, voice, sound) -> `prompt-forge` (prompts for AI video, voice or music tools) -> `design-master` creative area (cover, thumbnail) |
| Social campaign | `design-master` creative area (concept, specs, image prompts) -> `prompt-forge` (copy prompts) -> G10 content gate |
| AI feature inside an app | `architecture-master` -> `security-master` llm area (injection, leak, exfiltration tests) -> `prompt-forge` (system prompt, evals) -> `legal-master` (privacy) |
| College project | `docs-master` academic area (synopsis, report, UML, DFD) -> `architecture-master` (design) -> `dsa-master` (algorithms) -> `docs-master` (viva notes) |
| Hackathon | hackathon mode in SKILL.md: demo first, short gates |

## Rules
- Specialist wins on its niche details; one-for-all wins on cross-cutting gates (security, responsive, a11y, legal flags, honesty).
- Never claim a specialist's result without running its verification steps.
- When two skills disagree on a verified fact, prefer the one with the newer `as_of` date and a primary source; log the conflict in the ledger.
- One skill per field: when a new area is added, put it inside the field skill, not in a new skill; update this table and SKILL.md.
