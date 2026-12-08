# rules/

Hard standards per language and stack. Every pack extends `rules/common.md`. A pack may tighten a common rule but never loosen it.

Loaded by the orchestrator on BUILD, by language-tagged reviewers, and by `code-reviewer` during pull-request review. The routing table in `SKILL.md` names which pack to load for which stack.

## Packs shipped

| Pack | Covers |
|---|---|
| `common.md` | Correctness, security, performance, git, testing, error handling, logging, dependencies, config, comments, accessibility, data, deploys |
| `python.md` | Version, style, idioms, async, errors, perf pitfalls, tests |
| `typescript.md` | Version, tools, typing, modules, null and promises, date, tests |
| `go.md` | Version, tools, style, errors, concurrency, dependencies, perf pitfalls, tests |
| `rust.md` | Version, style, memory, concurrency, dependencies, perf, tests |
| `react.md` | State, effects, components, rendering, styling, accessibility, tests |
| `next.md` | Server vs client, data, routing, images, fonts, SEO, deployment, tests |
| `django.md` | Project layout, models, migrations, querysets, views, admin, security, tests |
| `sql.md` | Style, design, migrations, queries, transactions, pitfalls, safety |

Add a pack when the stack ships. Keep it under ~120 lines; anything longer lives in a reference file under `references/domains/`.
