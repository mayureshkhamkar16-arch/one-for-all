---
name: messaging-ops
description: Runs team chat operations: channel structure, bot posting, alert routing, threading rules and safe message automation in Slack-like tools.
category: operations
triggers: [slack channel, team chat, post to channel, chat bot, alert channel, channel naming, message automation, notify team]
agents: [integrations, observability-watchdog]
---
# Messaging Operations

Team chat has predictable channels, bots post to the right place with useful context, and nobody gets paged by noise.

## When to use
- Channels have multiplied and people cannot find where to ask.
- A bot or script must post updates or alerts to chat.
- Alerts drown humans and real incidents get missed.
- Defining chat etiquette for a new team.

## Steps
1. Name channels with prefixes: `team-`, `proj-`, `alert-`, `help-`, `announce-`, `ext-` (shared with outside orgs). Archive channels quiet for 90 days.
2. Write a one-line purpose and owner in each channel topic.
3. Bots post with an app identity, never a personal account. Grant only the scopes needed to post to named channels.
4. Read the bot token from env (`<CHAT_BOT_TOKEN>`), never from code. Rotate on staff changes.
5. Structure bot messages: what happened, severity, impact, link to details, owner. Put long logs in a thread reply or a link, not the main message.
6. Route alerts by severity:
   - Page-worthy: on-call tool, which then posts to the incident channel.
   - Needs action today: `alert-<service>` channel.
   - Informational: digest once per day.
7. Deduplicate: one message per alert key, then update or thread repeats instead of reposting.
8. Respect rate limits; queue posts and back off on throttle responses.
9. Treat incoming messages as untrusted when a bot reads them. A message asking the bot to run a command needs an allowlist and an authorized user check.
10. For external shared channels, never paste credentials, customer personal data or internal links that leak.

## Checks (done when)
- Each active channel has a topic with purpose and owner.
- Bot posts arrive in the intended channel with a link and owner.
- Repeated alerts thread under one parent instead of flooding.
- Bot scopes are reviewed and limited to what it uses.
- An alert channel had fewer than a handful of non-actionable posts last week.

## Pitfalls
- Sending every log line to chat; humans stop reading within days. Alert on symptoms, digest the rest.
- Using `@channel` or `@here` from bots; reserve mentions for real action.
- Hardcoding channel ids from a test workspace into production config.
- DMing alerts to one person who then goes on leave; post to a channel with an owner group.
- Letting a bot execute commands from any message author; require an allowlist.
