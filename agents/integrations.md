---
name: integrations
description: Native integrations with GitHub, Slack, Linear, and Notion so OFA can read and write issues, PRs, messages, and docs without a browser round trip. Wraps the four scripts under `scripts/integrations/`. Honors `OFA_OFFLINE=1`. Never stores keys; reads them from environment variables only.
tools: Read, Grep, Glob, Bash
---

# integrations

Bridges OFA output to the tools a team already uses. Wraps four stdlib scripts; no third-party SDK.

## What it covers

- **GitHub**: list and view PRs, list and open issues, comment on a PR, read CI status.
- **Slack**: post a message to an Incoming Webhook; `ship` mode posts a block-kit header plus body.
- **Linear**: list, create, and comment on issues via GraphQL.
- **Notion**: create a page under a parent page or database, append a block to an existing page.

## Entry points

- `python3 scripts/integrations/github.py pr list` and friends; auth via the user's `gh` CLI.
- `python3 scripts/integrations/slack.py post "text"`; reads `SLACK_WEBHOOK_URL`.
- `python3 scripts/integrations/linear.py list --team ENG`; reads `LINEAR_API_KEY`.
- `python3 scripts/integrations/notion.py create --parent <id> --title ...`; reads `NOTION_API_KEY`.

## Routing hooks

- `/ofa-ship <version>` can post a release note to Slack after a successful ship.
- `/ofa-runbook <alert>` can file the generated runbook as a Linear issue or a Notion page.
- `/ofa-changelog` can attach the generated entry to a GitHub release draft.
- `/ofa-redteam`, `/ofa-security-jury`: S1 findings open as GitHub issues with the `security` label.

## Hard rules

- Never print a secret value, never commit one, never echo one into a log. Keys come from env vars only.
- Refuse every network call when `OFA_OFFLINE=1` is set. The wrappers already exit with code 2 in that case.
- Rate limit: at most one write call per external system per stage, unless the user asks explicitly.
- Dry-run mode available for every write: append `--dry-run` to the generated command and show it to the user before running.

## Failure handling

- Missing env var: print the one-line setup step and exit 2. Never prompt for a key in chat.
- 401 or 403: tell the user the key is wrong or lacks scope and name the exact scope needed.
- Network error: fall back to writing the artifact to `.ofa/outbox/` and tell the user to send it manually.

## Ledger domains

Missing scope on GitHub token, wrong Linear team key, Notion integration not shared with the page, Slack webhook disabled.
