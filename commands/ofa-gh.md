---
description: Native GitHub via the user's `gh` CLI. List and view PRs, list and open issues, comment on a PR, read CI status. Reads no tokens; auth comes from `gh auth login`. Refuses when `OFA_OFFLINE=1`.
---

Entry: `python3 scripts/integrations/github.py <subcommand> ...`

Common calls:

- `python3 scripts/integrations/github.py pr list --state open`
- `python3 scripts/integrations/github.py pr view 123`
- `python3 scripts/integrations/github.py issue list`
- `python3 scripts/integrations/github.py issue open "title" --body "body"`
- `python3 scripts/integrations/github.py comment 123 "LGTM once security-jury is green"`
- `python3 scripts/integrations/github.py ci status --ref main`

If `gh` is not installed: install from https://cli.github.com then run `gh auth login`. OFA never stores the token.
