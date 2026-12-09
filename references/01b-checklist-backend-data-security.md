# 01b: Lifecycle Checklist: Backend, API, Database, Auth, Security, Realtime, Files, Messaging, Payments, AI

Legend as in 01a. Details and code patterns: architecture-master (backend-data area), security-master (appsec area), domains/ecommerce.md.

## 7. Backend Architecture
- [M] Architecture sized to team/traffic (modular monolith by default; microservices only with a reason) - avoids premature complexity
- [M] Layering: transport -> service -> repository; business rules out of controllers - testable logic
- [M] Input validation at the boundary (type, length, range, format, allow-list) - garbage never enters
- [M] Output encoding per context (HTML, JS, URL, SQL, shell) - injection defense
- [M] Central config; env-driven; fail fast on missing config - no hardcoded secrets/URLs
- [M] Structured error handling + error codes; fail closed; no stack traces to clients - OWASP A10
- [M] Transactions for multi-step writes; idempotent handlers - no half-done state
- [M] Timeouts on every outbound call (DB, HTTP, queue) - no hung workers
- [M] Retries with exponential backoff + jitter, only on idempotent ops - resilient integrations
- [M] Pagination (cursor for large sets), filtering, sorting, max page size - protects DB and memory
- [M] Background jobs for slow work (email, PDF, image, webhooks) with retry + dead-letter queue - fast responses
- [M] Graceful shutdown (finish in-flight, close pools) - clean deploys
- [M] Health endpoints: liveness vs readiness - orchestrators/uptime can route safely
- [M] Request ID / correlation ID in logs and responses - trace a request end to end
- [S] Caching layers: HTTP cache headers, CDN, Redis/app cache, opcache; defined TTL + invalidation - speed and cost
- [S] Circuit breaker + bulkhead for flaky dependencies - failures don't cascade
- [S] Feature flags with kill switch - safe rollout and instant disable
- [S] Cron/scheduler with locking (no double runs) + monitoring - reliable recurring jobs
- [S] Search: DB FULLTEXT or Meilisearch/Typesense/Algolia; typo tolerance - discovery at catalog scale
- [S] Webhooks in: signature verify, replay protection, idempotency key, quick 2xx then async - safe integrations
- [S] Webhooks out: retries, signing, delivery log, disable-on-fail - reliable partner callbacks
- [S] Soft delete + audit log (who/what/when/old/new) - recoverability and accountability
- [S] Multi-tenancy isolation (row-level filters or schema) - no cross-tenant leaks (A)
- [S] Rate-limited, quota-aware external API wrappers - avoids bans and bills
- [S] Dependency injection / clear module boundaries - swap implementations in tests
- [O] CQRS/event sourcing - only with audit/replay needs
- [O] GraphQL/tRPC - when the client set justifies it
- [O] Message broker (RabbitMQ/SQS/Kafka) - when volume or fan-out requires

## 8. API Design
- [M] Consistent resource naming, HTTP verbs and status codes - predictable clients
- [M] Uniform error schema (code, message, field errors, request id) - easy client handling
- [M] Versioning (`/v1` or header) + deprecation policy - non-breaking evolution
- [M] AuthN + AuthZ on every endpoint, default deny - no accidental public routes
- [M] CORS allow-list (no `*` with credentials) - blocks cross-origin abuse
- [M] Request size, field count, upload limits - memory/DoS protection
- [M] Content-Type enforcement + safe parsing (JSON depth limits) - parser abuse
- [S] OpenAPI spec + generated docs + examples - self-serve integrators
- [S] ETag/conditional requests, Cache-Control - bandwidth savings
- [S] Idempotency-Key for POSTs that move money/stock - double-submit safe
- [S] Bulk endpoints with partial-failure reporting - efficient imports
- [S] Sandbox/test mode + sample data for partners - safe integration
- [S] API keys with scopes, rotation, per-key rate limits, last-used tracking - controlled third-party access
- [O] SDK generation, Postman collection - adoption

## 9. Rate Limiting, Abuse & Bot Defense (never skip)
- [M] Global per-IP limiter at edge/WAF - blunt flood protection
- [M] Per-endpoint limits: login, signup, OTP/SMS/email send, password reset, contact/inquiry forms, search, checkout, coupon apply - protects costly/abusable actions
- [M] Per-account/user limits (not only per-IP) - defeats distributed attacks and shared NAT
- [M] Login brute-force/credential-stuffing: progressive delay, temp lock with safe messaging, breach-password check - account takeover defense
- [M] OTP: 5-10 min expiry, attempt cap, resend cooldown, per-number daily cap - stops SMS pumping/billing fraud
- [M] Return `429` with `Retry-After`; log offenders; never leak whether account exists - clean, safe signalling
- [M] Algorithm chosen on purpose (fixed window, sliding window, token bucket) with Redis/atomic store when multi-instance - correctness across servers
- [M] Bot protection on public forms: honeypot + Turnstile/hCaptcha/reCAPTCHA + server-side token verify - spam leads control
- [M] Email/SMS/WhatsApp send caps and allow-list countries - cost and abuse control
- [S] Cost-based limits (heavy queries, AI calls, exports cost more tokens) - protects spend
- [S] Concurrency limits per user (parallel uploads/jobs) - fairness
- [S] Scraper/abuse signals: UA/ASN reputation, velocity, headless detection, honey links - protects catalog/pricing
- [S] WAF managed rules + custom rules (Cloudflare/Vercel Firewall/ModSecurity) - layered defense
- [S] DDoS plan: CDN absorption, origin lock to CDN IPs, "under attack" mode runbook - survivability
- [S] Slowloris/large-body protections at proxy (timeouts, body limits) - server stays up
- [O] Signed URLs/hotlink protection for media and downloads - stops bandwidth theft

## 10. Database
- [M] Engine fit chosen deliberately (Postgres default, MySQL/MariaDB where host dictates, NoSQL with reason) - see architecture-master:references/backend-data/00-guide.md
- [M] Schema normalized to 3NF unless measured need; constraints (PK, FK, UNIQUE, NOT NULL, CHECK) - integrity at the DB
- [M] Key strategy (UUIDv7/ULID/BIGINT) consistent - no enumeration leaks, index-friendly
- [M] Indexes for every frequent WHERE/JOIN/ORDER BY; composite order correct; no over-indexing - speed without write penalty
- [M] Parameterized queries/ORM everywhere; no string-built SQL - SQL injection
- [M] Migrations versioned, reversible, run in CI/CD; expand-then-contract for zero downtime - safe schema change
- [M] Least-privilege DB users (app vs migration vs read-only); DB not publicly exposed - blast-radius control
- [M] Charset `utf8mb4` (MySQL) / UTF-8; collation chosen; timezone stored UTC - Indic text, emoji, correct times
- [M] Money as integer minor units or DECIMAL, never float; currency column - exact totals
- [M] Backups automated (daily + PITR), encrypted, off-site, restore tested quarterly - backup you haven't restored isn't a backup
- [M] Connection pooling + sane limits - no connection exhaustion
- [S] `EXPLAIN` on slow queries; slow-query log on; N+1 eliminated - real performance work
- [S] Seed/fixture data for dev/test; anonymized prod copy for staging - realistic testing without PII
- [S] Row-level security or tenant filter enforced centrally (A) - isolation
- [S] PII encrypted at column/field level where needed; tokenization for sensitive IDs - breach impact limited
- [S] Retention + archival jobs; partitioning for time-series - table bloat control
- [S] Read replicas / caching for read-heavy loads - scale reads
- [S] Soft-delete + unique-index handling (partial indexes) - avoids phantom duplicates
- [S] Data dictionary + ERD kept in repo - onboarding and audits
- [O] Full-text/trigram/pgvector search; materialized views; JSONB for semi-structured - targeted capability
- [O] Zero-downtime online migrations tools (gh-ost, pg_repack) - very large tables

## 11. Authentication & Authorization
- [M] Passwords: argon2id (or bcrypt cost >= 12), unique salt, never reversible; min length 12 w/ breach check, no forced composition rules - modern NIST-aligned
- [M] Email/phone verification; secure password reset (single-use, short-lived, hashed token, no user enumeration) - safe recovery
- [M] Sessions: random 128+ bit IDs, `HttpOnly`, `Secure`, `SameSite=Lax/Strict`, rotate on login/privilege change, idle + absolute timeout, server-side revoke - session theft defense
- [M] If JWT: short-lived access + rotating refresh, audience/issuer checks, algorithm pinned, store refresh in httpOnly cookie, revocation list - avoid classic JWT traps
- [M] Authorization checked server-side on every request (object-level: IDOR/BOLA; function-level) - OWASP A01
- [M] CSRF protection for cookie-auth state changes (token or SameSite + origin check) - forged-request defense
- [M] MFA/2FA for admins and sensitive roles; recovery codes - account takeover defense
- [M] Admin panel on separate path/subdomain with IP allow-list/VPN/MFA, no default creds - highest-value target hardened
- [M] Logout invalidates server session; "log out everywhere" - compromised session recovery
- [S] RBAC/ABAC matrix written down and tested - no accidental privilege
- [S] Passkeys/WebAuthn option - phishing-resistant, passwordless
- [S] OAuth/OIDC (Google etc.) with PKCE and state; link-account safety - frictionless login
- [S] Login notifications, device list, suspicious login detection - user-visible security
- [S] Account deletion + data export flows - privacy rights
- [S] Service-to-service auth (mTLS/signed tokens), no shared static keys - internal trust
- [O] SSO/SAML/SCIM for enterprise (A) - B2B requirement

## 12. Security (OWASP Top 10:2025 + beyond): full code patterns in security-master:references/appsec/00-guide.md
- [M] A01 Broken Access Control (includes SSRF): deny by default, enforce ownership, block internal-URL fetches - #1 risk
- [M] A02 Security Misconfiguration: debug off, default creds removed, directory listing off, least-open ports, hardened headers - #2 risk
- [M] A03 Software Supply Chain: lockfile, pinned versions, `npm audit`/`composer audit`/Dependabot/Renovate, SBOM, verify packages, minimal deps, CI secrets scoped - new in 2025
- [M] A04 Cryptographic Failures: TLS 1.2+ (1.3 preferred), strong ciphers, no custom crypto, keys in KMS/env, encrypt sensitive data at rest - data protection
- [M] A05 Injection: parameterized queries, output encoding, no `eval`/shell with user input, safe templating, NoSQL operator filtering - classic RCE/SQLi/XSS
- [M] A06 Insecure Design: threat model (STRIDE) for auth, payments, uploads; abuse cases - design-level flaws
- [M] A07 Authentication Failures: see section 11
- [M] A08 Software/Data Integrity: signed builds/artifacts, SRI for CDN scripts, safe deserialization, CI/CD protections - tamper resistance
- [M] A09 Logging & Alerting Failures: log auth events/access denials/admin actions, alert on anomalies, tamper-resistant storage - detection
- [M] A10 Mishandling of Exceptional Conditions: fail closed, handle every error path, no info leak on exceptions, resource-exhaustion limits - new in 2025
- [M] Security headers: HSTS (consider preload), CSP (nonce/hash, report-only first), X-Content-Type-Options, Referrer-Policy, Permissions-Policy, frame-ancestors/X-Frame-Options, COOP/CORP - browser-level defense
- [M] Cookie flags, SameSite, `__Host-` prefix where possible - cookie hardening
- [M] File upload safety: allow-list extension + sniffed MIME, size cap, rename, store outside webroot/object storage, no execution, AV scan, image re-encode - RCE/malware upload
- [M] SSRF defenses: allow-list outbound hosts, block private/metadata IPs, no redirects follow by default - cloud credential theft
- [M] Secrets: never in git/client; secret manager or env; rotation; pre-commit + CI secret scanning - leak prevention
- [M] Clickjacking, open-redirect, host-header, path-traversal, mass-assignment checks - common web bugs
- [M] Error pages generic; verbose logs server-side only - no info disclosure
- [M] HTTPS everywhere; HTTP->HTTPS 301; mixed-content zero - transport security
- [S] Trusted Types / strict CSP for apps with heavy DOM injection - DOM XSS hardening
- [S] SAST + DAST (Semgrep/CodeQL, OWASP ZAP) in CI - automated vuln finding
- [S] Container/IaC scanning (Trivy, tfsec) - infra misconfig
- [S] Pen test or at least an authenticated ZAP/Burp pass before launch - attacker's view
- [S] `security.txt` + vulnerability disclosure contact - safe reporting channel
- [S] DNS security: CAA records, DNSSEC if supported, registrar lock + 2FA - domain hijack defense
- [S] Email security: SPF, DKIM, DMARC (enforce), MTA-STS/TLS-RPT, BIMI optional - spoofing and deliverability
- [S] Third-party script governance (inventory, SRI, CSP, consent) - supply-chain XSS (Magecart-style)
- [S] Admin actions audit-logged + alerts - insider/compromise detection
- [S] Backups protected from ransomware (immutable/offline copy) - recovery
- [S] Incident response runbook + contact tree; CERT-In 6-hour reporting awareness (India) - see legal-master:references/global/00-legal-compliance.md
- [S] Dependency license + vulnerability review on every PR - ongoing hygiene
- [O] Bug bounty - mature products
- [O] Web Application Firewall custom rules per endpoint - extra layer
- [O] Runtime protection / RASP - high-risk apps

## 13. Realtime, WebRTC & Messaging (R)
- [M] Transport chosen (WebSocket/SSE/WebRTC/polling) with reconnect, backoff, heartbeat - resilient streams
- [M] Auth on socket connect + per-message authorization + rate limit - realtime abuse
- [M] Backpressure/message size limits - memory safety
- [S] Presence/typing/ack protocol, ordering, dedupe - correct UX
- [S] WebRTC: STUN/TURN, simulcast/adaptive bitrate, permissions UX, captions/accessibility, no-camera fallback - usable calls (e.g. SignBridge)
- [S] Horizontal scaling via pub/sub (Redis) / managed realtime - multi-instance consistency
- [O] E2E encryption - privacy-critical apps

## 14. Files, Uploads & Documents
- [M] Direct-to-storage signed uploads (S3/R2/Blob) with size/type constraints - no server bottleneck
- [M] Virus scan + content validation + re-encode images - malware defense
- [S] Chunked/resumable uploads (tus) for large files - flaky networks
- [S] PDF generation (invoices, quotes, certificates) server-side with templates - business documents
- [S] Image/video processing queue (resize, thumbnails, transcode) - async heavy work
- [S] CDN + signed download URLs, expiring links for private docs - access control
- [O] OCR/document parsing - data-entry reduction

## 15. Email, SMS, WhatsApp & Notifications
- [M] Transactional email via reputable provider; domain authenticated (SPF/DKIM/DMARC); separate from marketing - inbox delivery
- [M] Templates responsive + plain-text; tested in major clients (templates in security-master:references/appsec/10-payments-uploads-email.md) - render safely
- [M] Bounce/complaint webhooks suppress addresses - sender reputation
- [M] Unsubscribe + preference center for marketing; consent logged - legal and trust
- [M] Contact/inquiry form -> DB save first, then email/WhatsApp (never email-only) - leads never lost
- [S] Queue + retry + dead-letter for notifications - reliability
- [S] WhatsApp Business API opt-in flows, templates approved; SMS DLT registration (India) - compliant messaging
- [S] Web push with value-first permission prompt (not on load) - avoids permanent block
- [S] In-app notification center + read state - owned channel
- [O] Digest/batching logic - reduce noise

## 16. Payments & E-commerce (E): details in domains/ecommerce.md
- [M] Hosted/tokenized payment fields (PCI scope reduction); never store card data - legal and security
- [M] Server-confirmed payment via signed webhook (not client redirect) + reconciliation job - truth source
- [M] Idempotent order creation; stock reservation with TTL; no overselling under concurrency - correctness
- [M] Order state machine (pending -> paid -> packed -> shipped -> delivered | cancelled | refunded) with audit - traceable orders
- [M] Totals computed server-side (price, GST/tax, shipping, discount); client values never trusted - tamper-proof
- [M] UPI/cards/netbanking/wallets/COD per market; COD verification (OTP/WhatsApp) - India conversion and fraud control
- [M] Refund/cancel/return flows and policy pages; GST invoices - legal and trust
- [M] Guest checkout; address autofill (pincode -> city/state), serviceability check - fewer drop-offs
- [S] Coupons: rules, stacking, usage caps, abuse limits - promo control
- [S] Shipping integrations (Shiprocket/Delhivery etc.), tracking page, delivery estimates - post-purchase clarity
- [S] Abandoned cart recovery (email/WhatsApp, consent-based) - revenue recovery
- [S] Reviews with verified-purchase badge + moderation (never fabricate) - honest social proof
- [S] Product feed for Google Merchant/Meta; Product schema with price/availability - shopping surfaces
- [S] Fraud checks: velocity, address mismatch, COD return-rate scoring - loss control
- [S] Multi-currency/tax rules for exports; HSN codes; e-way bill/export docs (B2B export) - trade compliance
- [S] Subscription/repeat order logic with clear cancel (no dark patterns) - retention with trust
- [O] Marketplace/multi-vendor split payouts - complex; plan compliance

## 17. AI Features (when the product uses LLMs)
- [M] Treat model output as untrusted input (escape/validate before render or execution) - injection and XSS
- [M] Prompt-injection defenses: separate system/user/data, tool allow-lists, least privilege, human confirm for side effects - agent safety
- [M] Per-user rate and cost caps; timeouts; fallbacks when provider is down - spend and reliability
- [M] PII minimization/redaction before sending to a model; data-retention terms checked - privacy
- [S] Streaming UI with cancel, retries, source citations where factual - UX and trust
- [S] Evals/golden set + regression tests for prompts - quality over time
- [S] Content moderation on inputs/outputs; disclosure that content is AI-generated where required - safety and law
- [S] RAG: chunking, metadata, freshness, access-control filters per user - grounded and secure
- [O] Caching and batching of repeated prompts - cost
