---
description: Native Notion via the REST API. Create a page under a parent page or database, append a block to an existing page. Reads `NOTION_API_KEY` (internal integration token) from the env. Refuses when `OFA_OFFLINE=1`.
---

Entry: `python3 scripts/integrations/notion.py <subcommand> ...`

Common calls:

- `python3 scripts/integrations/notion.py create --parent <parent-id> --title "Postmortem 2026-12-08" --body "write-up here"`
- `python3 scripts/integrations/notion.py append --page <page-id> --body "update: root cause identified"`

Setup: at notion.so open Settings then Integrations then Internal integrations; create one, copy the token, and share the parent page or database with that integration:

```bash
export NOTION_API_KEY="secret_..."
```

OFA never stores the token.
