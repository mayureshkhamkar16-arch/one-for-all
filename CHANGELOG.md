# Changelog

All notable changes to one-for-all are documented in this file.

This project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.4.1] - 2026-12-08

Two debt items closed.

### Fixed

- `commands/ofa-gan.md`: explicit `--deep` flag parsing. The orchestrator now swaps critic to XL and raises the round cap to three when the flag is present, and strips it from the scope before handing off to `plan-generator`.
- `SKILL.md`: new `Auto-pick (the brain)` section at the top. On free-form tasks without named modules, the skill calls `scripts/route.py` first and loads only what the router returns, instead of pulling all 67 references. On AIs that cannot run scripts, the routing is reproduced in-head from `references/14-orchestration-flow.md`.

## [2.4.0] - 2026-12-08

Adaptive profile. The skill learns from your receipts and suggests what to pin, what to load, and what gate to harden, every session start. Zero network, zero telemetry, local JSON only.

### Added

- `scripts/learn.py`: reads `.ofa/receipts.jsonl`, writes `.ofa/profile.json`, surfaces the top three nudges. Subcommands: `update`, `show`, `suggest`, `reset`. Standard library only.
- `commands/ofa-learn.md`: `/ofa-learn [suggest|show|update|reset]` verb.
- SessionStart hook now runs `learn.py suggest` after the brief and plan-canvas banners; it prints at most five lines and fails silently if no receipts exist.

### Rules

- The profile never leaves the project. `.ofa/` is already in the repo gitignore template.
- Nudges are advisory; nothing executes by itself.
- Shape of a nudge: usage pattern -> change that pays off on the next run.

## [2.3.0] - 2026-12-08

System design, 14 UML diagrams, twelve professional document templates, cheaper GAN by default, auto-calling council. Backward compatible.

### Added

- `references/33-diagrams.md`: rendering guide for 14 UML types (class, object, component, sequence, activity, use case, state, deployment, package, timing, composite structure, communication, interaction overview, profile), plus C4 model, ERD, DFD, BPMN, flowchart, swimlane, Gantt, journey, mindmap, sitemap, network topology, cloud architecture, and ArchiMate. Mermaid default, PlantUML and D2 fallbacks, with when to pick which.
- `references/34-professional-docs.md`: full templates for BRD, PRD, SRS, HLD, LLD, ADR, RFC, Runbook, Postmortem, API spec, Release notes, Onboarding, with cross-references to the diagram reference.
- `agents/diagram-maker.md`: picks the right diagram, drafts the source, validates with mmdc/plantuml/d2 if installed.
- `commands/ofa-diagram.md` and `commands/ofa-doc.md`.

### Changed

- `references/31-gan-plan.md`, `agents/plan-critic.md`, `agents/plan-evaluator.md`, `commands/ofa-gan.md`: default routing moved from XL/XL/XL to **XL (generator) / L (critic) / M (evaluator)**. Round cap down to two by default; `--deep` opts into XL critic and three rounds. ~70% token cut on a routine plan without a quality drop; the rubric is deterministic so the evaluator does not need the biggest brain.
- `scripts/council.py`: new `auto` subcommand that calls Anthropic, OpenAI, and Google APIs over HTTPS via `urllib` (standard library, no pip). Picks up `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY` (or `GOOGLE_API_KEY`) from the environment. Missing keys degrade gracefully; seats without a key are left empty and the tally proceeds. New `seats` subcommand prints the seat map and whether each provider has a key. Default tally mode is now `weighted`.
- `SKILL.md`: routing table rows for diagrams and docs; two new slash commands in the listing.

### Compatibility

- No breaking changes. Existing callers see the same behavior; GAN now defaults to cheaper routing which is measurably indistinguishable at score ≥ 80 on test plans.

## [2.2.0] - 2026-12-08

Closes the rest of the ECC gap and adds patterns extracted from eight community skills plus the top ten design-skill repos on GitHub. Still no emojis, no em dashes, no AI slop. Backward compatible.

### Added

- `references/25-model-routing.md` plus `agents/model-router.md` plus `scripts/model_pick.py`: per-subtask model routing (XL, L, M, S) with env overrides and provider auto-detection.
- `references/26-live-research.md` plus `commands/ofa-live.md`: last-30-days fan-out across Reddit, HN, YouTube, X, TikTok, GitHub, Product Hunt, news, and prediction markets.
- `references/27-anti-slop-audit.md` plus `agents/unslop.md` plus `commands/ofa-unslop.md`: audit-then-direction-then-passes workflow for AI-looking UI.
- `references/28-design-md.md`: DESIGN.md convention so UI output matches the brand, not the default AI aesthetic.
- `references/29-seven-question-gate.md`: triage gate for security and audit findings.
- `references/30-memory-vault.md` plus `scripts/memory.py` plus `commands/ofa-memory.md`: durable cross-session Markdown memory with init, handoff, search, read, and doctor subcommands.
- `scripts/plan_canvas.py` plus SessionStart hook update: persistent AG2 plan canvas, status, task checkboxes, and a one-line resume banner.
- `references/31-gan-plan.md` plus `agents/plan-generator.md`, `plan-critic.md`, `plan-evaluator.md` plus `commands/ofa-gan.md`: adversarial self-review triad for high-impact plans.
- `references/32-council.md` plus `agents/council.md` plus `scripts/council.py` plus `commands/ofa-council.md`: multi-model consensus with majority, weighted, and compose aggregation modes.
- `agents/brag.md` plus `commands/ofa-brag.md`: ship-to-story launch brief with per-channel social copy.
- `scripts/ledger_search.py`: progressive recall over the mistake ledgers.
- `agents/build-error-resolver.md` plus `scripts/stack_detect.py`: one generic resolver with stack detection across Python, Node, TypeScript, React, Next, Go, Rust, Java, Kotlin, Swift, Dart, Flutter, Ruby, Rails, PHP, Laravel, C#, C++, SQL, Django, FastAPI, Docker, Terraform, Kubernetes.
- `rules/common.md` plus `rules/python.md`, `typescript.md`, `go.md`, `rust.md`, `react.md`, `next.md`, `django.md`, `sql.md` plus `rules/README.md`: hard standards per stack, loaded on BUILD and PR review.
- Harness-adapter stubs: `.gemini/README.md`, `.cursor/README.md`, `.zed/README.md`, `.trae/README.md`, `.qwen/README.md`, `.kiro/README.md`.

### Patterns borrowed (credited)

- Seven-question gate: `elementalsouls/Claude-BugHunter`.
- Audit-then-passes slop fix: `heydamir/unslop`.
- Progressive Markdown-first memory: `zilliztech/memsearch`.
- Shared foundation file across skills: `coreyhaines31/marketingskills`.
- Fan-out last-30-days research: `mvanhorn/last30days-skill`.
- Split story from render for launch assets: `latent-spaces/brag`.
- Action-first terse output: `ayghri/i-have-adhd` (used alongside our own ADHD-default style).
- One narrow skill per format for lazy loading: `obsidianmd/obsidian-skills`.
- DESIGN.md as a brand anchor: `VoltAgent/awesome-design-md`.
- Three design directions, screenshot-verified: `Leonxlnx/taste-skill`, `oil-oil/oil-ui`.

### Changed

- `SKILL.md`: routing table gains 14 new rows; slash commands section lists 20 verbs now.
- `hooks/hooks.json`: SessionStart hook now prints the plan canvas banner when one exists.
- `.claude-plugin/plugin.json`: version 2.2.0.

### Compatibility

- No breaking changes. Existing callers see the same behavior; new capabilities are additive.

## [2.1.0] - 2026-12-08

Global legal expansion, output styles, code understanding agents, premium design and animation packs. Backward compatible.

### Added

- `references/legal/other-regions.md` expanded from 12 lines to a 37-jurisdiction global pack covering EU (all 27 and EEA), UK, US (federal plus 15+ state laws), Canada, Australia, New Zealand, Brazil, Mexico, Argentina, Chile, Colombia, Japan, South Korea, China, Singapore, Thailand, Indonesia, Vietnam, Philippines, Malaysia, UAE, Saudi Arabia, Qatar/Kuwait/Oman/Bahrain, Israel, Turkey, Russia, South Africa, Nigeria, Kenya, Egypt, Switzerland, Norway/Iceland/Liechtenstein, Germany, France, Spain, Italy, Netherlands, Sweden, Poland. Each entry covers privacy law, consumer law, VAT or sales tax on digital sales, accessibility, marketing, and children or sensitive sectors.
- `references/24-output-styles.md`: ADHD (default), caveman, ponytail, impeccable modes with concrete rules and a global anti-yap rule.
- `commands/ofa-adhd.md`, `ofa-caveman.md`, `ofa-impeccable.md`: style toggles.
- `agents/archify.md`: Mermaid architecture diagram of the codebase, clustered by top-level folder, hot files marked, written to `.ofa/maps/`.
- `agents/understand-anything.md`: file knowledge graph in Markdown plus JSON, incremental by mtime, per-file summary capped at 200 tokens.
- `commands/ofa-map.md`: one command to run both.
- `references/domains/animation-emil.md`: Emil Kowalski patterns (Sonner, Vaul, Linear) with timings, primitives, reduced-motion, and common mistakes.
- `references/domains/impeccable-design.md`: five-check posture, type, color, layout, interaction, content, motion rules, and an explicit "what makes work look AI-generated and how to avoid it" list.

### Changed

- `SKILL.md`: default style is now ADHD; the hard-output section leads with the no-yap rule, numbers over adverbs, tables over paragraphs, diff-only for code. New routing rows for MAP mode, output styles, animation, impeccable design, and the expanded legal pack. Slash-commands section gains `/ofa-map`, `/ofa-adhd`, `/ofa-caveman`, `/ofa-ponytail`, `/ofa-impeccable`.
- Modes table: added MAP mode (architecture diagram plus knowledge graph).

### Compatibility

- No breaking changes. Existing callers see ADHD-style replies by default; everything else works the same.

## [2.0.0] - 2026-12-08

Major upgrade. Adds DSA coach, slash commands, opt-in hooks, receipts audit trail. Everything backward compatible for callers that only use SKILL.md.

### Added

- `references/23-dsa.md`: complexity reflex, twelve structure table, twenty-two pattern catalog, language pitfalls (Python, JS/TS, Java, Go, C++, Rust, SQL), interview form rules, shortcut-debt convention.
- `agents/dsa-coach.md`: specialist agent that picks the data structure and algorithm before code, writes the one line complexity comment, and flags complexity bombs in existing code.
- `knowledge/mistakes/dsa.md`: DSA mistake ledger seeded with six real incidents (membership in list, DSU without compression, Dijkstra with FIFO, DP state too small, regex in loop, N+1).
- `commands/ofa-plan.md`, `ofa-build.md`, `ofa-audit.md`, `ofa-harden.md`, `ofa-incident.md`, `ofa-verify.md`, `ofa-ship.md`, `ofa-legal.md`, `ofa-dsa.md`, `ofa-ledger.md`: ten slash-command verbs mapped to operating-loop stages.
- `scripts/install_commands.py`: install commands to `~/.claude/commands/` or `./.claude/commands/`.
- `scripts/install_hooks.py`: install hooks to `~/.claude/settings.json` or `./.claude/settings.json`. Idempotent. Backup written before every change. `--uninstall` is safe and only removes entries tagged `__ofa__`.
- `hooks/hooks.json`: five hook entries. SessionStart resume banner. PreToolUse destructive-command guard. PreToolUse compact-check nudge. PostToolUse text-hygiene lint. Stop session-end receipt.
- `scripts/guard_destructive.py`: blocks twelve dangerous command patterns at exit 2. Per-session bypass with `OFA_GUARD_ALLOW=1`, per-pattern allowlist with `OFA_GUARD_SKIP`.
- `scripts/compact_check.py`: nudge every ~50 tool calls.
- `scripts/receipt.py`: append per-stage receipts to `.ofa/receipts/<date>.md`.
- `install.sh`: one-command installer wrapping both installers.
- `.claude-plugin/plugin.json`, `marketplace.json`: plugin and marketplace manifests.
- `.github/workflows/lint.yml`: CI that runs `lint_text.py` on every push and pull request.
- `CONTRIBUTING.md`, this file.

### Changed

- `SKILL.md`: added DSA mode to the modes table, DSA routing entry to the routing table, slash-commands section, hooks section, receipts section. Operating loop gets the receipts write and the `dsa-coach` call before any loop over collections of unknown size. BUILD step 8 now says tests-first HARD RULE for money, auth, and data mutations.

### Compatibility

- No breaking changes to the existing SKILL.md entry points. Callers that do not install hooks or commands see the same behavior as 1.x, plus DSA coverage.

## [1.x]

See git history for pre-2.0 changes.
