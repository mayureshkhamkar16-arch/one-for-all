---
name: realtime-websockets
description: Designs real-time features over WebSockets or server-sent events with auth, fan-out, reconnection and scaling; use for live updates, chat or presence.
category: architecture
triggers: [websockets, real time, live updates, server sent events, pub sub, chat, presence, push updates, socket scaling]
agents: [backend-data-master, speed-engineer, observability-watchdog]
---
# Build real-time features

Clients receive updates within a second over a durable connection that authenticates, reconnects, catches up on missed messages and scales horizontally.

## When to use
- Live dashboards, notifications, chat, collaboration or presence indicators.
- Clients poll frequently and load the server for little new data.
- An existing socket server cannot scale past one instance.
- Users lose messages after network drops.

## Steps
1. Pick the transport: server-sent events (SSE) for server-to-client streams over plain HTTP; WebSockets for bidirectional, low-latency messaging; plain polling with ETags when updates are rare. Use the simplest that fits.
2. Authenticate on connect: validate a short-lived token (sent in the first message or a cookie; avoid long-lived tokens in URLs, which end up in logs). Check the `Origin` header for browser WebSocket connections. Re-check authorisation when subscribing to each channel.
3. Define a message protocol: JSON envelope with `type`, `channel`, `id` (monotonic per channel), and `data`. Version it.
4. Channels and authorisation: clients subscribe to named channels (`tenant:42:order:981`); the server verifies the user may read each one.
5. Fan-out across instances: connection servers subscribe to a shared broker (Redis pub/sub, NATS, Kafka, or a managed real-time service); any app instance publishes to the broker and all connection servers deliver to their local clients.
6. Missed messages: clients send their last seen id on reconnect (SSE has `Last-Event-ID` built in); the server replays from a short retained log (for example a capped stream or recent table rows) or tells the client to refetch state.
7. Reconnection: clients reconnect with exponential backoff and jitter; servers send heartbeats (WebSocket ping and pong, or SSE comment lines) every 15 to 30 s so proxies keep the connection and dead clients are detected.
8. Backpressure: bound each connection's outgoing buffer; drop or coalesce updates for slow clients (send latest state instead of every change) and disconnect clients that stay over the limit.
9. Load balancers and proxies: enable WebSocket upgrade, set idle timeouts above the heartbeat interval, and plan for draining connections during deploys (clients reconnect elsewhere).
10. Limits: max connections per user, max message size, rate limits on client-sent messages, and input validation on every inbound message.
11. Observability: open connections per instance, messages per second, delivery latency, reconnect rate, and dropped messages.

## Checks (done when)
- Unauthenticated or unauthorised subscriptions are rejected (tested).
- A message published on one instance reaches clients on every instance.
- A client offline for 30 s receives missed messages or a refetch signal on reconnect.
- Slow clients cannot grow server memory without bound.
- Deploys drain connections and clients reconnect automatically.

## Pitfalls
- Holding authorisation only at connect time: permissions change. Check on subscribe and expire tokens.
- In-memory fan-out on one instance: breaks as soon as you scale out. Use a broker.
- No heartbeat: proxies silently close idle connections and clients think they are live.
- Sending every intermediate change to slow clients: coalesce to latest state.
- Using WebSockets where SSE or polling suffices: more infrastructure for no gain.
