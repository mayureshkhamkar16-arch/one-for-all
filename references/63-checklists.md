# 63: Checklists (definition of done, testing, security, performance, accessibility, observability, orchestration)

Seven standing checklists ported from addyosmani/agent-skills (`references/`). Agents load only the section they need: `slice-builder`, `ci-pipeline`, `devtools-check` and `two-pass-review` cite them, and `security-master`, `qa-perf-a11y-master` and `code-review-jury` may use them as a minimum baseline. Fix hints for OFA's own scanners stay in `scripts/swarm.py` (runtime checks) and `scripts/slop_scan.py` (code and design tells); these lists are the human-readable floor those scripts do not replace.

Sections: 1 Definition of Done, 2 Testing patterns, 3 Security, 4 Performance, 5 Accessibility, 6 Observability, 7 Orchestration patterns.

---

## 1. Definition of Done

A standing, project-wide bar every change clears before it counts as done. Acceptance criteria vary per task and answer "did we build the right thing?"; the Definition of Done is the same every time and answers "is this finished to our standard?". A task is done only when its acceptance criteria are met and this list is satisfied.

| | Acceptance criteria | Definition of Done |
|---|---|---|
| Scope | One task or spec | Every increment |
| Changes | Different per item | Fixed and reused |
| Answers | "Did we build this thing?" | "Is it ready?" |
| Owner | Set when planning the task | Set once for the project |

### Correctness
- [ ] All acceptance criteria for the task are met
- [ ] Code runs and behaves as intended, verified at runtime, not just compiled or typechecked
- [ ] New behavior is covered by tests that fail without the change and pass with it
- [ ] Existing tests still pass; no regressions
- [ ] Edge cases and error paths are handled, not just the happy path

### Quality
- [ ] Naming and structure reveal intent; no comments needed to explain what the code does
- [ ] No duplicated business logic
- [ ] No dead code, debug output or commented-out blocks left behind
- [ ] Changes are scoped to the task; no unrelated refactors
- [ ] Linting and formatting pass

### Integration
- [ ] Works with the rest of the system, not just in isolation
- [ ] Database migrations, config changes and feature flags are accounted for
- [ ] Backward compatibility considered for any public interface or API change

### Documentation
- [ ] Public interfaces, APIs and user-facing behavior are documented
- [ ] Architectural decisions worth keeping are recorded
- [ ] Docs describe the current state in timeless language, not the change history

### Ship-readiness
- [ ] Security implications reviewed for untrusted input, auth or data handling (section 3)
- [ ] Observability in place for new critical paths (section 6)
- [ ] Rollback path exists for anything risky
- [ ] A human reviewed and approved before merge or deploy

How to apply: per task, Correctness and Quality; per feature, add Integration and Documentation; per release, the full list is the floor. Tailor it once per project, then reuse it unchanged.

Red flags: "done, just not run yet"; "tests pass" used as a synonym for done; a different bar under deadline pressure; acceptance criteria treated as the whole bar; done declared before a required human review.

---

## 2. Testing patterns

The principles apply in any stack; use the repository's own framework and commands.

- **Arrange, Act, Assert.** Set up data and preconditions, perform the one action under test, verify the outcome.
- **Naming:** `[unit] [expected behavior] [condition]`, for example `TaskService.createTask` "throws ValidationError when title is empty". Every test name reads like a specification.
- **Assert specifically.** Exact values over truthiness; for errors assert the type or message; always `await` async assertions.
- **Mock at boundaries only.** Mock database calls, HTTP requests, file system, external APIs and time. Do not mock internal utilities, business logic, data transformations, validation or pure functions.
- **Components:** find elements by accessible role and label, not test ids; drive them the way a user would; assert on what the user sees.
- **API and integration:** assert status code and response shape for the happy path, invalid input (for example 422 with the error code) and missing auth (401).
- **End to end (Playwright or similar):** one critical user journey per test, located by role and label, asserting the visible end state.

| Anti-pattern | Problem | Better |
|---|---|---|
| Testing implementation details | Breaks on refactor | Test inputs and outputs |
| Snapshot everything | Nobody reviews snapshot diffs | Assert specific values |
| Shared mutable state | Tests pollute each other | Setup and teardown per test |
| Testing third-party code | Not your bug | Mock the boundary |
| Skipping tests to pass CI | Hides real bugs | Fix or delete the test |
| Permanent `test.skip` | Dead code | Remove or fix it |
| Overly broad assertions | Misses regressions | Be specific |
| No async error handling | Swallowed errors, false passes | Always await async tests |

---

## 3. Security

### Threat modeling (start here)
- [ ] Trust boundaries mapped: requests, uploads, webhooks, third-party APIs, LLM output, and local values written by processes you do not control
- [ ] Assets named: credentials, PII, payment data, admin actions, money movement
- [ ] STRIDE run per boundary (spoofing, tampering, repudiation, information disclosure, denial of service, elevation)
- [ ] Abuse cases written next to use cases

### Pre-commit
- [ ] No secrets in code: `git diff --cached -i -G'password|secret|api_key|token' --name-only` lists only file names; any output means review those files
- [ ] `.gitignore` covers `.env`, `.env.local`, `*.pem`, `*.key`
- [ ] `.env.example` uses placeholders, never real secrets

### Authentication
- [ ] Passwords hashed with bcrypt (12 or more rounds), scrypt or argon2
- [ ] Session cookies `httpOnly`, `secure`, `sameSite: 'lax'`; session expiry configured
- [ ] Login rate limited (at most 10 attempts per 15 minutes)
- [ ] Reset tokens time-limited (at most 1 hour) and single-use
- [ ] Optional: lockout after repeated failures with notification; MFA for sensitive operations

### Authorization
- [ ] Every protected endpoint checks authentication
- [ ] Every resource access checks ownership or role (prevents IDOR)
- [ ] Admin endpoints verify the admin role
- [ ] API keys scoped to minimum permissions
- [ ] JWTs validated: signature, expiry, issuer

### Input validation
- [ ] All user input validated at system boundaries with allowlists, not denylists
- [ ] String lengths and numeric ranges constrained; email, URL and date formats validated with proper libraries
- [ ] File uploads: type restricted, size limited, content verified
- [ ] SQL parameterized; HTML output encoded via framework auto-escaping
- [ ] Redirect URLs validated (no open redirect); server-side fetches allowlisted with private and reserved IPs blocked (no SSRF)
- [ ] Destructive path operations (delete, move, overwrite): resolve symlinks before the check, require an allowlisted root and a minimum depth so a root is never the target, and read ownership evidence before the call. An ownership marker inside the root is self-attestation unless its expected value comes from authenticated state and the marker is integrity protected; returning a checked path leaves a check-then-use race where an untrusted process can swap an ancestor

### Security headers
```
Content-Security-Policy: default-src 'self'; script-src 'self'
Strict-Transport-Security: max-age=31536000; includeSubDomains
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
X-XSS-Protection: 0  (disabled, rely on CSP)
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
```

### CORS
- [ ] Origins listed explicitly with credentials, methods and headers restricted; never `origin: '*'` in production

### Data protection
- [ ] Sensitive fields (`passwordHash`, `resetToken`) excluded from responses; never logged
- [ ] HTTPS everywhere; PII encrypted at rest where regulation requires; backups encrypted
- [ ] Personal data classified, collected against a stated purpose and minimized, with a retention limit and a working deletion path (backups, caches, indexes included)
- [ ] Export and delete requests supported where required; third-party sharing has consent and a data-processing agreement

### Dependency security
- [ ] Find the installation boundary (the workspace root if a parent `workspaces` matches, else the nearest root that owns manifest and lockfile); corroborate `packageManager`, lockfile and CI commands, and stop if they disagree
- [ ] Frozen installs in CI: `npm ci`, `pnpm install --frozen-lockfile`, `yarn install --immutable` (Yarn 2+) or `--frozen-lockfile` (Yarn 1); audit with that manager's own audit command
- [ ] Install-script gate: never discover lifecycle scripts by running an ordinary install; bootstrap with scripts disabled or a fail-closed default-deny policy, inspect the exact script and version, commit the narrowest native allow policy, then run a clean frozen install. Manager defaults change fast: verify against the pinned client's official docs
- [ ] Exactly one authoritative lockfile per root, never rewritten by CI
- [ ] Critical and high findings triaged for reachability; deferrals carry a reason and review date
- [ ] Forced audit remediation (`npm audit fix --force` or similar) never automatic; remediation diffs reviewed
- [ ] Registry signatures or provenance verified where supported
- [ ] New dependencies reviewed for ownership, maintenance, release age, provenance, transitive graph and typosquatting

### AI and LLM features
- [ ] Model output is untrusted: never into `eval`, SQL, shell, `innerHTML` or file paths
- [ ] Prompt injection assumed; permissions enforced in code, not in the system prompt
- [ ] Secrets, cross-tenant data and full system prompts kept out of the context window
- [ ] Tool permissions scoped; destructive or irreversible actions need confirmation
- [ ] Token, rate and recursion limits set

### Error handling
- [ ] Production errors return a generic body (`INTERNAL_ERROR`, "Something went wrong"); never `err.message`, stack traces or SQL

### OWASP Top 10:2025 (cite with the year)
| # | Risk | Prevention |
|---|---|---|
| A01 | Broken Access Control (includes SSRF) | Auth on every endpoint, ownership checks, allowlisted server-side fetches |
| A02 | Security Misconfiguration | Headers, minimal permissions, secure defaults |
| A03 | Software Supply Chain Failures | Ecosystem audit, minimal deps, review new packages and install scripts |
| A04 | Cryptographic Failures | HTTPS, strong hashing, no secrets in code |
| A05 | Injection | Parameterized queries, input validation |
| A06 | Insecure Design | Threat modeling, spec first |
| A07 | Authentication Failures | Rate limiting, session management |
| A08 | Software or Data Integrity Failures | Signed artifacts, no untrusted deserialization |
| A09 | Security Logging and Alerting Failures | Log and alert on security events, never log secrets |
| A10 | Mishandling of Exceptional Conditions | Fail closed, handle every error path |

### OWASP Top 10 for LLM applications
| ID | Risk | Prevention |
|---|---|---|
| LLM01 | Prompt Injection | Permissions in code, not in the prompt |
| LLM02 | Sensitive Information Disclosure | Keep secrets and PII out of prompts; filter outputs |
| LLM03 | Supply Chain | Vet models, datasets and plugins like dependencies |
| LLM04 | Data and Model Poisoning | Trusted sources, vetted fine-tuning and RAG data |
| LLM05 | Improper Output Handling | Validate, parameterize, encode model output |
| LLM06 | Excessive Agency | Scoped tools, confirm destructive actions |
| LLM07 | System Prompt Leakage | No secrets in the system prompt |
| LLM08 | Vector and Embedding Weaknesses | Partition embeddings per tenant; validate documents before indexing |
| LLM09 | Misinformation | Citations, validation of critical claims, human in the loop |
| LLM10 | Unbounded Consumption | Cap tokens, rate and loop depth |

---

## 4. Performance

### Core Web Vitals targets
| Metric | Good | Needs work | Poor |
|---|---|---|---|
| LCP | <= 2.5 s | <= 4.0 s | > 4.0 s |
| INP | <= 200 ms | <= 500 ms | > 500 ms |
| CLS | <= 0.1 | <= 0.25 | > 0.25 |

### TTFB over 800 ms
- [ ] DNS slow: `dns-prefetch` or `preconnect` known origins
- [ ] TCP or TLS slow: HTTP/2, edge deployment, keep-alive
- [ ] Server slow: profile the backend, slow queries, caching

### Frontend
- Images: [ ] WebP or AVIF; [ ] `srcset` and `sizes`; [ ] explicit `width` and `height` on images and `<source>`; [ ] below the fold `loading="lazy"` and `decoding="async"`; [ ] LCP image `fetchpriority="high"`, never lazy
- JavaScript: [ ] initial bundle under 200 KB gzipped; [ ] route and feature code splitting with dynamic `import()`; [ ] tree shaking verified (ESM, `sideEffects: false`); [ ] no blocking scripts in `<head>`; [ ] heavy work in Web Workers where it applies; [ ] `React.memo`, `useMemo`, `useCallback` only where profiling shows benefit; [ ] long tasks over 50 ms broken up (`scheduler.yield()` preferred, `yieldToMain` fallback, `scheduler.postTask()`, `isInputPending()`); [ ] `requestIdleCallback` for deferrable work; [ ] analytics and logging moved out of event handlers; [ ] third-party scripts `async` or `defer`, audited, behind a facade when heavy
- CSS: [ ] critical CSS inlined or preloaded; [ ] no render-blocking non-critical CSS; [ ] no CSS-in-JS runtime cost in production
- Fonts: [ ] 2 to 3 families, 2 to 3 weights each; [ ] WOFF2 only; [ ] self-hosted where possible; [ ] LCP-critical fonts preloaded with `crossorigin`; [ ] `font-display: swap` (or `optional`); [ ] `unicode-range` subsets; [ ] variable fonts when many weights are needed; [ ] fallback metrics tuned (`size-adjust`, `ascent-override`, `descent-override`); [ ] system stack considered first
- Network: [ ] hashed static assets with long `max-age`; [ ] API `Cache-Control` where appropriate; [ ] HTTP/2 or HTTP/3; [ ] `preconnect` for known origins; [ ] `fetchpriority` on critical non-image resources; [ ] no unnecessary redirects
- Rendering: [ ] no layout thrashing; [ ] animate `transform` and `opacity` only; [ ] long lists virtualized; [ ] no needless full-page re-renders; [ ] `content-visibility: auto` with `contain-intrinsic-size` off-screen; [ ] no `unload` handlers and no `Cache-Control: no-store` on HTML (keeps bfcache)

### Backend
- Database: [ ] no N+1 (eager loading or joins); [ ] indexes for filtered and sorted columns; [ ] list endpoints paginated; [ ] connection pooling; [ ] slow query log on
- Query plans: [ ] `EXPLAIN ANALYZE` captured before the fix as the baseline; [ ] large-table `Seq Scan` understood; [ ] estimated vs actual rows within an order of magnitude (else refresh statistics first); [ ] no `Sort` a composite index could absorb; [ ] plan re-checked after; an index that did not change the plan is reverted
- Indexes: [ ] composite order equality first, then range or sort; [ ] index covers filter plus sort; [ ] covering index for hot reads; [ ] partial index instead of indexing a low-selectivity column; [ ] expression index where the query applies a function; [ ] full-text or trigram index for leading-wildcard search; [ ] write cost measured; [ ] unused and duplicate indexes dropped
- Pools: [ ] one pool per process; [ ] instances times pool max stays under `max_connections`; [ ] connection timeout set so exhaustion fails fast; [ ] find what holds connections before resizing; [ ] serverless behind a multiplexing proxy (pgbouncer, RDS Proxy)
- API: [ ] p95 under 200 ms; [ ] no heavy synchronous work in handlers; [ ] bulk operations, not call loops; [ ] gzip or brotli; [ ] appropriate caching
- Infrastructure: [ ] CDN for static assets; [ ] servers near users or at the edge; [ ] horizontal scaling where needed; [ ] health check endpoint

### Caching
| Pattern | Use when | Watch out for |
|---|---|---|
| Cache-aside | Default; read-heavy, cold first hit acceptable | Every miss hits the origin: needs stampede protection |
| Read-through | Load path in one place | A slow origin looks like a slow cache |
| Write-through | Reads must never be stale after a write | Adds latency to every write |
| Write-behind | Write-heavy, origin is the bottleneck | Data loss window before the flush |

- [ ] The cached call was measured as expensive first, and the read/write ratio justifies it
- [ ] Key includes every input the response varies on: tenant, viewer, locale, permissions, feature flags
- [ ] One invalidation strategy (TTL, event or tag, or versioned keys); acceptable staleness written down
- [ ] Stampede protection on hot keys (request coalescing, lock, or `stale-while-revalidate`)
- [ ] Negative results cached with a shorter TTL; origin errors never cached
- [ ] Eviction policy and memory ceiling set; hit rate monitored
- [ ] Nothing cached whose staleness is a correctness bug (balances, permissions, inventory at checkout)

### Measuring
- Field data first (CrUX or your RUM), then a DevTools Performance recording while interacting, on a mid-range Android or with 4x to 6x CPU throttling.
- `npx lighthouse http://localhost:3000 --output json --output-path ./report.json`; bundle analysis with `npx webpack-bundle-analyzer stats.json` or `npx vite-bundle-visualizer`; the `web-vitals` library (`onLCP`, `onINP`, `onCLS`, and the attribution build for INP detail).

| Anti-pattern | Fix |
|---|---|
| N+1 queries, unbounded queries | Joins or batch loading; always paginate |
| Indexing without reading the plan | `EXPLAIN ANALYZE` before and after |
| Pool per request | One pool per process; proxy for serverless |
| Cache key missing the viewer | Key on tenant, viewer, locale, permissions |
| Unbounded cache, hot-key stampede | Eviction and ceiling; coalesce misses |
| Layout thrashing | Batch reads, then batch writes |
| Large bundles, blocked main thread | Split and tree shake; chunk long tasks, Web Workers |
| Memory leaks | Clean up listeners, intervals, refs |

---

## 5. Accessibility (WCAG 2.2 AA)

### Keyboard
- [ ] Every interactive element reachable by Tab, in visual and logical order, with a visible focus indicator
- [ ] Custom widgets support Enter to activate and Escape to close; no keyboard traps
- [ ] Skip-to-content link, visible at least on focus
- [ ] Modals trap focus while open and return it on close

### Screen readers
- [ ] Images have `alt` (or `alt=""` when decorative); icon-only buttons have `aria-label`
- [ ] Every input has an associated label; buttons and links say what they do (never "Click here")
- [ ] One `<h1>`, no skipped heading levels; tables use `<th>` with scope
- [ ] Dynamic changes announced with `aria-live` regions

### Visual
- [ ] Text contrast at least 4.5:1, or 3:1 for large text (24 CSS px, or about 18.67 CSS px bold); never round a failing ratio up
- [ ] UI components at least 3:1 against their background; color never the only signal
- [ ] Usable at 200 percent text size; nothing flashes more than 3 times per second

### Forms
- [ ] Visible label on every input; required fields marked by more than color
- [ ] Errors specific, associated with the field, visible by more than color; submission errors summarized and focusable
- [ ] Known fields use `autocomplete`

### Content
- [ ] `<html lang>` set; descriptive `<title>`; links distinguishable by more than color
- [ ] Touch targets at least 24x24 CSS px (SC 2.5.8, AA, with its spacing exceptions); 44x44 is the AAA target (SC 2.5.5)
- [ ] Meaningful empty states

### Patterns and tools
- `<button>` for actions, `<a href>` for navigation, never a clickable `div`. Status: `role="status"` (polite); errors: `role="alert"` (assertive); dialogs: `aria-modal="true"` with `aria-labelledby`; loading: `role="status"` with `aria-busy="true"`.
- Automated: `npx --yes @axe-core/cli@4.13.0 http://localhost:3000 --exit` and `npx --yes pa11y@9.1.1 http://localhost:3000`; Lighthouse accessibility and the DevTools accessibility tree; then a real screen reader (VoiceOver, NVDA or JAWS, Orca).

| Anti-pattern | Fix |
|---|---|
| `div` as button | `<button>` |
| Color-only state | Add icon, text or pattern |
| Autoplaying media | Controls, no autoplay |
| Custom dropdown without ARIA | Native `<select>` or a proper listbox |
| Removed focus outline | Style it, do not remove it |
| Empty link or button | Text or `aria-label` |
| `tabindex` above 0 | Only `0` or `-1` |

---

## 6. Observability

### On-call questions (start here)
- [ ] 2 to 4 questions an on-call engineer will ask about this feature are written down, and every signal maps to one
- [ ] Metrics say that something is wrong, traces say where, logs say why

### Structured logging
- [ ] JSON logs with stable event names
- [ ] Correlation id on every line, generated or accepted at the boundary and propagated across outbound calls and async hops
- [ ] Streams written by several entry points (scheduler, replay, manual run) carry an entry-point field
- [ ] Levels consistent: error = invariant broken, someone may act; warn = degraded but handled; info = business event; debug = off in production
- [ ] No secrets, tokens, passwords or unredacted PII; fields allowlisted, no whole bodies or auth headers
- [ ] External calls logged as metadata only: endpoint, status, latency, attempt, sanitized ids
- [ ] Real output spot-checked (structured fields, not `[object Object]`)

### Metrics
- [ ] RED (rate, errors, duration) for every endpoint and dependency; USE (utilization, saturation, errors) for every queue, pool and host
- [ ] Latency as a histogram with p50, p95, p99, never an average
- [ ] Labels from small fixed sets; no user ids, tenant ids, emails, raw URLs, request ids or error text; status grouped by class (`5xx`)
- [ ] Queue depth and processing time for every worker

### Tracing
- [ ] OpenTelemetry (or equivalent) initialized at startup before other imports, auto-instrumentation for HTTP, gRPC and DB
- [ ] W3C `traceparent` and `tracestate` propagated out and extracted in; context carried through queue messages
- [ ] Manual spans only around meaningful units, with attributes on-call filters by; no secrets or PII in attributes
- [ ] Low default head sampling; keep 100 percent of errors if tail sampling exists

### Alerting
- [ ] Symptom-based (error rate, p99, queue age); causes (CPU, disk, restarts) go to dashboards
- [ ] Every alert actionable and linked to a runbook of at least three lines: meaning, first query, escalation
- [ ] Thresholds from an SLO or history; two severities only: page and ticket
- [ ] Each new alert test-fired once; no daily alerts acknowledged without action

### Dashboards and verification
- [ ] Service health (error rate, p99, traffic, saturation) and per-dependency panels that answer the on-call questions; default range 1 h to 6 h
- [ ] Forced an error in staging and found it by correlation id; test traffic produced the expected series; one request followed end to end; an induced failure diagnosed from telemetry alone

### Pre-launch gate
- [ ] Structured logs reach the aggregator; RED metrics on dashboards for every new endpoint and dependency
- [ ] At least one symptom alert with a runbook, test-fired
- [ ] A request can be traced across every service it touches; on-call knows where the runbooks are

---

## 7. Orchestration patterns

Governing rule in OFA: the user, or a command, is the orchestrator. A command may call agents, never another command; agents never call agents (subagents cannot spawn subagents, see `scripts/export_agents.py`). An agent that wants a second opinion recommends it in its report.

| Pattern | Shape | Use when |
|---|---|---|
| 1 Direct invocation | user -> one agent -> report | One perspective on one artifact. The baseline to beat |
| 2 Single-agent command | `/ofa-x` -> one agent with its references | The same setup repeats |
| 3 Parallel fan-out with merge | command -> N agents at once -> merge in the main session | Sub-tasks independent, each benefits from its own context, merge fits in the main context, wall-clock matters |
| 4 Sequential pipeline run by the user | `/ofa-spec`, then `/ofa-review`, then `/ofa-ship` | Each step needs the previous output and human judgment between steps (`scripts/pipeline.py` tracks the stage) |
| 5 Research isolation | main -> research agent reads many files -> digest | The result is much smaller than what it reads |

Fan-out checklist: [ ] all agents can run at once without ordering issues; [ ] each produces a different kind of finding; [ ] the merge fits in the remaining context; [ ] the wait is long enough that parallelism matters. Any "no": fall back to pattern 1 or 2.

Anti-patterns:
- **A. Router agent** that only decides which agent to call: adds paraphrasing hops and roughly double the tokens. Refine commands and routing instead.
- **B. Agent calling an agent:** the summary loses context, output formats collide, cost hides. Recommend the follow-up instead.
- **C. Sequential orchestrator that paraphrases:** loses the human checkpoints and drifts. Keep the user as orchestrator.
- **D. Deep trees:** keep depth at most 1 (command -> agents); merge in the main session.

Decision flow: one perspective on one artifact -> direct invocation. Otherwise, will the composition repeat? No -> ad hoc direct invocation. Yes -> are sub-tasks independent? No -> pattern 4. Yes -> pattern 3, validated against the checklist, else pattern 2. Add a new pattern only after using it twice in real work, naming the artifact that shows it, explaining why existing patterns failed, and describing its anti-pattern shadow.

---

Ported from addyosmani/agent-skills (references/definition-of-done.md, testing-patterns.md, security-checklist.md, performance-checklist.md, accessibility-checklist.md, observability-checklist.md, orchestration-patterns.md), MIT, Copyright (c) 2025 Addy Osmani.
