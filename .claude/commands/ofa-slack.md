---
description: Post a message to a Slack Incoming Webhook. `post` for a plain message, `ship` for a header plus body block kit. Webhook URL reads from `SLACK_WEBHOOK_URL`. Refuses when `OFA_OFFLINE=1`.
---

Entry: `python3 scripts/integrations/slack.py <subcommand> ...`

Common calls:

- `python3 scripts/integrations/slack.py post "deploy v2.9.0 passed every gate"`
- `python3 scripts/integrations/slack.py ship --title "v2.9.0 shipped" --body "native integrations + offline + visual receipts"`

Setup: in Slack, create an app with Incoming Webhooks enabled, pick a channel, copy the webhook URL into the env:

```bash
export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/..."
```

OFA never stores the URL itself.
