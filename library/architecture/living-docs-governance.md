---
name: living-docs-governance
description: Keeps technical docs in sync with code by generating them from sources, checking staleness in CI and assigning owners; use when docs keep drifting.
category: architecture
triggers: [living documentation, docs as code, stale docs, docs drift, generated docs, docs in ci, keep docs updated]
agents: [docs-master, ci-pipeline, changelog-auto]
---
# Keep documentation living

Docs that describe the code are either generated from it or checked against it on every change, so readers can trust what they read.

## When to use
- API references, config lists or architecture pages no longer match the code.
- New joiners follow setup docs that fail.
- Docs live in a wiki that nobody updates after releases.
- You want docs updated in the same pull request as the code.

## Steps
1. Classify docs by how they can stay true:
   - Generated: API reference from OpenAPI or code comments, CLI help, config reference from a schema, DB schema diagrams.
   - Tested: tutorials and setup guides whose commands run in CI.
   - Owned prose: architecture overviews, ADRs, runbooks.
2. Move docs into the repository next to the code (`docs/` plus module READMEs). Render with your static site tool of choice from the same branch.
3. Generate references in CI from the source of truth: OpenAPI to HTML, JSON Schema to a config table, `--help` output to a CLI page. Commit the generator, not hand edits.
4. Fail CI when generated docs are out of date: regenerate in the pipeline and run `git diff --exit-code -- docs/generated`.
5. Make examples executable: snippets in docs are extracted and run as tests (doctest in Python, example tests in Go, or a script that runs fenced shell blocks in a container).
6. Check links on every build with a link checker (for example `lychee` or your site generator's built-in checker).
7. Add a pull request template item: "Docs updated or not needed because ...". Reviewers check it.
8. Give every prose page front matter with `owner` and `last_reviewed`. A scheduled job lists pages older than a set age (for example 180 days) and opens tickets to their owners.
9. Delete or archive pages that no longer apply instead of leaving them with a warning banner.

## Checks (done when)
- API, config and CLI references are generated in CI from source files.
- CI fails when generated docs differ from the committed version.
- Setup and tutorial commands run in CI at least weekly.
- Link checking passes with zero broken internal links.
- Every prose page has an owner and a review date, and stale pages produce tickets.

## Pitfalls
- Hand-editing generated files: changes are lost on the next build. Edit the source instead.
- Generating everything, including design rationale: prose explaining why still needs a human owner.
- Doc tests that hit live services: run them against local or containerised dependencies.
- Staleness alerts to a shared channel nobody owns: route them to page owners.
- Keeping obsolete pages "for history": archive them out of the main navigation.
