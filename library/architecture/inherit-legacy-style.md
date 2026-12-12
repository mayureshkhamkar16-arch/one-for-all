---
name: inherit-legacy-style
description: Matches the existing conventions, patterns and idioms of a legacy codebase when changing it; use so new code reads like the surrounding code.
category: architecture
triggers: [legacy code, match existing style, follow conventions, codebase conventions, consistent code, existing patterns, older codebase]
agents: [language-reviewer, understand-anything, code-review-jury]
---
# Inherit the style of a legacy codebase

Changes to an existing system follow its established naming, structure, error handling and tooling, so the diff is small, reviewable and does not create a second competing style.

## When to use
- Editing or extending code you did not write.
- Adding a feature to an older framework version or an unusual in-house architecture.
- A reviewer says your change "does not look like the rest of the code".
- Several contributors or AI agents are producing inconsistent code in one repo.

## Steps
1. Read the config that encodes style: `.editorconfig`, linter and formatter configs (`.eslintrc*`, `.prettierrc*`, `pyproject.toml`, `.rubocop.yml`, `checkstyle.xml`), `CONTRIBUTING.md`, and any architecture notes.
2. Find the nearest sibling: the most similar existing feature (another endpoint, job or screen). Copy its file layout, naming and test style rather than inventing new ones.
3. Record the conventions you observe in a short checklist before writing code:
   - Naming: file names, classes, functions, tests, database columns.
   - Error handling: exceptions vs result values, error types, logging format.
   - Data access: ORM vs raw SQL, where queries live.
   - Dependency wiring: constructor injection, globals, service registry.
   - Test framework, fixture style and folder layout.
4. Reuse existing helpers and utilities (search with `rg` for the concept before writing a new one). Prefer extending a house helper over adding a dependency.
5. Stay within the installed versions of the language and libraries; do not use newer syntax or APIs the build does not support.
6. Run the project's own formatter and linter on changed files only, so you do not create a whole-file reformat diff.
7. Keep the diff focused: no drive-by renames, reorders or reformatting of untouched code. If cleanup is worth doing, propose it as a separate change.
8. When the existing pattern is actually harmful (for example SQL built by string concatenation), do not copy it: fix it in your change and note why in the review description.
9. If you introduce a better pattern on purpose, document it (a short ADR or a note in `CONTRIBUTING.md`) and migrate at least the code you touched.

## Checks (done when)
- The change passes the existing linter, formatter and type checker with no config changes.
- New files mirror the layout and naming of their nearest sibling.
- No new dependency duplicates an existing helper or library in the repo.
- The diff contains no unrelated formatting or renames.
- Any deliberate deviation is explained in the PR description or an ADR.

## Pitfalls
- Modernising style inside a bug fix: the reviewer cannot see the real change. Separate them.
- Copying insecure or broken patterns for consistency: consistency never outranks security or correctness.
- Running a formatter on whole files with different settings: check the formatter version and config first.
- Assuming the newest file shows the convention: check what most of the code does.
- Introducing a second way to do the same thing (two HTTP clients, two loggers) without migrating.
