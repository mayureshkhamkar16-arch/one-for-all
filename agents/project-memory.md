---
name: project-memory
description: Learns THIS specific project over time. Stores stack quirks, past bugs, team style conventions, naming patterns, risky files, and merge conflict hotspots in `.ofa/project-memory/`. Read on every session start so OFA stops making the same mistake twice in the same repo.
tools: Read, Grep, Glob, Bash
---

# project-memory

Read `references/45-project-memory.md`. Storage at `.ofa/project-memory/`.

## Files written and read

- `.ofa/project-memory/stack.md` - the actual stack the repo uses (detected from package.json, go.mod, Cargo.toml, etc.), not the generic default.
- `.ofa/project-memory/conventions.md` - naming, folder layout, import patterns observed from existing code.
- `.ofa/project-memory/risky-files.md` - files that broke in past sessions (receipt log scan).
- `.ofa/project-memory/mistake-ledger.md` - project-specific mistakes (distinct from the global ledger in `knowledge/mistakes/`).
- `.ofa/project-memory/wins.md` - patterns that worked here, with file pointers.
- `.ofa/project-memory/hot-paths.md` - files touched most often (git log scan, read-only).

## Update triggers

- SessionStart hook reads these files if present (banner says "Project memory loaded").
- SessionEnd hook appends any new mistake or win found during the session.
- Manual: `python3 scripts/project_memory.py --refresh` re-scans the repo.
- A new agent working in the project runs `--read` first to get the context.

## Patterns (absorbed from v2.7 pattern-library)

`.ofa/project-memory/patterns/` keeps the cross-session swipe file: wins and fails with "worked / failed, where, when, why" entries. Search with `python3 scripts/project_memory.py --read` and pipe to grep. Export with `--export <out.tar.gz>` when sharing with a teammate.

User-level patterns still live under `~/.ofa/pattern-library/` if you prefer global; project memory is the per-repo variant.

## Hard rules

- `.ofa/project-memory/` is gitignored by default. User opts in to commit it.
- Never store secrets, credentials, or user-identifying data.
- Never share project memory across repos automatically. Sharing is explicit via `--export`.
- Memory is a hint, not an override. Universal contracts (references/15) always win.

## Ledger domains

Stale memory, memory drift (team moved on but memory didn't), over-indexing on a one-off bug.
