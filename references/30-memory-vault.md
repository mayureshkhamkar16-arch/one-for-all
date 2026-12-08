# 30 - Memory Vault

Durable, cross-session project memory. Plain Markdown is the source of truth. Indexes are disposable caches.

Layout:

```
.ofa/
  memory/
    README.md
    decisions/<date>-<slug>.md     ADR-style
    handoffs/<date>_<time>_<stage>.md
    notes/<topic>.md
```

Rules:

- Never put secrets, tokens, PII in the vault.
- One decision per file in `decisions/`; name slug kebab-case.
- One handoff per stage transition in `handoffs/`.
- Links are relative; the doctor checks them.
- Commit the vault to the repo when the project is private. Keep it out for public repos.

Lifecycle:

- `python3 scripts/memory.py init` creates the folders.
- Stage end writes a handoff with `--stage <stage> --note "<what's done, what's next>"`.
- Daily or weekly, run `python3 scripts/memory.py doctor` to catch stale files, broken links, duplicate titles.
- Search with `python3 scripts/memory.py search <term>`; it is progressive (match headings first, then body).
- Read one file with `python3 scripts/memory.py read <relative/path>`.

SessionStart hook reads `.ofa/memory/README.md` and the most recent handoff if present; prints a one-line resume banner.
