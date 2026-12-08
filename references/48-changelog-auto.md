# 48: Auto-written changelog

Entry: `python3 scripts/changelog_auto.py --since <tag> --to <tag-or-HEAD>`. Agent: `agents/changelog-auto.md`. Output: a new entry prepended to `CHANGELOG.md`.

## Why

Keep-a-changelog is the right format; writing it by hand across 50 commits is tedious and error-prone. This script reads `git log`, groups commits by section, and drafts the entry. The human reviews and edits before commit; nothing is auto-committed.

## Grouping heuristics

### Conventional Commits (preferred)

| Commit prefix | Changelog section |
|---|---|
| `feat:` | Added |
| `fix:` | Fixed |
| `refactor:`, `perf:`, `style:` | Changed |
| `revert:`, `chore(remove):` | Removed |
| `security:` | Security |
| `docs:`, `test:`, `chore:`, `build:`, `ci:` | skipped in user-facing changelog |

### Plain messages (fallback)

The first verb lemma of the subject line routes the entry:

- `add`, `introduce`, `ship`, `launch` -> Added
- `fix`, `resolve`, `patch`, `correct` -> Fixed
- `update`, `refactor`, `improve`, `rewrite`, `tune`, `optimise`, `optimize` -> Changed
- `remove`, `drop`, `delete`, `retire` -> Removed
- `harden`, `secure`, `redact`, `rotate` -> Security

A commit whose first verb matches none of the above is listed under Changed with a `?` marker for the human to resolve.

## Breaking change promotion

A commit with `!` after the type (`feat!:`) or a body line starting `BREAKING CHANGE:` is promoted to the top of its section with the `BREAKING` prefix.

## Merge and version-bump filtering

- Merge commits (`Merge pull request #...`) are skipped.
- Version-bump commits (`chore: bump to vX.Y.Z`, `release: vX.Y.Z`) are skipped.
- Revert commits that revert a commit in the same range are skipped as a pair (neither original nor revert appears).

## Output shape

```
## [2.9.0] - 2026-12-08

<optional one-paragraph release summary; auto-drafted from the Added section>

### Added

- `agents/integrations.md`: GitHub, Slack, Linear, Notion wrappers (#124)
- `scripts/receipts_visual.py`: headless chromium screenshots (#127)

### Changed

- `scripts/route.py`: --stack accepts 29 ids (#125)

### Fixed

- `scripts/doctor.py`: recurse into scripts subdirs (#126)

### Security

- All four integrations exit 2 when OFA_OFFLINE=1 (#128)
```

## Flags

- `--since <tag>`: inclusive lower bound on the commit range. Default: the previous tag.
- `--to <tag-or-HEAD>`: upper bound. Default: HEAD.
- `--dry-run`: prints to stdout, writes nothing.
- `--include-authors`: appends a `Co-authored-by` list at the end of the entry.
- `--emoji-free-strict`: default on; rejects any entry whose draft contains an emoji; emits a warning and exits non-zero.

## Hard rules

- **Never rewrite past entries.** The script prepends; it never edits older `## [x.y.z]` blocks.
- **Never auto-commit.** The user reviews the diff, then commits.
- **Short bullets.** Each bullet is one sentence; no marketing copy ("blazing fast", "best-in-class").
- **Lint before write.** `scripts/lint_text.py` runs on the drafted entry; failure blocks the write.
- **Em dashes and en dashes rejected.** Replaced with plain hyphen plus space.

## PR and issue refs

Trailing `(#<n>)` on a commit subject is preserved in the bullet. GitHub's changelog renderer auto-links these when the file is served from the repo.

## Co-author aggregation

With `--include-authors`, every `Co-authored-by:` trailer in the commit range is collected, deduplicated, and listed under a single `Co-authored-by:` block at the end of the entry. OFA's own attribution (`Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>`) is listed first when present.

## Honesty rules

- A commit whose intent is unclear gets a `?` marker rather than a guess.
- The release summary paragraph is auto-drafted from the Added section bullets; it is marked `<optional one-paragraph release summary>` in the output so the human knows to rewrite it, not merely review it.
- No invented features. If the Added list is empty, the entry does not fabricate one.
