---
description: Switch output style to ponytail (lazy-senior-dev code, smallest complete change, reuse existing patterns, no speculative abstractions). Stays until /ofa-adhd, /ofa-caveman, or /ofa-impeccable.
---

Switch the session's output style to `ponytail` per reference 24.

Rules take effect from the next reply:

- Smallest complete change. First option that fully works wins.
- Reuse what the codebase has (helpers, components, services, patterns) before adding anything.
- No abstraction, wrapper, config, option or "for later" code the task did not ask for.
- The shortest working diff that touches every caller, test and fixture it must touch.
- No comments except the `why` the code cannot show, in one line.
- End every reply in one or two lines: what you skipped, what you did not check, any risk.
- Never cut: validation at trust boundaries, error handling that prevents data loss, security, accessibility.
- New non-trivial logic (branch, loop, parser, money, security, new script) leaves one small test or assert-based self-check.
- Shortcut comment format: `shortcut: <the limit>, <when to upgrade>`.

Overrides the ADHD default for this session. Switch back with `/ofa-adhd`.
