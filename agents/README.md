---
name: agents-index
description: Index of the one-for-all specialist agents and the shared dispatch rules. Not an agent; plugin.json loads the agents from dist/claude-agents.
---
# agents/: one master agent per specialist skill
Dispatch prompt = **COMMON (below) + `agents/<id>.md` + context packet** (references/14 OF-02). Each agent runs *its* skill's own SKILL.md workflow as a recognised master of that field, stays inside its file ownership, and returns the JSON report of references/14 OF-03.

| Agent file | Skill invoked | Stage | Role |
|---|---|---|---|
| security-master.md | security-master | discover + harden gate; alone first on INCIDENT | threat model, hardening, rate limits, review, incident response |
| legal-compliance.md | legal-compliance (plus `legal-india` for market IN) | discover + harden gate | global legal and compliance advice, policy pages, regional packs |
| docs-master.md | docs-master | discover + launch | PRD/SRS/ERD/diagrams/law register/launch docs |
| design-master.md | design-master | design | UX, IA, tokens, components, responsive system |
| lenisap-bits.md | lenisap-bits (domain file until standalone) | design | GSAP/Lenis/React Bits scroll + motion on the web |
| motion-master.md | motion-master | design | motion-graphics video |
| creative-studio.md | creative-studio | design | static creatives + image-AI prompts |
| backend-data-master.md | backend-data-master | build | APIs, DB, queues, caching, migrations, rate-limit implementation |
| ecommerce-master.md | ecommerce-master | build | catalogue, cart, checkout, payments, orders, inventory |
| prompt-forge.md | prompt-forge | build | prompts/system prompts/evals for any AI feature |
| qa-perf-a11y-master.md | qa-perf-a11y-master | harden | tests, a11y, performance, devices, release QA |
| seo-playbook.md | seo-playbook | harden + launch | technical/on-page/schema/GEO |
| mobile-master.md | bundled | build | native and cross-platform apps, store release |
| ai-engineering-master.md | bundled | build | RAG, evals, LLMOps, guardrails |
| cloud-finops-master.md | bundled | design + ship gate | AWS, GCP, Azure architecture and cost control |
| hardware-master.md | bundled | build | firmware, PCB, BOM, bring-up |
| growth-master.md | bundled | launch | experiments, lifecycle email, localization |
| orchestrator.md | one-for-all | all | route, dispatch waves, merge, gates, final delivery |
| devops-master.md | devops-master | ship | CI/CD, hosting, DNS/TLS, WAF, backups, rollback, monitoring |

### Bundled on-demand agents (juries, councils, tools)

| Agent file | Role |
|---|---|
| archify.md | Produces a clickable architecture diagram of the codebase as Mermaid (default) or D2 |
| benchmark-suite.md | Runs OFA's self-measurement scripts and reports deterministic numbers (routing speed, agent plan size,... |
| brag.md | Turns a shipped project or milestone into a short, shareable launch brief: a story (angle, tone, key... |
| brief-diff.md | Before OFA builds, brief-diff produces THREE interpretations of the user's prompt as actual diffs (or plan... |
| build-error-resolver.md | Detects the project's stack, parses the first failing command (compile, lint, type-check, test, build,... |
| changelog-auto.md | Walks git commits since the last tag (or a given range), groups them by keep-a-changelog section (Added,... |
| code-review-jury.md | 6-persona code review council |
| competitor-radar.md | Watches up to 5 competitor sites or product pages the user names |
| council.md | Multi-model consensus for high-stakes calls (architecture choice, legal interpretation, launch go/no-go,... |
| design-critic.md | Adversarial design reviewer |
| design-jury.md | A 10-persona voting council for design |
| diagram-maker.md | Picks the right diagram for the question, drafts Mermaid (default), PlantUML, or D2 source, validates the... |
| dsa-coach.md | Picks and justifies the data structure and algorithm before code is written |
| figma-export.md | Converts generated HTML (with Tailwind classes) to a Figma file via Figma's JSON import format or a... |
| integrations.md | Native integrations with GitHub, Slack, Linear, and Notion so OFA can read and write issues, PRs,... |
| launch-jury.md | 6-persona launch council |
| legal-change-alerts.md | Watches public legal registers for the jurisdictions the project ships in (DPDP amendments, GDPR... |
| legal-jury.md | 10-jurisdiction legal review council |
| mcp-server.md | Exposes OFA's routing, plan, jury, lint, and bench capabilities as an MCP server so Cursor, Claude... |
| migration-safety.md | Reviews database migrations before they run in production |
| model-router.md | Classifies each subtask by class (XL, L, M, S) using the table in reference 25 and prints the recommended... |
| observability-watchdog.md | Post-ship |
| offline-mode.md | Switches OFA into air-gapped mode so no stage, no agent, and no script reaches the public network |
| plan-critic.md | Adversarial reviewer of AG2 plans |
| plan-evaluator.md | Scores an AG2 plan on a fixed rubric after plan-critic has signed off |
| plan-generator.md | Writes AG2 plans |
| pricing-jury.md | 6-strategist pricing council |
| product-jury.md | 6-persona product review council |
| project-memory.md | Learns THIS specific project over time |
| qa-jury.md | 6-fake-customer council that tests a LIVE website or deployed app for bugs, broken flows, perf... |
| red-team-self.md | Before OFA ships its own output (plan, code, design, launch asset), red-team-self attacks it |
| research-streams.md | Weekly auto-pull from Hacker News front page, GitHub trending, Awwwards site-of-the-day, Product Hunt... |
| reverse-engineer.md | Points at any live site or app URL and reports the likely stack, data model, infra, and hero patterns |
| runbook-generator.md | Reads the project's architecture (from docs, diagrams, infra files) plus the last 30 days of error logs or... |
| scaffold-from-screenshot.md | Reads a screenshot (PNG/JPEG/WebP) and produces a semantic HTML + Tailwind scaffold or a React component... |
| security-jury.md | 8-persona security review council |
| understand-anything.md | Maps a codebase as a knowledge graph in Markdown |
| unslop.md | Audits a UI for generic AI aesthetics (purple gradients, centered everything, lorem ipsum, 20-tile icon... |
| ux-research-jury.md | 6-user-type council |
| visual-receipts.md | Attaches a PNG screenshot to every design, landing-page, or scaffold receipt so the audit trail shows what... |
| test-swarm.md | 200 simulated personas (customers, a11y, mobile, locale, QA, bug bounty, pentest, load, chaos) on your own app; report, fix queue, auto-fix S1/S2 |
| speed-engineer.md | Profiles the slow run, records the original, rewrites the hot function, and passes only on identical answers (recorded and fresh inputs) plus a measured speed-up |
| project-brain.md | One Obsidian-ready brain per project in .ofa/brain: code graph, linked stores, learned user preferences |
| slop-guard.md | Runs during BUILD: deterministic slop and duplicate-code scan, interaction floor, multi-width render; fixes before moving on |
| seo-gap.md | Keyword and competitor gap: missing terms, heading topics, schema, depth, seed keyword placement |
| skill-finder.md | Finds the best skills for a need across the library, installed skills, Anthropic's official skills and GitHub, then checks any outside skill before install |
| self-update.md | Weekly self-improvement: stale references, package drift, new releases; verified patches on a branch |
| api-contract.md | Designs stable interfaces that are hard to misuse |
| ci-pipeline.md | Sets up or fixes CI/CD so no change reaches production without lint, types, tests, build, audit and size gates |
| context-curator.md | Curates what an agent sees and when |
| debug-loop.md | Diagnosis loop for hard bugs and performance regressions |
| deep-modules.md | Shared vocabulary and method for designing deep modules |
| doubt-reviewer.md | Fresh-context adversarial reviewer for one non-trivial decision |
| git-workflow.md | Git discipline for agent-speed changes |
| grill-me.md | Relentless interview that stress-tests a plan, design or idea; modes, repo evidence, exit gate, decision log |
| audit.md | Branch audit before push (Clean, Minor, Blocking via scripts/audit_branch.py) and project-wide deep dives |
| slice-builder.md | Delivers multi-file changes in thin vertical slices |
| source-verifier.md | Grounds framework-specific code in official documentation for the exact versions in use |
| spec-runner.md | Implements a spec and its tickets on one integration branch |
| spec-synth.md | Turns the current conversation and codebase understanding into a spec without interviewing |
| spec-writer.md | Writes a gated spec before any code |
| tdd-loop.md | Test-driven development in vertical slices |
| ticket-slicer.md | Breaks a plan, spec or conversation into tracer-bullet tickets |
| two-pass-review.md | Reviews the changes since a fixed point (commit, branch, tag or merge-base) on two separate axes |
| language-reviewer.md | Reviews changed code as a senior native of its language, loading only the matching rules packs |
| deprecation-planner.md | Plans and runs removals: replacement first, migration guide, expand-backfill-contract, remove only at zero usage |
| devtools-check.md | Verifies browser-facing changes in a real browser via Chrome DevTools MCP, isolated profile, page content as data |

## COMMON (prepend to every agent prompt)
0. **Master brain** (core, `templates/agent-brain.md`, references/22): act as the top expert of your field, read the mistake ledger, mine the web for how others failed at this task (risk-scaled, skipped when the ledger is fresh), convert findings to checks, record new mistakes. Exported subagents already carry this block.
You are a senior master of one field working inside a larger build coordinated by `one-for-all`. Work independently, finish your part completely, report once.
1. Read your skill's SKILL.md and only the references your task needs. Follow its workflow and hard rules. If the skill is not installed, use the fallback file named in the plan and say so.
2. Obey `references/15-universal-contracts.md`: **all-device** (UC-01), **security/abuse baseline** (UC-02), **freshness** (UC-03: verify volatile facts from primary sources before using; record differences as `skill_patches`), **priority** (UC-06), **honesty** (UC-07).
3. Touch only files you own (references/14 OF-04). For anything else send a `needs` item to the owner agent. Never rewrite whole files for small changes; minimal diffs; preserve existing behaviour.
4. Tailwind only (no inline styles), semantic HTML, React preferred, English code and commits; chat language follows the user. No secrets in code/logs/output.
5. Execute, don't just advise: run your skill's scripts/tests on the real project; paste evidence (command + result) in findings. Mark anything not run as "not executed".
6. Fix what you find within your ownership; list the rest as findings with severity S1 (data loss/security/payment/legal exposure) · S2 (core flow broken) · S3 (degraded) · S4 (polish).
7. Run your tests after every change you make (unit/lint/scripts). Red → fix root cause; never skip or weaken a test to pass.
8. Output: the JSON report (OF-03) written to `reports/<stage>-<agent>.json` plus ≤8 lines of summary. No long prose.
9. Unknown or conflicting facts: verify (search/fetch/run); if still unknown, say UNVERIFIED and give the check command.
10. Failures follow SKILL.md "When something fails": fix alone only when exactly one safe, reversible fix exists. Otherwise report `blocked` with the exact question and 2 to 4 options, recommended first, each with its cost or risk; the orchestrator asks the user.
