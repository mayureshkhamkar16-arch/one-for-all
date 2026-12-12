---
name: coding-standards
description: Establishes enforceable coding standards with a formatter, linter rules, naming and structure conventions, applied automatically in editors, hooks and CI.
category: quality
triggers: [coding standards, style guide, linting rules, formatter setup, naming conventions, code conventions, prettier eslint, ruff setup]
agents: [language-reviewer, slop-guard, ci-pipeline]
---
# Coding standards

The team has a short written standard, most of it enforced by tools so humans never argue about formatting, and the rest checked in review with clear examples.

## When to use
- Starting a new repository or merging teams with different habits.
- Reviews keep getting stuck on style and naming debates.
- Agent-generated code drifts from the existing style.
- Adding a new language to an existing codebase.

## Steps
1. Pick one formatter per language and accept its defaults: Prettier (JS, TS, CSS, Markdown), Black or `ruff format` (Python), `gofmt` (Go), `rustfmt` (Rust). Formatting is not up for debate after this.
2. Pick a linter with a recommended preset, then add only rules that prevent real bugs: ESLint with `typescript-eslint` recommended-type-checked, Ruff with a chosen rule set, `go vet` plus staticcheck, Clippy.
3. Add an `.editorconfig` for indentation, line endings (LF) and final newline across editors.
4. Turn on strict typing where the language allows: `"strict": true` in `tsconfig.json`, mypy or pyright in strict mode for new code.
5. Write a one-page standard covering only what tools cannot check:
   - Naming: intention-revealing names, verbs for functions, no unexplained abbreviations, booleans as `is`, `has`, `can`.
   - Structure: one responsibility per module, functions that fit on one screen, early returns over deep nesting.
   - Errors: how to raise, wrap and log (link to the error-handling standard).
   - Comments: explain why, not what. No commented-out code.
   - Tests: location, naming, what must be tested.
   - Dependencies: when a new one is allowed and who approves.
6. Show a good and bad example for each rule. Examples teach faster than rules.
7. Enforce automatically in three places: editor format on save, a pre-commit hook (husky, lefthook or pre-commit) on staged files, and CI as the final gate with `--max-warnings 0` or equivalent.
8. Apply the formatter to the whole repo in one dedicated commit, and add that commit hash to `.git-blame-ignore-revs`.
9. Review the standard twice a year. Remove rules nobody enforces.

## Checks (done when)
- Formatter and linter configs are committed, and CI fails on any violation.
- Pre-commit hook runs in under a few seconds on staged files.
- The written standard fits on about one page and has examples.
- The repo-wide format commit is listed in `.git-blame-ignore-revs`.
- New pull requests have no style-only review comments.

## Pitfalls
- Huge custom rule sets that nobody understands. Start from a preset and justify each addition.
- Standards that are written but not enforced. If a tool can check it, make the tool check it.
- Mixing the repo-wide reformat with logic changes. It hides real changes in review.
- Rules that conflict between formatter and linter. Disable stylistic lint rules the formatter owns.
- Applying new strict rules to all legacy code at once. Use per-path overrides and ratchet.
