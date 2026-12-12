---
name: x-api-posting
description: Posts, replies and threads to X through the official v2 API with OAuth user context and rate-limit handling; use when automating X posts.
category: growth
triggers: [x api, twitter api, post tweet, tweet bot, thread api, post to x, oauth 2.0 pkce, x developer]
agents: [integrations, security-master, growth-master]
---
# Post to X with the v2 API

Sends posts, replies and threads from code using the official X API v2, with user-context auth, safe token storage and correct rate-limit handling.

## When to use
- A product or script must publish to an X account it is authorized for.
- Release notes, status updates or scheduled content should post automatically.
- A thread must be published in order as replies to the first post.
- An existing integration fails with 401, 403 or 429 errors.

## Steps
1. Create a project and app in the X developer portal. Check the current access tier and its posting limits there, because tiers and quotas change.
2. Choose auth. Creating posts needs user context: OAuth 2.0 Authorization Code with PKCE (scopes `tweet.read tweet.write users.read`, plus `offline.access` for a refresh token) or OAuth 1.0a user context. App-only bearer tokens cannot post.
3. Keep credentials in env or a secret manager:
   ```bash
   export X_ACCESS_TOKEN="<USER_ACCESS_TOKEN>"
   ```
   OAuth 2.0 access tokens are short-lived; refresh with the refresh token and store the new pair atomically.
4. Create a post:
   ```bash
   curl -s -X POST https://api.x.com/2/tweets \
     -H "Authorization: Bearer $X_ACCESS_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"text":"Release 2.4 is out: faster sync and offline mode."}'
   ```
   The response returns `data.id`; save it.
5. Reply or build a thread by posting each next item with `{"text":"...","reply":{"in_reply_to_tweet_id":"<PREVIOUS_ID>"}}`, waiting for each response before sending the next.
6. Attach media by uploading it first through the media upload endpoint documented for your tier, then passing the returned ids in `{"media":{"media_ids":["<MEDIA_ID>"]}}`.
7. Respect rate limits: read the `x-rate-limit-remaining` and `x-rate-limit-reset` response headers; on HTTP 429 sleep until the reset epoch time, then retry once.
8. Validate text before sending: count characters against the account's limit, remembering URLs are counted at a fixed shortened length and some characters count double.
9. Delete a mistaken post with `DELETE https://api.x.com/2/tweets/<ID>`.
10. Log post id, timestamp and source event so you can audit and avoid reposting.

## Checks (done when)
- A test post succeeds from a non-production account and returns an id.
- A three-part thread appears in order, each a reply to the previous id.
- Tokens refresh without manual steps and no token appears in logs or source.
- A forced 429 waits for the reset time instead of retrying in a tight loop.
- Posting the same event twice is blocked by your own idempotency log.

## Pitfalls
- Using the app bearer token to post returns 403; posting requires user-context auth.
- The API rejects exact duplicate text in a short window; vary content or dedupe upstream.
- Thread steps sent in parallel arrive out of order; send sequentially.
- Hard-coding quotas from old docs; read limits from headers and the portal.
- Automated replies or mass mentions can breach the platform's automation rules and lead to suspension. Read them first.
