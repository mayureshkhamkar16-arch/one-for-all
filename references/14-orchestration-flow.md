# 14: Orchestration flow: one entry, many master agents, one final answer
as_of 2026-10-24. The user attaches/calls only `one-for-all`. It plans with `scripts/route.py`, dispatches one **agent per specialist skill** (`agents/<skill>.md`), merges their reports, runs the gates, and delivers once. No jumbling: fixed stages, fixed report schema, file ownership, one merge point.

## OF-01 Pipeline
```
INTAKE  → ROUTE → [DISCOVER] → [DESIGN] → [BUILD] → [HARDEN] → [SHIP] → [LAUNCH] → FINAL
 (me)     route.py   stage = sync point; agents inside a wave run in parallel; merge before next stage
```
1. **Intake** (orchestrator): goal, market (resolve per references/20; unknown means global baseline), audience devices, stack/host, deadline, assets, references. ≤3 questions, else assume + state. Load owner profile, ledger.
2. **Route**: `python3 scripts/route.py "<request>" --stack php|next|wp|static [--installed ...] --explain`. Output: mode (BUILD/AUDIT/UPGRADE/HARDEN/INCIDENT/GUIDE/RESEARCH), stages, waves, why-each-specialist, fallbacks for missing skills. The router is deterministic and unit-tested; the orchestrator may **add** specialists if the plan misses a need, never silently remove `security-master`/`qa-perf-a11y-master` on build/audit/upgrade/harden work.
3. **Dispatch** each wave: one agent per specialist via the Agent tool (general-purpose subagent). Prompt = contents of `agents/<id>.md` + the **context packet** (OF-02) + the stage goal + prior stage reports. Parallel agents in one wave must have **disjoint file ownership** (OF-04). Dependencies (`after`) run in later waves.
4. **Collect** reports in the schema of OF-03. Run `python3 scripts/merge_reports.py reports/*.json` → consolidated findings, conflicts, blockers, gate table. A blocker (severity S1/S2 not waived) stops the stage.
5. **Gates** (G1 - G12 in SKILL.md) are checked from the merged report + re-run by `qa-perf-a11y-master`/`security-master` at HARDEN. Failed gate → targeted fix by the owning agent → re-gate (max 3 loops, then escalate to the user with the decision needed).
6. **Final**: single delivery message (SKILL.md "Delivery format"): what, where, how to run, gates passed (with evidence), deferred/risky, legal flags, skill-patches pending, next step. Ledger updated.

## OF-02 Context packet (given to every agent; agents do not re-ask the user)
```json
{"request":"", "mode":"", "stage":"", "market":"auto", "locale":["en"], "stack":{"fe":"","be":"","db":"","host":""},
 "audience":{"devices":"mobile-first; phones to 4K, iOS, Android, Windows, macOS, Linux; low-end devices included","age":""},
 "brand":{"assets":[],"direction":""}, "constraints":{"deadline":"","budget":"","must_use":[],"must_avoid":[]},
 "repo":{"path":"","owned_files":[],"read_only_files":[]}, "prior_reports":[], "contracts":["references/15-universal-contracts.md"],
 "freshness":{"today":"YYYY-MM-DD"}, "profile":"contents of profile/profile.local.md if present"}
```

## OF-03 Agent report schema (JSON; one file per agent: `reports/<stage>-<agent>.json`)
```json
{"agent":"security-master","stage":"harden","status":"done|partial|blocked",
 "summary":"≤5 lines",
 "findings":[{"id":"SEC-001","severity":"S1|S2|S3|S4","title":"","evidence":"file:line or command output","fix":"","status":"open|fixed|waived","owner":"agent"}],
 "changes":[{"file":"","what":""}],
 "gates":{"G5":"pass|fail|n/a"}, "tests":{"run":["cmd"],"passed":0,"failed":0},
 "decisions":[""], "risks":[""], "needs":["from-agent: what"], "sources":[{"claim":"","url":"","as_of":"","tag":"VERIFIED|REPORTED|UNVERIFIED"}],
 "skill_patches":[{"skill":"","file":"","old":"","new":"","why":""}]}
```
`merge_reports.py` validates this shape, sorts by severity, flags: duplicate findings across agents, conflicting decisions on the same topic, gate failures, `needs` nobody satisfied, UNVERIFIED claims used as facts, and collected `skill_patches`.

## OF-04 File ownership (prevents clobbering)
| Agent | Owns |
|---|---|
| design-master | tokens, theme CSS, layout and component markup and styles; animation modules (`src/motion/**`) and scroll setup; creative assets and specs (outside app source) |
| motion-director | video projects and exports |
| architecture-master | `src/server|api|lib|db/**`, migrations, queue workers, `docs/ARCHITECTURE.md` |
| ecommerce-master | cart/checkout/payment/order modules (calls backend contracts), catalogue data |
| security-master | security config (headers, CSP, rate-limit policy files), reviews; patches via PR-style suggestions to owners unless HARDEN/INCIDENT |
| devops-master | CI/CD, Dockerfile, infra, env templates, monitoring |
| qa-perf-a11y-master | `tests/**`, `qa/**`, budgets; reports a11y/perf defects to owners |
| seo-playbook | metadata, sitemap/robots, schema, redirects (via owners for templates) |
| docs-master | `docs/**`, college documents (synopsis, report, UML) |
| dsa-master | algorithm files, test generators, complexity notes |
| legal-master | policy/legal pages content, consent text |
| prompt-forge | prompt/system-prompt files |
Overlap → the owner edits; others send `needs`. Same-file collisions are resolved by running owners in different waves.

## OF-05 Stage content (what runs when)
| Stage | Agents (typical) | Output |
|---|---|---|
| intake | orchestrator, prompt-forge (always) | refined brief `.ofa/brief.md`, context packet, risk list, assumption list |
| discover | security (threat model), legal, docs (PRD/ERD/law register), research | requirements, threat model, compliance list |
| design | design-master (ui, web-motion, web-3d, creative areas), architecture-master (decisions), motion-director (video) | tokens, components, motion spec with reduced-motion and device tiers, decision log |
| build | architecture-master (backend-data area), ecommerce, dsa-master, mobile, ai-engineering, hardware | working code, APIs, DB, payments, tests-first for money/auth |
| harden | qa-perf-a11y, security (gate), seo, legal (gate) | test results, a11y/perf/device matrix, vuln fixes, SEO/legal checks |
| ship | devops | CI/CD, env, deploy, rollback proof, monitoring |
| launch | docs (launch checklist), seo (GSC/sitemaps), qa (prod smoke), orchestrator ledger | go/no-go + runbook |

## OF-06 Modes
- **BUILD / UPGRADE / AUDIT / GUIDE / RESEARCH**: as in SKILL.md.
- **HARDEN** ("protect my site from attackers", "secure this", rate limiting): security leads → backend (authz, validation, rate limits) → qa (security regression + device/a11y/perf non-regression) → devops (WAF, headers, backups, alerts). Output includes a residual-risk list.
- **INCIDENT** (site hacked/defaced/malware/credential leak): `security-master` runs **alone first**: isolate (maintenance mode/WAF block), preserve evidence (copy logs/files read-only before cleaning), identify entry point, rotate **all** secrets (DB, admin, API, deploy keys, salts), restore from clean backup or rebuild, patch root cause, scan for persistence (cron, `.htaccess`, backdoors, rogue admin users), then devops redeploys, legal-master checks reporting duties (CERT-In 6-hour rule - verify current text via UC-03), qa re-verifies. Never delete evidence first.

## OF-07 Failure handling
Agent timeout/partial → re-run once with narrower scope; still partial → mark `partial`, list gaps in final. Missing skill → router fallback file, say so. Conflicting agents → UC-06 priority, log decision. Tool unavailable (e.g. no browser) → mark gate "not executed", never "pass".

## OF-08 How agents are executed
Claude Code: Agent tool (`subagent_type: general-purpose`), prompt built from `agents/<id>.md` + packet; run one wave's agents in the same turn so they run concurrently; use `isolation: "worktree"` for code-writing agents in the same wave when file ownership overlaps. Environments without sub-agents: run the same agent specs **sequentially in the main context** (same stages, same reports) - flow is identical, only parallelism is lost. Agent files also carry Claude Code subagent frontmatter (name/description/tools) so they can be copied to `.claude/agents/`.

## OF-09 Update loop (future-proofing)
Before a stage that depends on volatile facts, each agent runs the UC-03 freshness gate for its domain. Verified differences become `skill_patches` in its report; the orchestrator lists them in the final message and (with user approval) proposes the skill update, then the UC-05 test gate runs on the updated suite.
