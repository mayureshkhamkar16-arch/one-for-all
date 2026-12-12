---
name: edge-functions
description: Builds edge functions and middleware for routing, auth checks, personalization and caching near users; use when logic must run at the CDN with low latency.
category: devops
triggers: [edge functions, edge middleware, cloudflare workers, edge runtime, geo routing, a/b at edge, edge auth, kv store edge]
agents: [devops-master, speed-engineer, security-master]
---
# Edge Functions and Middleware

Lightweight logic runs at CDN locations within tight CPU budgets, cutting latency for redirects, auth gates and personalization without hurting cacheability.

## When to use
- Redirects, rewrites, geo or locale routing, bot filtering or header manipulation.
- Verifying a signed token or session cookie before hitting origin.
- A/B assignment or light personalization of mostly cached pages.

## Steps
1. Confirm the fit: edge runtimes use Web-standard APIs (`fetch`, `Request`, `Response`, Web Crypto, streams) with limited or no Node.js built-ins, short CPU limits and size limits. Keep heavy compute, large dependencies and database-heavy work at origin.
2. Keep functions small and fast: no blocking work, minimal bundle, no large SDKs. Measure CPU time per request in the platform analytics.
3. Typical middleware shape (Web-standard style):
```js
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname.startsWith("/admin")) {
      const ok = await verifySession(request.headers.get("cookie"), env.SESSION_KEY);
      if (!ok) return Response.redirect(new URL("/login", url), 302);
    }
    return fetch(request);
  },
};
```
   `verifySession` is your own function using Web Crypto; `SESSION_KEY` comes from platform secrets.
4. Verify tokens locally (JWT signature with a cached public key set) instead of calling an auth server per request.
5. State at the edge is eventually consistent (edge KV stores replicate with delay); use it for config, flags and lookups, not counters or balances. Use a strongly consistent store at origin or a platform's consistent primitive for those.
6. Database access from the edge: use HTTP-based or pooled drivers and place data near users or keep writes at a single region; many round trips to a distant database erase the latency win.
7. Preserve caching: do personalization by rewriting to a cached variant URL or setting a small cookie-based variant key, not by fetching uncached per-user pages.
8. Set A/B variant via a sticky cookie on first visit, and add the variant to the cache key.
9. Secrets through the platform secret bindings; never in code or in responses.
10. Test locally with the platform's emulator or dev server, then deploy to a preview environment; add logs with request IDs and sampling.
11. Fail open or closed deliberately: decide for each function whether an error should pass the request to origin or block it.

## Checks (done when)
- p50 and p99 added latency from the edge function are measured and within budget (often a few milliseconds).
- CPU time per request stays well under the platform limit at peak.
- Cache hit ratio did not drop after adding the function.
- Protected paths reject requests with missing or tampered tokens.
- Behavior on function error matches the documented fail-open or fail-closed choice.

## Pitfalls
- Importing Node-only libraries that fail at deploy or at runtime on the edge.
- Using an eventually consistent KV for rate limits or counters gives wrong totals.
- Calling a single-region database on every request makes the edge slower than origin.
- Reading cookies or headers that vary per user without updating the cache key leaks personalized content.
- Logging full request headers at the edge captures cookies and tokens.
