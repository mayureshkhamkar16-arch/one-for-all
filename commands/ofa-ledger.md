---
description: Read, append, or search the mistake ledger. Teach the next session from the last one.
---

Load `one-for-all`. Open the ledger.

Modes:

- No args → list the ledgers in `knowledge/mistakes/` with the last-modified date and the three newest entries from each.
- `search <term>` → grep the ledgers for `<term>` and return matching entries.
- `add <domain>` → append a new entry to `knowledge/mistakes/<domain>.md` using the template at the bottom of each ledger. Ask for the four fields (context, mistake, fix, rule) and write them.
- `review` → read the ledger, surface the top 5 recurring rules, and offer to turn them into a hook, a rule file, or a test.

Receipt on write.

Args: $ARGUMENTS
