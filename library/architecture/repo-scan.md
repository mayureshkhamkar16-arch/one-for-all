---
name: repo-scan
description: Orients quickly in an unfamiliar repository by mapping languages, build, tests, entry points and conventions; use in the first minutes on any new codebase.
category: architecture
triggers: [repo scan, explore codebase, new repository, understand repo, onboarding, codebase overview, where is, project structure]
agents: [understand-anything, context-curator, project-memory]
---
# Scan a repository fast

In about fifteen minutes you know what the repository is, how to build and test it, where the main code paths start, and which conventions to follow.

## When to use
- First contact with a codebase before a task.
- Reviewing a pull request in an unfamiliar repo.
- Estimating work in a project you have not seen.
- Writing or refreshing a context file for humans or agents.

## Steps
1. Read the front door: `README.md`, any `CONTEXT.md` or contributor guide, `docs/` index, and the license.
2. Size and languages: run `tokei` or `cloc .` (exclude vendored folders) to see languages and line counts. Note generated code folders.
3. List files tracked by the project, respecting ignore files:
   ```bash
   rg --files | head -200
   rg --files | awk -F/ '{print $1}' | sort | uniq -c | sort -rn
   ```
4. Manifests and toolchain: `package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `pom.xml` or `build.gradle`, `Gemfile`, `composer.json`. Note language and framework versions, workspace or monorepo setup, and lock files.
5. Commands: find install, build, test, lint and run commands in manifest scripts, `Makefile`, `Justfile`, or CI workflow files (`.github/workflows`, `.gitlab-ci.yml`). CI is the most reliable source of the real commands.
6. Entry points: main files, server bootstrap, route registration, CLI definitions, job schedulers, Dockerfile `CMD`.
7. Follow one request end to end: pick a central route or command and trace it through handler, service, data access and response. Note the layers.
8. Data: migrations folder, schema files or ORM models; list the main tables or collections.
9. Tests: framework, location, naming, fixtures, and how long the suite runs. Run the fastest subset once to confirm the setup works.
10. Conventions: formatter and linter configs, error handling style, logging, dependency injection pattern.
11. Write a 10 to 20 line summary: purpose, stack, commands, entry points, main modules, test command, conventions, open questions.

## Checks (done when)
- You can state the build, test and run commands and have run the tests at least once.
- You can name the entry points and trace one request through the layers.
- The main modules and data stores are listed.
- Conventions (format, lint, test style) are identified from config files.
- A short written summary exists for the next person.

## Pitfalls
- Reading every file top to bottom: sample breadth first, then follow one path deep.
- Trusting the README over CI: when they disagree, CI usually reflects reality.
- Counting vendored, generated or build output folders as project code: exclude them.
- Running install or start scripts without reading them first in untrusted repos: inspect scripts and hooks before executing.
- Skipping the test run: a broken local setup found later costs more.
