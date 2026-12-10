---
description: Memory Vault. Durable cross-session project memory in plain Markdown. Subcommands: init, handoff, search, read, doctor.
---

Load `one-for-all`. Follow `references/30-memory-vault.md`.

Subcommands:

- `init` - scaffold `.ofa/memory/` (README, decisions, handoffs, notes).
- `handoff --stage <s> --note "<text>"` - write a stage handoff note.
- `search <query>` - progressive search across memory files.
- `read <relative/path>` - print one memory file.
- `doctor` - verify the vault (stale files, broken links, duplicate titles).

Shell:

```
python3 scripts/memory.py <subcommand> [args]
```

Args: $ARGUMENTS
