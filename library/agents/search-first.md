---
name: search-first
description: Makes an agent search the codebase, dependencies and docs for existing solutions before writing code; use to avoid duplicate helpers.
category: agents
triggers: [search before coding, reuse existing code, does this exist already, avoid duplication, find existing helper, look before you build]
agents: [understand-anything, deep-modules]
---
# Search Before Building

Before writing new code, the agent finds and reuses what already exists in the repo, its installed dependencies, or the platform, and writes new code only for the real gap.

## When to use
- Starting any feature or utility that sounds generic (date formatting, retries, validation, HTTP client).
- Working in an unfamiliar or large codebase.
- Reviews keep finding new helpers that duplicate existing ones.
- About to add a new dependency.

## Steps
1. Name the capability in a few words and list synonyms (for example "retry", "backoff", "with_retries").
2. Search the repo by name and behaviour:
   ```bash
   rg -n -i "retry|backoff" --type ts
   rg -n "export function .*[Rr]etry"
   ```
   Also check shared folders such as `utils`, `lib`, `common`, `core`, and internal packages in a monorepo.
3. Look for a pattern to copy: find 2 or 3 places that already solve a similar problem and note how they do it (error handling, logging, naming).
4. Check installed dependencies before adding new ones: read the manifest (`package.json`, `pyproject.toml`, `go.mod`) and search their docs for the capability.
5. Check the language standard library and platform features (for example native fetch, built-in date and URL utilities).
6. Only if none fit, consider a new dependency: check maintenance, license, size and security advisories, and whether a few lines of code would do instead.
7. Record the result in the task notes or PR description: "Reused `withRetry` from `src/lib/http.ts`" or "No existing helper; added `parseRange` in `src/lib/range.ts`".
8. When adding new shared code, put it where the next search will find it and follow the surrounding naming.

## Checks (done when)
- Repo, dependencies and standard library were searched with synonyms.
- New code is justified by a stated gap.
- No new helper duplicates an existing one (search again for the new function's purpose).
- Any new dependency has maintenance, license and security noted.

## Pitfalls
- Searching only the exact name you would have used: search behaviour words too.
- Reusing code that is deprecated or marked for removal: check for deprecation notes and recent changes.
- Adding a dependency for one small function: write it, with a test.
- Copying a pattern without its error handling: reuse the whole pattern.
