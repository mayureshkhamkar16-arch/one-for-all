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
4. **Collect** reports in the schema of OF-03. Run `python3 scripts/merge_reports.py reports/*.json` → consolidated findings, conflicts, blockers, gate table, and `python3 scripts/agent_bus.py board --gate` → open blockers, questions and handoffs from the team channel (OF-10). A blocker (severity S1/S2 not waived, or an open channel blocker) stops the stage; an open question is answered before the next wave starts.
5. **Gates** (G1 - G12 in SKILL.md) are checked from the merged report + re-run by `qa-perf-a11y-master`/`security-master` at HARDEN. Failed gate → targeted fix by the owning agent → re-gate (max 3 loops, then escalate to the user with the decision needed).
6. **Final**: single delivery message (SKILL.md "Delivery format"): what, where, how to run, gates passed (with evidence), deferred/risky, legal flags, skill-patches pending, next step. Ledger updated.

## OF-02 Context packet (given to every agent; agents do not re-ask the user)
```json
{"request":"", "mode":"", "stage":"", "market":"auto", "locale":["en"], "stack":{"fe":"","be":"","db":"","host":""},
 "audience":{"devices":"mobile-first; phones to 4K, iOS, Android, Windows, macOS, Linux; low-end devices included","age":""},
 "brand":{"assets":[],"direction":""}, "constraints":{"deadline":"","budget":"","must_use":[],"must_avoid":[]},
 "repo":{"path":"","owned_files":[],"read_only_files":[]}, "prior_reports":[], "contracts":["references/15-universal-contracts.md"],
 "freshness":{"today":"YYYY-MM-DD"}, "profile":"contents of profile/profile.local.md if present",
 "budget":{"model_class":"S|M|L|XL (references/25)","may_spawn":false,"max_fix_loops":3}}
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
| design-master | tokens, theme CSS, layout/components markup & styles |
| lenisap-bits / motion-master (web) | animation modules (`src/motion/**`), scroll setup; motion-master also video projects |
| creative-studio | creative assets/specs (outside app source) |
| backend-data-master | `src/server|api|lib|db/**`, migrations, queue workers |
| ecommerce-master | cart/checkout/payment/order modules (calls backend contracts), catalogue data |
| security-master | security config (headers, CSP, rate-limit policy files), reviews; patches via PR-style suggestions to owners unless HARDEN/INCIDENT |
| devops-master | CI/CD, Dockerfile, infra, env templates, monitoring |
| qa-perf-a11y-master | `tests/**`, `qa/**`, budgets; reports a11y/perf defects to owners |
| seo-playbook | metadata, sitemap/robots, schema, redirects (via owners for templates) |
| docs-master | `docs/**` |
| legal-compliance | policy/legal pages content, consent text |
| prompt-forge | prompt/system-prompt files |
Overlap → the owner edits; others send `needs`. Same-file collisions are resolved by running owners in different waves.

## OF-05 Stage content (what runs when)
| Stage | Agents (typical) | Output |
|---|---|---|
| intake | orchestrator | context packet, risk list, assumption list |
| discover | security (threat model), legal, docs (PRD/ERD/law register), research | requirements, threat model, compliance list |
| design | design, lenisap-bits/motion, creative | tokens, components, motion spec w/ reduced-motion + device tiers |
| build | backend, ecommerce, prompt-forge | working code, APIs, DB, payments, tests-first for money/auth |
| harden | qa-perf-a11y, security (gate), seo, legal (gate) | test results, a11y/perf/device matrix, vuln fixes, SEO/legal checks |
| ship | devops | CI/CD, env, deploy, rollback proof, monitoring |
| launch | docs (launch checklist), seo (GSC/sitemaps), qa (prod smoke), orchestrator ledger | go/no-go + runbook |

## OF-06 Modes
- **BUILD / UPGRADE / AUDIT / GUIDE / RESEARCH**: as in SKILL.md.
- **HARDEN** ("protect my site from hackers", "secure this", rate limiting): security leads → backend (authz, validation, rate limits) → qa (security regression + device/a11y/perf non-regression) → devops (WAF, headers, backups, alerts). Output includes a residual-risk list.
- **INCIDENT** (site hacked/defaced/malware/credential leak): `security-master` runs **alone first**: isolate (maintenance mode/WAF block), preserve evidence (copy logs/files read-only before cleaning), identify entry point, rotate **all** secrets (DB, admin, API, deploy keys, salts), restore from clean backup or rebuild, patch root cause, scan for persistence (cron, `.htaccess`, backdoors, rogue admin users), then devops redeploys, legal-compliance checks reporting duties (CERT-In 6-hour rule - verify current text via UC-03), qa re-verifies. Never delete evidence first.

## OF-07 Failure handling
Agent timeout/partial → re-run once with narrower scope; still partial → mark `partial`, list gaps in final. Missing skill → router fallback file, say so. Conflicting agents → UC-06 priority, log decision. Tool unavailable (e.g. no browser) → mark gate "not executed", never "pass".

## OF-08 How agents are executed
Claude Code: Agent tool (`subagent_type: general-purpose`), prompt built from `agents/<id>.md` + packet; run one wave's agents in the same turn so they run concurrently; use `isolation: "worktree"` for code-writing agents in the same wave when file ownership overlaps (the worktree branches from the default branch, not the session's HEAD, so commit first). Spend and spawn rules: OF-11. Environments without sub-agents: run the same agent specs **sequentially in the main context** (same stages, same reports) - flow is identical, only parallelism is lost. Agent files also carry Claude Code subagent frontmatter (name/description/tools) so they can be copied to `.claude/agents/`.

## OF-09 Update loop (future-proofing)
Before a stage that depends on volatile facts, each agent runs the UC-03 freshness gate for its domain. Verified differences become `skill_patches` in its report; the orchestrator lists them in the final message and (with user approval) proposes the skill update, then the UC-05 test gate runs on the updated suite.

## OF-10 Team channel (agents talk to each other)
Agents in one wave run in parallel and cannot see each other's context, so they message through `scripts/agent_bus.py` (a shared log in `.ofa/bus/`, same behavior in every AI tool).
- Every agent starts with `agent_bus.py inbox <id>` and posts what others need: `decision` (to all, binding for the stage), `handoff` (to the next owner, with the file and what is left), `finding` and `blocker` (with severity), `question` and `answer`.
- An agent that depends on another's call uses `agent_bus.py ask` instead of guessing; with no answer before its timeout it keeps working on the independent part and records the open question in its report.
- File ownership (OF-04) still holds: an agent asks the owner to change a file it does not own; it never edits it.
- The orchestrator reads `agent_bus.py board` between waves: it answers or routes open questions, passes handoffs into the next wave's context packet (`prior_reports` plus the thread), and treats an open blocker like an open S1 or S2 finding.
- Native messaging (Claude Code agent teams, Codex threads) is used for live talk when present; decisions, handoffs and blockers still go to the bus, because the gate and the next session read it.
- Sequential fallback (one model plays every role): the same bus carries each role's decisions and questions to the next role, so the hand-offs are explicit instead of implied.


## OF-11 Agent power words (how agents, sub-agents and models spend effort)
Each word is a rule with a limit and a proof, not a label. The orchestrator applies them; every agent obeys the ones that touch its work. Support per tool and the full prompt lines: the `prompt-forge` skill, reference 14 (bundled summary: `references/domains/prompt-forge.md`).

| Word | Rule in one-for-all | Limit | Proof |
|---|---|---|---|
| Orchestrator | the `orchestrator` agent splits, assigns, merges and writes one final answer | one final message | merged report (`merge_reports.py`) |
| Factory | the staged pipeline (`pipeline.py`); a stage cannot advance on a failed gate | 9 stages, 14 gates | `pipeline.py done` |
| Spawn | a sub-agent only for an independent part of 3 or more files, or a read-heavy search; give it goal, context packet (OF-02), owned files, limit and stop condition | small edits stay in the main context | its report in `reports/` |
| Swarm | one wave = parallel agents with disjoint files (OF-04) | at most 5 agents a wave unless the user raises it | no two agents own one file |
| Sub-agent roles | each agent returns the OF-03 report schema | one owner per file | JSON report per agent |
| Work tree | code writers that run in the same wave get their own worktree and branch; merge one at a time after tests pass | read-only agents never get one | tests green before each merge |
| Model routing | reference 25 classes: XL on the strong main model, M and S on small models (Claude Code: 5 agents pinned to `model: haiku`, reference 35) | never downgrade an XL step | class recorded in the receipt |
| Advisor | hard calls (approach choice, a repeating error, "done?") go to the strong main model or the `council`; Claude Code `/advisor` is deprecated (reference 35) | at most 3 consults a stage | decision on the bus |
| Token efficiency | context packet only, `token_saver.py` for big output, diffs not whole files (reference 56) | never skip a check to save tokens | gates still run |
| Self-healing | on a failed check: root cause, fix, re-run | max 3 loops, then ask (SKILL.md "When something fails") | the check passes |
| Compaction | state lives on disk: `.ofa/handoff.md` (rewritten every turn), `.ofa/decisions.md`, the bus; the PreCompact hook saves it | resume from files, not memory | handoff file is current |
| Evals | `route_eval.py`, `test-swarm`, the unit suite, prompt test cases | a fixed case list per change | pass rate in the report |
| RSI (recursive self-improvement) | `self-update` and `session_learn.py` propose skill changes | applied only on a branch, after the suite passes and the user approves | `check_suite.py` green |

The orchestrator sets `budget` in each context packet (OF-02): `model_class` from reference 25, `may_spawn` true only for an agent whose part splits into independent large pieces, `max_fix_loops` 3. Agents read it from the packet; the user never has to name a word.

Where a tool has no sub-agents, the same rules run in sequence in the main context (OF-08): roles become phases, worktrees become "one writer at a time", model routing becomes context budgeting.
