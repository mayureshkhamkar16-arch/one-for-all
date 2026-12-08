# 45: Project memory

Entry: `python3 scripts/project_memory.py <init|refresh|read|export>`. Agent: `agents/project-memory.md`. Output lives in `.ofa/memory/` and is gitignored.

## Why

Every project has shape that an outside LLM has to re-learn from scratch each session. Project memory captures that shape once and hands it to the orchestrator at intake so routing, build decisions, and juries start closer to the right answer.

## What gets captured

1. **Stack detection** by walking the repo for manifest files:
   - `package.json` -> Node; `dependencies` and `devDependencies` enumerated.
   - `composer.json` -> PHP; Laravel detected if `laravel/framework` is present.
   - `wp-config.php` or `wp-content/` -> WordPress.
   - `go.mod` -> Go, module path captured.
   - `Cargo.toml` -> Rust, workspace or single crate.
   - `requirements.txt`, `pyproject.toml`, `uv.lock` -> Python with version range.
   - `Gemfile` -> Ruby; Rails detected if `rails` gem present.
   - `pom.xml` or `build.gradle` or `build.gradle.kts` -> Java/Kotlin.
   - `Dockerfile` -> containerised; base image recorded.
2. **Hot paths**: top-churn files from `git log --since=90.days --name-only --pretty=format:` grouped by count. The top 20 files (by commits) go in the "risky to touch" list.
3. **Risky files**: anything touched by a rollback receipt (`.ofa/receipts/*.json` entries with `file_changes`) or named in the mistakes ledger.
4. **Patterns**: reusable snippets scanned from the repo. The old `pattern-library` agent's job folds in here: a pattern is a 10-60 line block that appears in 3 or more files under the same top-level folder, with a stable idiom (same imports, same return shape).
5. **Wins and mistakes**: carried over from `.ofa/mistakes/` and `.ofa/wins/` into the memory at `refresh` time.
6. **Owners**: if `CODEOWNERS` exists, the ownership graph is parsed and stored.

## Storage

```
.ofa/memory/
  stack.json          # stack detection output
  hot-paths.md        # top 20 hot files with churn counts
  risky.md            # files flagged by receipts or ledger
  patterns/           # one md per pattern found
    http-error-wrapping.md
    feature-flag-check.md
  wins.md
  mistakes.md
  owners.md
  summary.md          # a one-page human-readable overview
```

## Commands

- `init`: first run; builds the whole tree from scratch; refuses if `.ofa/memory/` already exists (use `refresh` instead).
- `refresh`: tears down and rebuilds; safe to run anytime; new patterns merged in by hash.
- `read [topic]`: prints a section to stdout; without a topic prints `summary.md`.
- `export`: packs `.ofa/memory/` into a single `.ofa/memory-<date>.tar.gz` for handoff.

## Refresh cadence

- Manual: user triggers before a big change.
- Auto: the orchestrator triggers on intake when the last refresh was more than 7 days ago AND the repo has more than 50 commits since.

## Hard rules

- **Never store secrets, env values, or PII.** Redact before writing. The redactor runs the same patterns as `scripts/session_export.py`.
- **Never auto-commit `.ofa/memory/`.** It is gitignored by default; if the user wants to share it they do so explicitly.
- **Rebuild on `refresh`; never append silently.** A silent append would let a stale pattern haunt the project.
- **One master file per concern; no sprawl.** If a new concern appears, add a section to `summary.md`, not a fifteenth file.

## Honesty rules

- A guess is labelled "likely" (e.g. "likely Postgres from the migration folder").
- Confidence scores on stack detection: 1.0 when a manifest confirms, 0.6 when only file extensions confirm, 0.3 when inferred from a hero code sample.
- Patterns recorded with the exact file paths where they appear, so a reviewer can verify.
