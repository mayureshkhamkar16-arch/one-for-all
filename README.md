# one-for-all

A thin orchestrator skill for any software or hardware project, plus deep field skills. It refines the request, researches, plans, hands each field to exactly one specialist skill, runs release gates, a jury and a customer panel across devices from 230px to 5120px, ships, and learns. Works with Claude Code, Codex, Gemini CLI and GitHub Copilot.

One field, one skill. The hub holds no field knowledge; it routes.

## Why this exists
Most "do everything" agent packs are broad but thin: hundreds of skills, of which only a fraction ever trigger, and a large startup cost. one-for-all optimises for the opposite: deterministic routing that always lands, deep and verified field content, honest output, and a tiny startup footprint.

## Scorecard (run `python3 scripts/quality_bench.py`)
- Routing: primary recall 1.0, full recall 1.0 over 46 prompts (incl. Hinglish and multi-field).
- Startup description cost: about 1.9K tokens for the full suite.
- 21 language rule packs, 16 field agents, 4 runtime hooks, 8 CI workflows.
- 354 hub tests (433 across the suite); text hygiene clean (no em/en dashes, no emoji).

## Install
```bash
# npm (wraps the Python tools; needs python3 and node >= 18)
npx one-for-all-suite plan core
npx one-for-all-suite apply core --project .

# or as a Claude Code / Codex / Gemini / Copilot skill: unzip the .skill package into your skills folder
```
Profiles: `minimal` (router + prompt refinement), `core` (everyday full-stack), `full` (adds video, QA, DevOps, e-commerce).

## What is inside
| Field | Skill |
|---|---|
| Prompt refinement (runs first) | `prompt-forge` |
| Design, motion, 3D, creative | `design-master` |
| Architecture, backend, data | `architecture-master` |
| Security, LLM security, incident | `security-master` |
| SEO and growth | `seo-playbook` |
| Legal and compliance (India + all-country) | `legal-master` |
| Docs, diagrams, academic | `docs-master` |
| Data structures and algorithms | `dsa-master` |
| Video | `motion-director` |
| QA, performance, accessibility | `qa-perf-a11y-master` |
| DevOps and deployment | `devops-master` |
| E-commerce | `ecommerce-master` |
| Mobile, AI engineering, hardware | bundled agents |

Field skills ship as separate `.skill` packages you install alongside the hub.

## Tooling
- `scripts/ofa.py` - install CLI: plan, apply, doctor, repair, uninstall, audit, selftest.
- `hooks/` - runtime hooks: block secrets and destructive commands, enforce release gates before deploy, log cost/context, save a session record.
- `rules/` - per-language coding rules loaded on demand (`scripts/rules_pick.py`).
- `knowledge/instincts.md` - always-on reflexes, auto-mined from the mistake ledgers (`scripts/instincts.py`).
- `gold/routing-corpus.json` + `scripts/route_eval.py` - routing eval with hard thresholds.
- `gold/llm-eval/` - output-quality eval set the jury scores during a run (offline, no key).
- `action.yml` - reusable GitHub Action that runs every gate on a PR.

## Develop
```bash
python3 scripts/lint_text.py .
python3 scripts/route_eval.py
python3 scripts/ofa.py selftest
python3 scripts/quality_bench.py
python3 -m unittest discover -s gold/tests
```
See CONTRIBUTING.md, ROADMAP.md and SECURITY.md. Licensed under MIT.
