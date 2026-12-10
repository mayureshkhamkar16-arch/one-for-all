# one-for-all

**Type the idea. Get a tested, deployable product. Any language, any stack, any country.**

[![version](https://img.shields.io/badge/version-3.0.0-black)](CHANGELOG.md)
[![license](https://img.shields.io/badge/license-MIT-black)](LICENSE)
[![deps](https://img.shields.io/badge/dependencies-0-black)](#proof-not-promises)
[![tests](https://img.shields.io/badge/tests-125_passing-black)](gold/tests)
[![gates](https://img.shields.io/badge/suite_checks-366%2F366-black)](scripts/check_suite.py)
[![any-ai](https://img.shields.io/badge/runs_on-Claude_%7C_Codex_%7C_Gemini_%7C_Cursor_%7C_Zed_%7C_Qwen_%7C_Trae_%7C_Kiro-black)](#runs-on)

English | [Hindi](docs/i18n/README.hi.md) | [Español](docs/i18n/README.es.md) | [Português](docs/i18n/README.pt-BR.md) | [Français](docs/i18n/README.fr.md) | [Deutsch](docs/i18n/README.de.md) | [日本語](docs/i18n/README.ja.md) | [简体中文](docs/i18n/README.zh-CN.md) | [العربية](docs/i18n/README.ar.md)

one-for-all (OFA) is one skill that takes a project from a rough idea to a shipped product. It rewrites your prompt, researches, plans with diagrams, designs without the AI look, writes small reusable code, attacks its own output with 200 simulated users, fixes what breaks, and hands over docs. It runs on Markdown and the Python standard library. No installs, no telemetry.

Example session (numbers vary by project):

```
you: /ofa-go I need an app where friends split bills, paid by UPI
ofa: Stage 2/9 REFINE  (replies in your language, asks 5 questions with recommended answers)
     Refined prompt ready. Confirm? [yes]
     Stage 4/9 PLAN     architecture + ERD + sequence diagram, file map with owners
     Stage 6/9 BUILD    slop-guard after every write: 0 errors, 0 duplicated blocks
     Stage 7/9 VERIFY   swarm: 200 personas, score 58 -> 96, S1 0, S2 0, p95 140ms
     Stage 8/9 DELIVER  deploy steps, env vars, runbook, legal notes for IN
```

## Install (one line)

Inside Claude Code:

```
/plugin marketplace add mayureshkhamkar16-arch/one-for-all
/plugin install one-for-all@one-for-all
```

Mac or Linux terminal:

```bash
curl -sSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh | bash
```

Windows PowerShell:

```powershell
iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex
```

Then type `/ofa-go <your idea>`. That is the whole interface. No coding knowledge needed: write it broken, write it in Hindi, paste a voice-note transcript.

## The pipeline

Every capability sits in one gated pipeline (`scripts/pipeline.py`). A stage cannot be skipped by accident: `pipeline.py done` checks the gate and refuses to advance.

| # | Stage | What happens | Gate |
|---|---|---|---|
| 1 | Intake | any language, voice or video becomes text | |
| 2 | Refine | broken prompt becomes a precise brief; you confirm it | `.ofa/brief.md` |
| 3 | Research | competitors, live trends, keyword gap, legal pre-check | dated sources |
| 4 | Plan | architecture, data model, UML and C4, file map, plan attacked by a critic | `.ofa/plan.md` approved |
| 5 | Design | one direction, real font pair, palette, checked against the AI-tell list | `DESIGN.md` approved |
| 6 | Build | tests first for money, auth and data; reuse before writing; slop-guard after every write | zero slop errors |
| 7 | Verify | 14 release gates plus the 200-persona swarm, auto-fix loop | no open S1 or S2 |
| 8 | Deliver | deploy, env vars, runbook, handover docs, legal guidance | README and runbook |
| 9 | Learn | decisions and mistakes saved to the project brain | retro note |

## Whole pipeline or one pipe

Ask for a whole product ("build me a food delivery app", "complete SaaS", any hackathon) and OFA runs the full gated pipeline. Ask for one thing ("fix this bug", "write a privacy policy", "audit my SEO") and the router loads only that part and what it connects to:

```
$ python3 scripts/route.py "seo audit traffic drop sitemap"
SCOPE: PIECE  (load only the files below, nothing else)
LOAD: agents/seo-playbook.md, references/domains/seo-master.md, agents/security-master.md
```

The core `SKILL.md` is 175 lines; everything else loads on demand.

## What is new in 3.0

| Capability | Command | Engine |
|---|---|---|
| 200-persona test swarm: customers, accessibility users, mobile on 3G, RTL and CJK readers, QA testers, bug bounty hunters, pentesters, load bots, chaos agents. Security headers, exposed files, CORS, XSS, SQLi, SSTI, traversal, CRLF, open redirect, rate limits, load p50/p95/p99, perf, a11y, SEO, i18n, broken links. Scored report, fix queue, auto-fix, re-run. | `/ofa-swarm` | `scripts/swarm.py` |
| Deterministic slop gate for UI and code: AI-tell gradients, gradient headlines, eyebrow spam, shadow-card grids, hype copy, blocked zoom or paste, removed focus rings, `transition: all`, swallowed errors, hardcoded secrets, pass-through wrappers, commented-out code, and a copy-paste detector that forces reuse. | `/ofa-slop` | `scripts/slop_scan.py` |
| One project brain: an Obsidian-ready vault with a code import graph, every OFA store linked, and the preferences you state remembered across sessions. Layered so a session loads 30 lines, not your whole history. | `/ofa-brain` | `scripts/brain.py` |
| Token economy: tool output is squeezed before the model reads it (errors and security lines kept verbatim); deliverables are never compressed. Detects caveman, ponytail, i-have-adhd and headroom and falls back to bundled styles. | `/ofa-squeeze` | `scripts/token_saver.py` |
| Hackathon mode: the pipeline timeboxed to the event (48h default), demo path first, cheap models for grunt work, pitch at the end. | `/ofa-hack` | `scripts/pipeline.py` |
| Keyword and competitor gap from live pages: missing terms, heading topics, schema types, depth, seed keyword placement, FAQ for AI answers. | `/ofa-seo-gap` | `scripts/seo_gap.py` |
| Self-update: flags stale references by class age, package majors that moved, and new OFA releases; the agent verifies with dated sources before patching. | `/ofa-update` | `scripts/self_update.py` |
| Combined design layer: ideas from impeccable, taste-skill, frontend-design, Emil Kowalski's motion rules and the Vercel interface guidelines, rewritten into one pipeline with credit. | | `references/59-design-layer.md` |

Everything from 2.x stays: auto-router, 65 agents, 9 juries, GAN plan review, multi-model council, DSA coach, 14 UML types plus C4, ERD, DFD, BPMN, 12 professional document templates, legal guidance for 37+ jurisdictions, receipts audit trail, rollback, offline mode.

## Proof, not promises

Run these on your checkout. Every number below comes from them.

```bash
python3 -m unittest discover -s gold/tests   # 125 tests
python3 scripts/check_suite.py               # 366/366 consistency checks
python3 scripts/route_eval.py                # routing recall 1.0, wrong loads 0
python3 scripts/slop_scan.py scripts         # OFA scans itself: 0 errors
```

- The swarm test starts a deliberately vulnerable local server and must find the planted `.env`, reflected XSS, missing headers, version leak, unlabeled fields and missing rate limit, or CI fails.
- On its first run against OFA itself, the slop scanner found a real swallowed exception and a duplicated parser across two scripts. Both were fixed in this release.
- Zero dependencies: Markdown plus the Python standard library. The Node CLI (`npx one-for-all-suite`) is a thin shim over the same scripts.

## How it fits with other skills

OFA is the pipeline; other skills can plug into it. If you already use caveman, ponytail, i-have-adhd, headroom, impeccable or the official GSAP skills, OFA detects them and uses them. Without them, its bundled versions take over. Nothing requires a second install.

## Runs on

| AI runtime | How to load |
|---|---|
| Claude Code | plugin marketplace (above) or `./install.sh --project .` |
| Codex (OpenAI) | copy `dist/codex-agents/*.toml` into `.codex/agents/`; `AGENTS.md` tells Codex to delegate |
| Gemini CLI, Cursor, Zed, Trae, Qwen, Kiro | adapter folders with a README each |
| anything else | paste `SKILL.md` into the system prompt; the brain is plain Markdown |

## All commands

Start with `/ofa-go`. The rest are there when you want one stage on its own:

| Goal | Command |
|---|---|
| idea to product | `/ofa-go`, `/ofa-start`, `/ofa-hack` |
| plan and build | `/ofa-grill`, `/ofa-spec`, `/ofa-tdd`, `/ofa-debug`, `/ofa-review`, `/ofa-doubt`, `/ofa-plan`, `/ofa-build`, `/ofa-gan`, `/ofa-council`, `/ofa-diagram`, `/ofa-doc` |
| design | `/ofa-design-3`, `/ofa-slop`, `/ofa-unslop`, `/ofa-palette`, `/ofa-jury`, `/ofa-scaffold` |
| test and harden | `/ofa-swarm`, `/ofa-verify`, `/ofa-harden`, `/ofa-security-jury`, `/ofa-qa-jury`, `/ofa-redteam` |
| ship and run | `/ofa-ship`, `/ofa-runbook`, `/ofa-watchdog`, `/ofa-rollback`, `/ofa-incident` |
| growth and research | `/ofa-seo-gap`, `/ofa-live`, `/ofa-radar`, `/ofa-reverse`, `/ofa-streams` |
| legal | `/ofa-legal`, `/ofa-legal-jury`, `/ofa-legal-alerts` |
| memory and tokens | `/ofa-brain`, `/ofa-memory`, `/ofa-squeeze`, `/ofa-only`, `/ofa-update` |

Full list: `commands/`. Full behavior: `SKILL.md`.

## Safety

- Security testing runs only on your own app or a target you are authorized to test. The swarm refuses public hosts unless you pass `--i-own-this`.
- No secrets in code, logs, URLs or client bundles. Exposed secrets are reported by path and must be rotated, never printed.
- Legal output is guidance with risk, do, avoid and escalate-when items. It is not a lawyer's opinion.
- Destructive commands are blocked by a hook unless you opt in. No root execution unless `OFA_ALLOW_ROOT=1`.

Threat model: [SECURITY.md](SECURITY.md).

## Contributing

CI runs `scripts/lint_text.py` (no emojis, no em dashes), `scripts/check_suite.py`, the unit tests and the routing eval on every push. Agent specs live in `agents/*.md`; run `python3 scripts/export_agents.py` after editing. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License and credits

MIT. Built by [Mayuresh Khamkar](https://github.com/mayureshkhamkar16-arch). Ideas credited in `references/59-design-layer.md` and the [CHANGELOG](CHANGELOG.md): impeccable, taste-skill, frontend-design, emilkowalski/skills, vercel-labs/web-interface-guidelines, ui-ux-pro-max, caveman, ponytail, headroom, claude-mem, superpowers, trailofbits skills, Claude-BugHunter, obsidian-skills, last30days-skill. mattpocock/skills, addyosmani/agent-skills, andrej-karpathy-skills, rtk, rea, agent-reach, system-design-primer, the-book-of-secret-knowledge, public-apis, awesome-design-md. Copyleft and share-alike sources were used for ideas only, never text. MIT ports and their license texts: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
