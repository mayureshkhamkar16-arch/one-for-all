---
name: codebase-onboarding
description: Gets a developer or agent from fresh clone to a running app, passing tests and a first merged change, while fixing the setup gaps found on the way.
category: quality
triggers: [onboarding, new to codebase, set up project, first day, getting started, local setup, run the project, first pr]
agents: [understand-anything, project-memory, docs-master]
---
# Codebase onboarding

Within a day a newcomer can build, run and test the project locally, knows the main flows and conventions, and has shipped one small change, and the setup docs are better than before.

## When to use
- A new developer, contractor or agent joins the project.
- You are picking up an unfamiliar repository.
- Setup instructions are known to be stale.
- Measuring how long it takes a newcomer to become productive.

## Steps
1. Read in this order: `README`, `CONTRIBUTING`, CI workflow files, `package.json` or `pyproject.toml` or `go.mod`, `docker-compose.yml`, `.env.example`. CI files show the commands that actually work.
2. Match tool versions exactly: check `.nvmrc`, `.tool-versions`, `.python-version`, `rust-toolchain.toml`, `engines` field. Install those versions.
3. Create local config from `.env.example`. Ask for non-production credentials through the proper channel; never copy production secrets locally.
4. Start dependencies (database, cache, queues), usually `docker compose up -d`, then run migrations and seed data with the project's own scripts.
5. Build, run the test suite, and start the app. Record every step that failed or needed undocumented knowledge, with the fix.
6. Click through the main user flows locally. Then read the code for one of them from entry point to database.
7. Learn the conventions from recent merged pull requests: branch naming, commit style, test layout, review expectations, how migrations are written.
8. Find the map of people: `git shortlog -sn --since=1.year` and a CODEOWNERS file show who to ask about each area.
9. Ship a first small change: a docs fix from step 5, a tiny bug, or a test. Go through the full flow: branch, test, PR, review, merge, deploy.
10. Fix the setup docs with what you learned, in the same or a follow-up PR. Add a one-command setup script if steps were many.

## Checks (done when)
- Fresh clone to passing tests and running app works by following the docs alone.
- Every undocumented step found was added to the docs or automated.
- The newcomer can explain one core flow and point to its main files.
- One change has gone through review and been merged.
- Time from clone to first green test run is recorded for future comparison.

## Pitfalls
- Using a different runtime version than CI and chasing phantom errors. Match versions first.
- Asking for production access to "see real data". Use seeds or anonymized dumps.
- Silently working around setup problems. Each workaround is a doc fix the next person needs.
- Reading the whole codebase before running anything. Run first, then read along a real flow.
- Starting with a large first task. A small merged change teaches the whole delivery path faster.
