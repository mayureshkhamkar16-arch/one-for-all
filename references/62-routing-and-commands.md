# 62: Routing table and command catalog

Loaded on demand. `scripts/route.py` names the rows a task needs; read only those rows.

## Routing table

| Task touches | Read |
|---|---|
| any new build | profile, 01a to 01d (filtered), 05, 17 |
| beginner questions | references/02-guide-mode.md |
| decisions, planning, debugging, retries | references/03-metacognition.md |
| prompts for any AI, request cleanup | references/16-prompt-refinement.md, specialist `prompt-forge` |
| clarify, plan, previews, hardware | references/17-clarify-plan-preview.md |
| AI-generated-code risks, hallucinated packages | references/18-vibe-coding-pitfalls.md |
| voice input, video, transcripts | references/19-media-voice-video.md, `scripts/media/` |
| market, language, tax, payments, locale | references/20-regions-and-markets.md |
| look, feel, brand, audience, UI | references/04, domains/design.md, domains/graphics.md, specialist `design-master` |
| anti-AI-slop design, specific cliches to avoid | references/36-design-anti-patterns.md |
| design inspiration, galleries, references, moodboard, make it not look AI-made | references/66-design-galleries-walkthrough.md, `design-master` |
| award-winning references, craft canon (Vercel, Linear, Rauno, Emil, Awwwards, Mobbin, Figma, Shopify) | references/37-design-craft-canon.md |
| color psychology, palettes per audience, WCAG checks | references/38-color-psychology.md, `/ofa-palette` |
| anchor concepts for any new design (terminal, zine, cards, blueprint, type-specimen, etc.) | references/39-design-anchor-concepts.md |
| typography pairings from Fontshare/Google (real combos, free) | references/40-typography-pairings.md |
| generate 3 radically different design directions, user picks one, refine | `/ofa-design-3`, `design-master` |
| 10-persona design jury vote on any HTML/CSS, agreed fixes, verdict | `/ofa-jury`, `design-jury` |
| adversarial design-critic (10-axis score, revision loop, max 3 rounds) | `design-critic` |
| shared council framework (jury pattern, verdicts, audience weighting, report format) | references/41-council-framework.md |
| 10-jurisdiction legal jury on policies/contracts/consent flows, heat-map + contradictions | `/ofa-legal-jury`, `legal-jury` |
| 8-persona security jury (red/blue/pentest/SOC/CISO/bounty/compliance/dev-defender), ship >= 8.0 | `/ofa-security-jury`, `security-jury` |
| 6 PM archetypes on specs/PRDs, segment-fit heat map, verdict | `/ofa-product-jury`, `product-jury` |
| 6 dev personas code review, line findings, suggested commit sequence | `/ofa-code-jury`, `code-review-jury` |
| 6 GTM personas on launch assets, launch-day risk register | `/ofa-launch-jury`, `launch-jury` |
| translation first-pass checklist (format, legal, dialect, RTL) - not a native-reviewer substitute | references/translation-checklist.md |
| 6 pricing strategists on pricing pages, price-value heat map, conversion blockers | `/ofa-pricing-jury`, `pricing-jury` |
| 6 user types on UI flows, friction log, abandon likelihood | `/ofa-ux-jury`, `ux-research-jury` |
| 6 fake customers on LIVE URL via Playwright, real bugs + perf + surface-security | `/ofa-qa-jury`, `qa-jury` |
| reverse-engineer any public site / app, stack + infra + data-model hints + replication path | `/ofa-reverse`, `reverse-engineer` |
| self-measurement benchmarks for README (no competitor comparison) | `/ofa-bench`, `benchmark-suite` |
| red-team-self attack on OFA's own pending output before ship, max 2 loops | `/ofa-redteam`, `red-team-self` |
| expose OFA as MCP server (Cursor, Claude Desktop, VS Code callable) | `/ofa-mcp`, `mcp-server` |
| project memory - learn THIS repo over time (stack, risky files, wins) | `/ofa-remember`, `project-memory` |
| HTML to Figma JSON export for designer handoff | `/ofa-figma`, `figma-export` |
| weekly HN + GitHub + Awwwards + Product Hunt + Mobbin digest | `/ofa-streams`, `research-streams` |
| git commits to keep-a-changelog entry | `/ofa-changelog`, `changelog-auto` |
| post-ship watchdog (errors, latency, cost, complaints) with nudges | `/ofa-watchdog`, `observability-watchdog` |
| three interpretations of the prompt as concrete diffs, auto-trigger on low confidence | `brief-diff` (built into `/ofa-start` and the intake stage) |
| monorepo awareness (Turborepo, Nx, pnpm workspaces, Cargo, Go) | references/monorepo.md |
| cold-start a new project from an idea in one command | `/ofa-start`, chains intake + brief-diff + plan |
| honest health check on the install (what is missing, broken, orphan) | `/ofa-doctor`, `scripts/doctor.py` |
| undo file changes made in a session from the receipts log | `/ofa-rollback --last`, `scripts/rollback.py` |
| export the current .ofa/ as a sanitized shareable tarball | `/ofa-export`, `scripts/session_export.py` |
| cloud-cost preview before deploy (reads infra files) | `/ofa-cost`, `cloud-finops-master` |
| migration safety (reversibility, locking, online-DDL, backfill, expand-contract) | `/ofa-migration`, `migration-safety` |
| weekly diff of 5 competitor pages (public, rate-limited) | `/ofa-radar`, `competitor-radar` |
| watch public legal registers; auto-PR when a clause change hits the project | `/ofa-legal-alerts`, `legal-change-alerts` |
| on-call runbook generator per S1 alert (arch + logs + owner) | `/ofa-runbook`, `runbook-generator` |
| screenshot to semantic HTML / Tailwind / React, routes through critic + jury | `/ofa-scaffold`, `scaffold-from-screenshot` |
| animation, scroll, 3D, SFX, video | references/06, domains/lenisap-bits.md, domains/motion-design-pro.md |
| research, competitors, trends | references/07-research-protocol.md |
| security, auth, headers, rate limits | domains/security.md, specialist `security-master` |
| API, services, caching, queues, schema | domains/backend-architecture.md, domains/database.md, `backend-data-master` |
| CI/CD, hosting, DNS, TLS, rollback | domains/devops-deployment.md, `devops-master` |
| SEO, schema, AI search | domains/seo-master.md, `seo-playbook` |
| store, cart, payments, inventory | domains/ecommerce.md, `ecommerce-master` |
| PRD, SRS, ADR, diagrams, wiring | domains/sdlc-docs.md, `docs-master` |
| laws, privacy, cookies, claims, licenses | references/09, references/legal/*, `legal-compliance` |
| tests, a11y, performance, devices | `qa-perf-a11y-master`, references/21 for every width up to 5120px |
| mobile apps, store release | domains/mobile-apps.md, `mobile-master` |
| AI features, RAG, evals, LLMOps | domains/ai-engineering.md, `ai-engineering-master` |
| AWS, GCP, Azure, cloud cost | domains/cloud-finops.md, `cloud-finops-master` |
| firmware, PCB, electronics | domains/hardware-firmware.md, `hardware-master` |
| growth, CRO, email, localization | domains/growth-lifecycle-i18n.md, `growth-master` |
| payments and tax by country, worldwide | domains/payments-tax-global.md |
| mistake ledger, master brain | references/22-master-brain.md, knowledge/mistakes/, `scripts/mistakes.py` |
| data structures, algorithms, Big-O, complexity, user-scale sizing | references/23-dsa.md, `dsa-coach`, knowledge/mistakes/dsa.md, `/ofa-dsa` |
| how the reply reads, ADHD mode, caveman, ponytail, impeccable | references/24-output-styles.md, `/ofa-adhd`, `/ofa-caveman`, `/ofa-impeccable` |
| architecture diagram, codebase onboarding, "where is X" | `archify`, `understand-anything`, `/ofa-map`, output under `.ofa/maps/` |
| UI animation, dialog, toast, drawer, page transition, reduced motion | references/domains/animation-emil.md |
| premium design, hero, landing, anti-slop, signature moment | references/domains/impeccable-design.md, references/05-design-direction-anti-slop.md |
| legal and compliance by region (EU, UK, US states, Canada, LatAm, APAC, Gulf, Africa; India has its own pack) | references/legal/other-regions.md, sector packs under `references/legal/`, `legal-compliance` |
| one pipeline idea to ship, non-coders, voice or broken prompts in any language | references/60-pipeline-and-hackathon.md, `scripts/pipeline.py`, `/ofa-go` |
| hackathon, 24 or 48 hour build, demo day | references/60-pipeline-and-hackathon.md, `/ofa-hack` |
| slow code, make it faster, profile, hot path, N+1, latency; prove the rewrite behaves the same | references/65-speed-engine.md, `speed-engineer`, `scripts/speed.py`, `/ofa-speed` |
| find a skill, best skills for X, which skill, install a skill from Anthropic or GitHub | `skill-finder`, `scripts/skill_finder.py`, `/ofa-find-skill` |
| any task: ready-made playbook for a narrow job (postgres tuning, remotion video, dunning, helm) | `library/INDEX.md`, `scripts/library.py search`, loaded by the router and the skill picker |
| my way: no gates, just warn, skip tests, no juries, auto approve, stop suggesting, normal path | `scripts/prefs.py`, `/ofa-prefs` |
| test everything: 200 personas, security, injection, load, perf, a11y, SEO, i18n, chaos; report and auto-fix | references/57-test-swarm.md, `test-swarm`, `scripts/swarm.py`, `/ofa-swarm` |
| project brain, Obsidian vault, code graph, remember preferences | references/58-project-brain.md, `project-brain`, `scripts/brain.py`, `/ofa-brain` |
| AI slop in UI or code, duplicate code, reuse check, interaction floor, combined design skills | references/59-design-layer.md, `slop-guard`, `scripts/slop_scan.py`, `/ofa-slop` |
| keyword research, competitor content gap, outrank | `seo-gap`, `scripts/seo_gap.py`, `/ofa-seo-gap` |
| full search visibility: technical SEO, schema, international (hreflang), local for a {{place}}, G6a to G6d | references/68-search-visibility.md, `seo-playbook`, `/ofa-seo` |
| answer engines, featured snippets, FAQ and HowTo reality, voice | references/68 section 3, `/ofa-aeo` |
| cited by ChatGPT, Claude, Perplexity, Gemini; crawler policy per bot; llms.txt; AI visibility check | references/68 sections 4 and 6, `templates/ai-visibility-prompts.md`, `/ofa-geo` |
| Google AI Overviews and AI Mode, snippet controls, Search Console limits | references/68 section 5, `/ofa-aio` |
| branch audit before push (Clean, Minor, Blocking), project-wide deep dives | `audit`, `scripts/audit_branch.py`, references/67, `/ofa-audit`, `/ofa-audit deep` |
| plan to finish: worktree, task-by-task review, finish branch (PR, merge, keep, discard) | references/67-dev-workflow-map.md, `git-workflow`, `spec-runner`, `/ofa-finish` |
| grill modes (new idea, change, pre-launch, business), decision log for AG2 | `grill-me`, `templates/decision-log.md`, `/ofa-grill` |
| rtk token compressor (pinned, consent for its hook, token_saver fallback) | `scripts/companions.py` (status, rtk-hook on or off), references/56 |
| which AI coding tools OFA supports, tiers, per-tool install | references/69-tool-adapters.md, `scripts/adapters.py` |
| keep OFA current, stale facts, package drift, new release | references/61-self-update.md, `self-update`, `scripts/self_update.py`, `/ofa-update` |
| token economy, compress logs/JSON/traces, auto-wire caveman/ponytail/adhd/headroom | references/56-token-economy.md, `scripts/token_saver.py`, `/ofa-squeeze` |
| pick the right model per subtask, save tokens | references/25-model-routing.md, `model-router`, `scripts/model_pick.py` |
| live research, last 30 days, Reddit + HN + YT + X + TikTok + news | references/26-live-research.md, `/ofa-live` |
| AI-looking UI, "clean this up", generic slop | references/27-anti-slop-audit.md, `unslop`, `/ofa-unslop` |
| brand DESIGN.md, design system file | references/28-design-md.md |
| findings gate, security triage, bug bounty style | references/29-seven-question-gate.md |
| durable project memory, decisions, handoffs | references/30-memory-vault.md, `scripts/memory.py`, `/ofa-memory` |
| plan persistence, resume from last session | `scripts/plan_canvas.py`, SessionStart hook |
| adversarial plan review, high-impact plans | references/31-gan-plan.md, `plan-generator`, `plan-critic`, `plan-evaluator`, `/ofa-gan` |
| multi-model consensus, high-stakes decisions | references/32-council.md, `council`, `scripts/council.py`, `/ofa-council` |
| build error from compile, lint, type-check, test | `build-error-resolver`, `scripts/stack_detect.py` |
| per-language standards | `rules/<lang>.md` (common + python, go, rust, typescript, react, next, django, sql) |
| release launch asset, social copy, video brief | `brag`, `/ofa-brag` |
| ledger search, progressive recall | `scripts/ledger_search.py` |
| narrow focus, load only the topic | `/ofa-only <topic>` |
| diagrams, UML (class, object, component, sequence, activity, use case, state, deployment, package, timing, composite, communication, interaction overview, profile), C4, ERD, DFD, BPMN, flowchart, Gantt, journey, mindmap, sitemap | references/33-diagrams.md, `diagram-maker`, `/ofa-diagram` |
| run small work on small models in Claude Code (`/advisor` is deprecated, off 2027-01-05): one strong main model, Haiku subagents for search, maps and receipts | references/35-advisor-setup.md |
| professional docs (BRD, PRD, SRS, HLD, LLD, ADR, RFC, Runbook, Postmortem, API spec, release notes, onboarding) | references/34-professional-docs.md, `docs-master`, `/ofa-doc` |
| GSAP, Lenis, React Bits, web 3D | `lenisap-bits` |
| motion-graphics video, static creatives | `motion-master`, `creative-studio` |
| project-type presets, stack notes | references/11, references/12 |
| which specialist, flow, contracts | references/13, 14, 15 and `scripts/route.py` |
| missing capability | references/10-registry-and-gap-fill.md |
| ledger, learning, templates | references/08, templates/ |
| scan the AI setup itself: CLAUDE.md, AGENTS.md, skills, agents, hooks, MCP servers, permissions, plain-text secrets | `scripts/agent_scan.py`, `/ofa-agent-scan` |
| installed files: list, repair, uninstall with backup, core or full agent profile, which command fits a task | `scripts/ofa_manage.py`, `/ofa-manage` |
| remember my corrections across sessions, ranked recall | `scripts/session_learn.py`, `/ofa-lessons`, SessionStart and Stop hooks |
| agents talk to each other: ask, answer, hand off, block, decide | `scripts/agent_bus.py`, `/ofa-bus`, references/14 OF-10 |
| triage GitHub issues, reproduce reported bugs | `/ofa-issue`, `scripts/integrations/github.py`, `tdd-loop` |
| idiomatic review per language | `language-reviewer`, `rules/<lang>.md`, `scripts/rules_pick.py` |

## Slash commands (optional, install once)

Install with `python3 scripts/install_commands.py` (user-level) or add `--project` for repo-local. Each command enters the named mode and runs with the operating loop.

- `/ofa-plan <goal>` - INTAKE → REFINE → BRAIN → RESEARCH → AG1 → AG2 (stop here)
- `/ofa-build <scope>` - BUILD stage, requires approved plan
- `/ofa-audit <target>` - AUDIT mode, read-only gap report
- `/ofa-harden <target>` - HARDEN mode, security-master lead
- `/ofa-incident <alert>` - INCIDENT mode, CONTAIN → PRESERVE → ROTATE first
- `/ofa-verify <target>` - run every release gate G1-G14, evidence-only
- `/ofa-ship <version>` - verify then deliver with evidence
- `/ofa-legal <scope>` - LEGAL mode, actionable regional advice
- `/ofa-dsa <problem-or-path>` - pick structure and algorithm, write complexity line, flag smells
- `/ofa-ledger [search|add|review] [args]` - read, append, or search the mistake ledgers
- `/ofa-map [path]` - run `archify` and `understand-anything`; diagram plus knowledge graph in `.ofa/maps/`
- `/ofa-adhd`, `/ofa-caveman`, `/ofa-ponytail`, `/ofa-combo`, `/ofa-impeccable` - switch output style for the session (reference 24). All styles are bundled; no separate download.
- `/ofa-go <idea>` - anyone, any language: refine the idea, confirm, run the whole pipeline (reference 60)
- `/ofa-hack <idea>` - hackathon mode, timeboxed to the event length
- `/ofa-swarm [url]` - 200-persona test swarm, report, auto-fix S1/S2 (reference 57)
- `/ofa-speed [command|path]` - profile, record the original, rewrite, gate on identical answers plus a measured speed-up (reference 65)
- `/ofa-brain [sync|ask|note|prefer]` - project brain (reference 58)
- `/ofa-agent-scan [path]` - scan the agent setup for secrets, injected instructions, open permissions, risky hooks and unpinned MCP servers
- `/ofa-manage [list|repair|profile|consult|uninstall]` - manage the installed suite
- `/ofa-lessons [list|add|promote|forget]` - lessons learned from your corrections, recalled at session start
- `/ofa-bus [board|inbox|ask|reply|post|resolve]` - the team channel agents use to talk to each other
- `/ofa-issue [numbers|label]` - triage GitHub issues: verdict, evidence, failing test for bugs, draft reply; posts only on a yes
- `/ofa-slop [path]` - deterministic slop and duplicate-code scan, fixed by slop-guard (reference 59)
- `/ofa-seo-gap <yours> <competitors>` - keyword and competitor gap
- `/ofa-seo [url|path]` - full search visibility pass, gates G6a to G6d (reference 68)
- `/ofa-aeo [url|path]` - answer engines and snippets (gate G6c)
- `/ofa-geo [url|path]` - generative engines: citations, entities, crawler policy, AI visibility baseline (gate G6d)
- `/ofa-aio [url|path]` - Google AI Overviews and AI Mode (gate G6d)
- `/ofa-audit [branch|deep]` - branch audit before push (Clean, Minor, Blocking) or project-wide deep dives
- `/ofa-finish [branch]` - verify, then PR, merge, keep or discard, then clean up the worktree
- `/ofa-update` - self-update check and verified patch loop (reference 61)
- `/ofa-squeeze <file|detect|plan>` - compress tool output, detect installed token savers (reference 56)
- `/ofa-grill <plan>` - relentless interview until every decision is settled (agent grill-me)
- `/ofa-spec <spec>` - implement a spec ticket by ticket on one integration branch (spec-writer, ticket-slicer, spec-runner)
- `/ofa-tdd <feature>` - red to green, one test at a time through public interfaces (tdd-loop)
- `/ofa-debug <bug>` - feedback loop first, then reproduce, hypothesise, fix with a regression test (debug-loop)
- `/ofa-review [since]` - two-axis review: standards and spec, side by side (two-pass-review)
- `/ofa-doubt <decision>` - fresh-context adversarial review of one decision, max 3 cycles (doubt-reviewer)
- `/ofa-only <topic>` - narrow load, only the references and agents a topic needs
- `/ofa-live <topic>` - last-30-days research, cited brief
- `/ofa-unslop <path>` - audit a UI for AI aesthetics; fix in ten ordered passes
- `/ofa-brag <scope>` - launch brief (story + video brief + social copy per channel)
- `/ofa-memory <init|handoff|search|read|doctor>` - durable Memory Vault
- `/ofa-gan <scope>` - adversarial plan triad (generator, critic, evaluator)
- `/ofa-council <question>` - multi-model consensus on high-stakes decisions
- `/ofa-legal-jury <target>` - 10-jurisdiction legal review with heat-map and contradictions
- `/ofa-security-jury <target>` - 8-persona security jury, ship bar >= 8.0, S1 findings block
- `/ofa-product-jury <target>` - 6 PM archetypes on specs/PRDs with segment-fit heat map
- `/ofa-code-jury <target>` - 6 dev personas on PR diff, line findings + commit sequence
- `/ofa-launch-jury <target>` - 6 GTM personas on launch assets with launch-day risk register
- `/ofa-pricing-jury <target>` - 6 pricing strategists on pricing pages with conversion blockers
- `/ofa-ux-jury <url> <task>` - 6 user types on UI flow with friction log and abandon likelihood
- `/ofa-qa-jury <live-url>` - 6 fake customers driving Playwright on LIVE URL for real bugs
- `/ofa-reverse <url>` - point at a public site; stack + infra + data-model + hero patterns
- `/ofa-library <task|id|category>` - search the 414-playbook library and load only the best one or two (`scripts/library.py`)
- `/ofa-rules [task|files]` - load the matching language rules and review the diff as a native (`scripts/rules_pick.py`, language-reviewer)
- `/ofa-api <endpoint|path>` - contract-first API design or review, RFC 9457 errors, idempotency, pagination (api-contract)
- `/ofa-ci [repo|run]` - CI/CD gates, pinned actions, least privilege, previews, rollback; fix a red run at the root (ci-pipeline)
- `/ofa-fix-build [command]` - first real error, classify, smallest root-cause patch, re-run until green (build-error-resolver)
- `/ofa-mobile <app|feature>` - native, Flutter, React Native or Expo; device matrix, MASVS, store review (mobile-master)
- `/ofa-ai <feature>` - prompt, RAG, tools or fine-tune; eval set first, guardrails, cost cap, fallback (ai-engineering-master)
- `/ofa-git <task>` - atomic why-commits, refactor split from feature, worktrees, release tags (git-workflow)
- `/ofa-slice <change>` - thin vertical slices, each green and committed, unfinished work behind a flag (slice-builder)
- `/ofa-deprecate <thing>` - replacement first, migration guide, expand and contract, removal at zero usage (deprecation-planner)
- `/ofa-deepen [path]` - shallow modules redesigned behind smaller interfaces at clean seams (deep-modules)
- `/ofa-context [task|audit]` - lean context: fix the rules file, load the minimum, compact at clean boundaries (context-curator)
- `/ofa-prelaunch [path]` - pre-launch audit of your own app: four-step security audit, then privacy, consumer-law and lawsuit-risk check; read-only until each fix is approved
- `/ofa-handoff [save|load]` - live session handoff: `.ofa/handoff.md` kept current after every turn with no model tokens; paste-ready summary for chats without hooks
- `/ofa-model <subtasks>` - XL, L, M or S per subtask and the model id per provider (model-router, `scripts/model_pick.py`)
- `/ofa-store <store|checkout|market>` - tax-correct minor-unit pricing, safe checkout, oversell-proof stock (ecommerce-master)
- `/ofa-hardware <device|bom|firmware>` - MCU, schematic and PCB checks, verified BOM, signed OTA, bring-up (hardware-master)
- `/ofa-creative <creative>` - posts, carousels, thumbnails, banners, OG images at verified sizes and safe zones (creative-studio)
- `/ofa-ground <feature|code>` - code that follows the official docs for the exact versions in the lockfile, with citations (source-verifier)
- `/ofa-responsive [paths|url]` - 280px phone to 2560px ultra-wide: static scans plus a real-browser sweep (`responsive_lint.py`, `ultrawide_lint.py`, `viewport_audit.py`)
- `/ofa-specify <idea> [--from-chat]` - gated spec before code, or a spec from this conversation (spec-writer, spec-synth)
- `/ofa-browser <url> <problem>` - reproduce and fix in a real browser with console, network and DOM evidence (devtools-check)
- `/ofa-bench` - OFA self-measurement numbers table
- `/ofa-redteam` - self-attack OFA's pending output before ship
- `/ofa-mcp` - start OFA as MCP server for other clients
- `/ofa-remember <init|refresh|read|export>` - project memory
- `/ofa-figma <html>` - export HTML to Figma JSON with handoff notes
- `/ofa-streams` - weekly HN / GitHub / Awwwards / Product Hunt digest
- `/ofa-changelog [--since tag]` - commits to keep-a-changelog entry
- `/ofa-watchdog` - post-ship error / latency / cost nudges
- `/ofa-radar` - weekly diff of 5 competitor pages
- `/ofa-legal-alerts` - watch public legal registers and auto-PR
- `/ofa-runbook <alert>` - generate on-call runbook per S1 alert
- `/ofa-scaffold <image>` - screenshot to HTML / Tailwind / React
- `/ofa-start <idea>` - cold-start a new project, intake + brief-diff + plan in one chain
- `/ofa-doctor` - honest health check on the install
- `/ofa-rollback --last [--dry-run]` - undo file changes made in a session
- `/ofa-export` - export the current session as a sanitized tarball
- `/ofa-cost <scope>` - estimate cloud spend before deploy
- `/ofa-migration <file>` - safety review on a pending database migration
- `/ofa-diagram <question>` - draw the right diagram (14 UML + C4 + ERD + DFD + BPMN + flowchart + Gantt + journey + mindmap)
- `/ofa-doc <type> <scope>` - write a professional document from a template (BRD, PRD, SRS, HLD, LLD, ADR, RFC, Runbook, Postmortem, API, Release, Onboarding)
- `/ofa-learn [suggest|show|update|reset]` - adaptive profile; reads `.ofa/receipts.jsonl` and surfaces top three usage-based nudges every session start
- `/ofa-gh <subcommand>` - native GitHub via the user's `gh` CLI (PR list, PR view, issue list, issue open, comment, CI status)
- `/ofa-slack <subcommand>` - native Slack via Incoming Webhook (`post` for plain, `ship` for header plus body)
- `/ofa-linear <subcommand>` - native Linear via GraphQL (list, create, comment)
- `/ofa-notion <subcommand>` - native Notion via REST (create a page, append a block)
- `/ofa-offline` - set `OFA_OFFLINE=1` for the session; every public network call refuses with a clear message
- `/ofa-visual <path-or-url>` - capture a PNG screenshot into the current receipt via headless chromium

## Offline mode (air-gapped, agent: offline-mode)

`export OFA_OFFLINE=1` makes every stage refuse any public network call. What stays on: plan, build, audit, harden, verify, ship (minus posts), dsa, ledger, map, memory, gan, council, redteam, unslop, brag, diagram, doc, migration, cost, rollback, doctor, export; every jury that reads a local artifact; visual receipts on a local file or on localhost. What refuses: research-streams, competitor-radar, legal-change-alerts, every integrations/*.py, reverse-engineer on a remote URL, qa-jury on a remote URL. Every receipt stamps `offline: true` so the audit trail stays honest.

## Visual receipts (agent: visual-receipts)

Every stage that renders a page finishes with one or two PNG screenshots in `.ofa/receipts/<session>/` via `scripts/receipts_visual.py`. Headless chromium at `/opt/pw-browsers/chromium` in the cloud env, or the local chromium on the PATH. Full-page desktop 1280x2400 plus iPhone 13 on landing pages; desktop only on admin views. External URLs are blocked by `OFA_OFFLINE=1`; local files and localhost always work.

## Native integrations

Four scripts under `scripts/integrations/` call GitHub, Slack, Linear, and Notion so OFA can read and write issues, PRs, messages, and docs without a browser round trip. Keys never touch OFA: `gh auth login` for GitHub, `SLACK_WEBHOOK_URL`, `LINEAR_API_KEY`, `NOTION_API_KEY` for the rest. Every write supports dry-run; every stage that could post externally stamps the attempt and outcome into the receipt.

## Hooks (optional, install once)

Install with `python3 scripts/install_hooks.py` (user-level, `--project` for repo-local). Profiles: `standard` (default), `minimal`, `off`. Shipped hooks:

- **SessionStart**: resume banner from `.ofa/brief.md` if present.
- **PreToolUse Bash**: destructive-command guard (`rm -rf`, force push to protected, `DROP TABLE`, `curl | sh`, fork bomb, raw-device `dd`, `mkfs`, `chmod 777 /`). Exit 2 blocks. Disable per-session with `OFA_GUARD_ALLOW=1`.
- **PreToolUse Bash|Edit|Write|MultiEdit**: strategic-compact nudge every ~50 tool calls.
- **PostToolUse Edit|Write|MultiEdit**: text-hygiene lint on `.md`/`.txt`.
- **Stop**: session-end receipt to `.ofa/receipts/<date>.md`.

Uninstall: `python3 scripts/install_hooks.py --uninstall`.
