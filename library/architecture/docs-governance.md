---
name: docs-governance
description: Defines the structure, ownership, review and retirement policy for a documentation set; use when docs are scattered, duplicated or untrusted.
category: architecture
triggers: [docs governance, documentation policy, docs structure, doc ownership, information architecture, docs review, retire docs, living documentation, docs as code, stale docs, docs drift, generated docs, docs in ci, keep docs updated]
agents: [docs-master, context-curator, project-memory, ci-pipeline, changelog-auto]
---
# Govern a documentation set

A small, enforced policy that says where each kind of doc lives, who owns it, how it is reviewed and when it is retired, so people find one trustworthy answer.

## When to use
- The same topic is documented in several places with different answers.
- Nobody knows where to put a new document.
- Readers ignore docs because many are outdated.
- An audit or customer asks for controlled, versioned documentation.

## Steps
1. Inventory existing docs: location, title, last change date, apparent owner, monthly views if available. A spreadsheet is enough.
2. Define doc types and their home, for example:
   - Tutorials and how-to guides: `docs/guides/`.
   - Reference (API, config, CLI): `docs/reference/`, generated.
   - Explanation and architecture: `docs/architecture/` plus ADRs in `docs/adr/`.
   - Runbooks: `docs/runbooks/`, linked from alerts.
   - Team process: the team wiki, not the product repo.
3. Write a one-page policy (`docs/POLICY.md`): types, locations, naming rules, required front matter (`title`, `owner`, `status`, `last_reviewed`), and the review cycle per type.
4. Set owners by team, not person. Every page has exactly one owning team.
5. Review rules: docs change in pull requests; runbooks and security docs need owner approval; typo fixes may merge with any reviewer.
6. Lifecycle states: `draft`, `current`, `deprecated` (with a pointer to the replacement), `archived` (out of navigation, kept for audit if required).
7. Merge duplicates: pick the best page as canonical, move unique content into it, replace the others with a redirect or a link.
8. Style basics: plain language, task-first titles ("Rotate the API key"), one topic per page, dates in ISO 8601.
9. Measure: count of pages without owners, pages past review date, broken links, search queries with no result. Report monthly.
10. Generate what can be generated (API reference from OpenAPI, config reference from a schema, CLI help) in CI, commit the generator rather than hand edits, and fail CI when they drift: regenerate, then `git diff --exit-code -- docs/generated`.
11. Make examples executable: run doc snippets as tests (doctest in Python, example tests in Go, or a script that runs fenced shell blocks in a container), and check links on every build (for example `lychee`).
12. Add a pull request template line: "Docs updated or not needed because ..."; a scheduled job opens tickets to owners for pages past their review date.

## Checks (done when)
- A written policy exists and is linked from the docs home page.
- Every current page has an owner, status and review date in front matter.
- No two current pages cover the same topic.
- Deprecated pages point to their replacement.
- A monthly report of unowned and overdue pages is produced.
- Generated references come from source in CI, and CI fails when they differ from the committed version.

## Pitfalls
- A policy so heavy nobody follows it: keep it to one page and automate checks.
- Archiving by deleting files that audits require: move to an archive area instead when retention applies.
- Person-level ownership that vanishes with staff changes: use teams.
- Mixing internal process notes into public product docs: separate audiences and locations.
- Migrating every old page before launch: migrate the top-viewed pages first and archive the long tail.
- Hand-editing generated files: the next build overwrites them; edit the source instead.
