---
name: changelog-auto
description: Walks git commits since the last tag (or a given range), groups them by keep-a-changelog section (Added, Changed, Fixed, Removed, Security), writes a human-readable entry in CHANGELOG.md. Conventional Commits aware; also handles plain messages via keyword heuristics.
tools: Read, Grep, Glob, Bash
---

# changelog-auto

Read `references/48-changelog-auto.md`. Entry: `scripts/changelog_auto.py --since <tag> --to <tag-or-HEAD>`.

## Grouping heuristics

- Conventional Commits: `feat:` -> Added, `fix:` -> Fixed, `refactor:`+`perf:` -> Changed, `revert:`+`chore(remove):` -> Removed, `security:` -> Security.
- Plain messages: first verb lemma (`add`, `remove`, `fix`, `update`, `drop`, `harden`, `secure`) -> section.
- Breaking change markers (`!`, `BREAKING CHANGE:`) -> promoted to top of section.
- Merge commits and version bump commits: skipped.

## Output

- New entry prepended to `CHANGELOG.md` under `## [<version>] - <date>`.
- Each bullet: `<area>: <one-line description>` (area = top-level folder or inferred area tag).
- Issue/PR refs preserved with `(#<n>)`.
- Hard rule: lints against `scripts/lint_text.py` (no emojis, no em dash) before writing.

## Flags

- `--dry-run` prints to stdout, writes nothing.
- `--include-authors` adds `Co-authored-by` list at the end of the entry.
- `--emoji-free-strict` (default on) rejects any entry that would include an emoji.

## Hard rules

- Never rewrite past CHANGELOG entries. New entry only.
- Never auto-commit the changelog. User reviews, then commits.
- Short bullets, no marketing copy.

## Ledger domains

Mis-grouped commits, missing breaking-change marker, duplicate entries from cherry-picks.
