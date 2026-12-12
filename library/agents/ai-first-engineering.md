---
name: ai-first-engineering
description: Prepares a codebase and team process so agents work well: fast checks, clear docs, scripted setup, rules and review policy; use when adopting agents team-wide.
category: agents
triggers: [ai first team, agent friendly codebase, adopt coding agents, ai engineering process, prepare repo for agents, team ai workflow]
agents: [ai-engineering-master, docs-master, ci-pipeline]
---
# Make a Team and Codebase AI-First

A repository an agent can set up, build, test and navigate on its own, plus team rules for what agents may do and how their work is reviewed.

## When to use
- A team is rolling out coding agents beyond a few individuals.
- Agents waste turns figuring out how to build or test the project.
- Quality of agent work varies widely between team members.
- Leadership wants agent adoption with clear safety and review rules.

## Steps
1. One-command setup and checks: scripts or task-runner targets for install, build, test, lint and format (for example `make setup`, `make test`). Document them at the top of the README and the agent rules file.
2. Make checks fast: a unit test subset that runs in under a minute, plus targeted test commands per package. Slow feedback makes agents and people skip it.
3. Write a short agent rules file at the repo root: project layout, commands, conventions not enforced by tools, forbidden actions (for example editing generated files or applied migrations).
4. Improve navigability: consistent naming, one module per concept, and brief README files in large directories describing purpose and entry points.
5. Encode rules in tools: formatter, linter, type checks and pre-commit hooks catch what prose cannot guarantee.
6. Set a permission policy: which tools and commands agents may run without approval, which need approval (installs, network, deletes), and which are forbidden (production credentials, force pushes).
7. Set a review policy: agent changes go through the same pull request review as human ones, with the author accountable for the change.
8. Keep secrets out of reach: no long-lived production credentials in developer environments agents use; use placeholders and secret managers.
9. Measure adoption honestly: cycle time, review time, defect rate and rework, compared before and after, not just lines generated.

## Checks (done when)
- A fresh clone can be set up and tested with documented single commands.
- A fast test subset runs in under about a minute.
- An agent rules file exists, is short, and is current.
- Permission and review policies are written and applied in tool config.
- Before and after metrics are tracked.

## Pitfalls
- Adopting agents on a repo with no tests: nothing catches their mistakes. Add tests first in risky areas.
- Long, stale rules files: agents follow outdated instructions. Review with each tooling change.
- Granting broad permissions for convenience: one bad command can hit real data.
- Measuring output volume: more code is not more value.
