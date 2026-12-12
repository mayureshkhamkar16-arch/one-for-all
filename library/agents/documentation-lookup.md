---
name: documentation-lookup
description: Fetches current, version-matched library and API docs before coding against them, instead of relying on model memory; use for unfamiliar or fast-moving APIs.
category: agents
triggers: [look up docs, check documentation, api reference, latest docs, library version docs, is this api deprecated, read the docs]
agents: [source-verifier, research-streams]
---
# Look Up Version-Matched Documentation

Code that calls a library or API is checked against the documentation for the exact version in use, so deprecated or invented calls never reach review.

## When to use
- Using a library, SDK or cloud API that changes often.
- The model suggests a function, flag or config key you cannot confirm.
- Upgrading a dependency across a major version.
- An error message suggests the API differs from what the code assumes.

## Steps
1. Find the exact version in use from the lockfile or manifest (`package-lock.json`, `poetry.lock`, `go.sum`, `Cargo.lock`), not from memory.
2. Go to the primary source in this order: the official docs for that version, the changelog or migration guide, the type definitions or source in the installed package, then the project's issue tracker.
3. Read the installed code when docs are thin: type stubs in `node_modules/<pkg>/`, Python packages in the virtual environment's `site-packages`, or the language server's go-to-definition.
   ```bash
   npm ls <pkg>                 # installed version, Node
   python3 -m pip show <pkg>    # installed version, Python
   ```
4. Confirm each API you will use: name, parameters, return type, errors raised, and whether it is deprecated. Copy the relevant signature into your working notes.
5. Check the migration guide for any breaking change between the version you know and the installed one.
6. Prefer official examples to blog posts; if using a third-party example, check its date and version.
7. Write a minimal snippet and run it (a unit test or REPL call) before building on it.
8. Cite the doc URL and version in the PR description or a code comment where the behaviour is surprising.

## Checks (done when)
- The installed version was read from the lockfile.
- Every non-trivial API call was confirmed in docs or installed source for that version.
- No deprecated call is introduced without a note and plan.
- A minimal run or test exercised the new calls.

## Pitfalls
- Reading the latest docs while an older version is installed: signatures differ. Match the version.
- Trusting autocomplete suggestions from the model for config keys: verify them in the schema or docs.
- Copying from old answers on forums: check the date and version.
- Skipping the changelog on upgrades: breaking changes hide in minor notes.
