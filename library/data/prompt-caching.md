---
name: prompt-caching
description: Structures LLM prompts so providers can reuse cached prefixes, then verifies cache hits to cut input cost and latency on repeated context.
category: data
triggers: [prompt caching, cache_control, cached tokens, prefix cache, llm latency, reuse context, cache hit rate, ttl]
agents: [ai-engineering-master, cloud-finops-master, model-router]
---
# Prompt caching that actually hits

Requests that share a long stable prefix read it from the provider cache, verified by usage fields, cutting cost and time to first token.

## When to use
- Many requests share the same system prompt, tool definitions or reference document.
- Multi-turn chats or agent loops resend a growing history every turn.
- Q and A over the same large document by many users.
- Usage shows high input tokens and zero cached tokens.

## Steps
1. Understand the rule: caching is an exact prefix match. Any byte change in the prefix invalidates everything after it. Order content from most stable to least stable: tools, then system instructions, then reference documents, then conversation history, then the new user message.
2. Move volatile values out of the prefix: current date and time, request ids, user names, random examples, feature flags. Put them in the final user message if needed.
3. Make serialization deterministic: sort JSON keys, keep tool definitions in a fixed order, do not regenerate tool lists per request.
4. Provider specifics (check current docs before relying on numbers):
   - Anthropic Messages API: mark the end of the stable prefix with `cache_control: {"type": "ephemeral"}` on a content block, or set it at the top level for automatic placement. Default lifetime is about 5 minutes, refreshed on each hit, with an optional `"ttl": "1h"`. Up to 4 breakpoints per request. Cache writes cost more than normal input, cache reads cost a small fraction. Prefixes below a model-dependent minimum length are not cached.
   - OpenAI: prompt prefixes above a minimum length are cached automatically; check cached token counts in the usage details.
   - Other providers and self-hosted servers (for example prefix caching in inference servers) follow the same prefix principle; read their docs for explicit or implicit modes.
5. Verify on every route: read the usage fields. On Anthropic, `cache_creation_input_tokens` (written) and `cache_read_input_tokens` (read); on OpenAI, `usage.prompt_tokens_details.cached_tokens`. Send two identical-prefix requests a few seconds apart and confirm the second shows reads.
6. For conversations, place the breakpoint on the latest message so each turn caches the history for the next turn.
7. Keep caches warm only when traffic justifies it: if requests on a prefix arrive less often than the TTL, cache writes may cost more than they save. Compare write cost against read savings per route.
8. Track cache hit ratio (cached input tokens divided by total input tokens) per route on a dashboard and alert on sudden drops, which usually mean a deploy changed the prefix.

## Checks (done when)
- Repeated identical-prefix requests show non-zero cached read tokens.
- No timestamps, ids or per-user data appear before the last cache breakpoint.
- Tool definitions and JSON are serialized deterministically (test compares two renders byte for byte).
- Hit ratio per route is monitored with an alert.
- Net savings (read savings minus extra write cost) are positive per route.

## Pitfalls
- A timestamp in the system prompt silently disables caching for every request.
- Switching models, tool sets or certain request settings mid-conversation starts a new cache.
- Prefixes shorter than the provider minimum never cache and produce no error.
- Assuming caching changes outputs; it only changes cost and latency, so eval results should not move.
- Putting per-user private data in a shared prefix; caches are scoped per account or organization, but keep user data after the breakpoint anyway.
