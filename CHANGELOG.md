# Changelog

Format: keep-a-changelog. Dates are UTC.

## [2.2.0] - 2026-12-09
### Added
- Data-driven test suite: one test per routing prompt, language rule, agent, secret pattern, ledger domain and manifest skill.
- Community files: CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, issue and PR templates, roadmap.

## [2.1.0] - 2026-12-09
### Added
- npm CLI (`bin/cli.mjs`, `package.json`) and a reusable composite GitHub Action (`action.yml`).
- CI workflow set (lint, tests matrix, routing, exports, package, cli, action-selftest).
### Changed
- Gemini and Copilot harness exports are generated on demand to keep the shipped file count small.

## [2.0.0] - 2026-12-09
### Added
- Install manifests and `scripts/ofa.py` CLI (plan/apply/doctor/repair/uninstall/audit).
- Runtime hooks (secrets block, gate guard, cost/context log, session save).
- Per-language rules pack (21 languages) and `scripts/rules_pick.py`.
- Prompt-defense baseline in every agent.
- Continuous-learning instincts (`knowledge/instincts.md`, `scripts/instincts.py`).
- Routing eval with thresholds (`gold/routing-corpus.json`, `scripts/route_eval.py`).
- All-country legal packs in legal-master.
### Changed
- Removed duplicated digests and legacy skill copies.
