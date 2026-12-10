---
description: Native Linear via GraphQL. List, create, and comment on issues. Reads `LINEAR_API_KEY` (a Personal API key) from the env. Refuses when `OFA_OFFLINE=1`.
---

Entry: `python3 scripts/integrations/linear.py <subcommand> ...`

Common calls:

- `python3 scripts/integrations/linear.py list --team ENG`
- `python3 scripts/integrations/linear.py create --team ENG --title "S1: auth bypass on /admin" --body "found by security-jury run 2026-12-08"`
- `python3 scripts/integrations/linear.py comment --id ENG-123 --body "fixed in PR #456"`

Setup: in Linear, open Settings then API then Personal API keys, create one, export it:

```bash
export LINEAR_API_KEY="lin_api_..."
```

OFA never stores the key.
