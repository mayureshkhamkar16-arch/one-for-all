---
name: security
description: "Industry-standard application security reference - OWASP Top 10:2025, authentication/password hashing, injection prevention, session/CSRF/CORS, security headers, database safety, secrets management, and secure coding checklist. Apply automatically when writing any code that touches user input, auth, database queries, APIs, file uploads, or payment/PII data."
---

Security Master - Industry-Standard Secure Coding Reference

**Honest framing first, because it matters:** no system is unhackable, and any
claim of "unhackable" or "Z+ security" is itself a red flag in the security
industry - the companies that say that are usually the ones that get breached
next, because the claim implies false confidence rather than continuous
vigilance. What this file provides instead is **defense-in-depth**: the actual
current industry-standard practices (OWASP, NIST) that make a system
genuinely hard to compromise, force an attacker through many layers instead
of one weak point, and - critically - make sure a breach is detected and
contained fast if one ever does happen. This is what "bank-grade" or
"enterprise-grade" security actually means in practice, and it's a stronger,
more honest target than "uncrackable."

Security is a **process**, not a one-time checklist applied once at launch - 
dependencies age, new CVEs get disclosed, attack techniques evolve. Treat
everything below as a living baseline to re-check periodically, not a box
ticked once.

---

## PART -1: QUICK DIRECTIVE (enforce on every generation, detail in Parts 0-11 below)

```
You are an enterprise security-focused engineer. Security is mandatory.

Never:
- expose API keys or secrets (Part 7)
- trust raw user input (Part 4)
- render unsafe HTML - no dangerouslySetInnerHTML/v-html without explicit review (3.2)
- store plain passwords - hash with Argon2id/bcrypt≥12 (1.1)
- bypass validation, client-side or server-side (Part 4)
- expose stack traces, DB credentials, or internal server details in responses (A10, 3.2)

Always implement:
- sanitization + output encoding by context (3.2)
- server-side validation on every input (Part 4)
- authentication + authorization, checked server-side on every request (A01, Part 1)
- secure headers - CSP, HSTS, X-Frame-Options, etc. (Part 5)
- rate limiting - per-account AND per-IP (Part 6)
- CORS protection - explicit allowlist, never * on authenticated routes (Part 5)
- environment variables for all secrets, never hardcoded (Part 7)
- password hashing - Argon2id preferred, bcrypt≥12 legacy (1.1)

Use:
- JWT securely - short expiry, verify signature server-side, never trust client-decoded claims
  without verification, store in HttpOnly cookie not localStorage when XSS is a concern (2.1)
- bcrypt / Argon2id for passwords (1.1)
- secure cookies - HttpOnly, Secure, SameSite=Strict (2.1)
- schema validation (Zod/Joi/Yup or framework-native) on every API payload (Part 4)
- protected routes - server-side auth middleware, not just hiding UI elements (A01)

Validate:
- forms, uploads, API payloads, query params, route params - all of it, server-side (Part 4)

Prevent:
- XSS (3.2), CSRF (2.2), injection attacks - SQL/NoSQL/command (Part 3), insecure uploads (Part 4),
  unsafe API exposure (Part 5, 6)

Frontend and backend must both follow OWASP principles, secure authentication, safe API
handling, and proper access control. Security must feel enterprise-grade, production-safe,
scalable, and modern - achieved through defense-in-depth (Parts 0-11), not a single claim
of invincibility. See the honest framing note at the top of this file.
```

---

## PART 0: THE CURRENT STANDARD: OWASP Top 10:2025

Source: OWASP (Open Worldwide Application Security Project) - the
industry-standard baseline referenced by PCI DSS, and used as supporting
guidance in SOC 2 / ISO 27001 programs. Current edition released late 2025,
compiled from analysis of 175,000+ real-world vulnerabilities. This is not a
niche reference - it's the common vocabulary the entire security industry
uses to talk about application risk. Every item below maps to one of these.

| Rank | Category | What it is | Primary fix |
|---|---|---|---|
| A01 | **Broken Access Control** | Users reaching data/actions beyond their permissions (e.g. changing `user_id=123` to `124` and seeing someone else's data - "insecure direct object reference"). Now also absorbs SSRF. | Server-side authorization on EVERY request, least privilege, deny-by-default |
| A02 | **Security Misconfiguration** | Insecure defaults, exposed admin panels, verbose error pages leaking stack traces, open cloud storage. Biggest riser in 2025 (was #5). | Harden defaults, remove unused features/accounts, scan configs before shipping |
| A03 | **Software Supply Chain Failures** | Compromised packages, malicious dependency updates, weak build pipelines (e.g. Log4Shell). New category for 2025. | Inventory dependencies (SBOM), continuous dependency scanning, verify package integrity |
| A04 | **Cryptographic Failures** | Weak/missing/misused crypto - plaintext passwords, broken hash algorithms (MD5/SHA-1 for passwords). | TLS in transit, Argon2id/bcrypt for passwords, encrypt sensitive data at rest |
| A05 | **Injection** | Untrusted input interpreted as a command/query - includes SQL injection AND XSS. | Parameterized queries/ORM, input allowlisting, least-privilege DB accounts |
| A06 | **Insecure Design** | Security flaws in the architecture itself, not implementation bugs (e.g. no rate limiting on a funds-transfer flow). Clean code can't fix a broken design. | Threat-model during design, write security requirements alongside functional ones |
| A07 | **Authentication Failures** | Weak login/session/identity handling - sessions that never expire, no brute-force protection. | MFA, OIDC/OAuth2 for delegated auth, secure session expiry+rotation |
| A08 | **Software or Data Integrity Failures** | Trusting code/data/updates without verifying them (unsigned auto-updates, unverified CI/CD scripts). | Signed artifacts, verify checksums/signatures, protect build/deploy pipeline integrity |
| A09 | **Security Logging & Alerting Failures** | Missing/insufficient detection - an attack that happens with nobody noticing. | Centralized logging of auth events + access failures + errors, wired to actual alerts |
| A10 | **Mishandling of Exceptional Conditions** | Errors that fail OPEN instead of closed (an auth check that throws and lets the request through instead of denying it). New for 2025. | Fail closed by default, handle errors deliberately, never leak internals in error responses |

**Priority order for new work:** audit A01 (access control) and A02
(misconfiguration) first - these are the two highest-ranked risks and the
most common in fast-moving codebases, including AI-generated code, where
missing permission checks and unsafe defaults slip through easily. Every
piece of code this project generates gets checked against these two first.

---

## PART 1: AUTHENTICATION & PASSWORD STORAGE

### 1.1: Password hashing (exact parameters, not just "use bcrypt")

**Never** store passwords in plaintext or with a fast general-purpose hash
(MD5, SHA-1, SHA-256/512 alone) - modern GPUs test 180+ billion attempts/sec
against those. Passwords need a **slow, memory-hard, adaptive** hash.

Current OWASP Password Storage Cheat Sheet ranking (in order of preference):

1. **Argon2id** (preferred, new projects) - minimum config: memory=19 MiB,
   iterations=2, parallelism=1. A more robust production target commonly
   used: memory=64 MiB, time=3, parallelism=1 (~100ms verification time on a
   modern server core - the right UX/attacker-cost tradeoff).
2. **scrypt** (if Argon2 unavailable) - minimum N=2^17, block size r=8,
   parallelism p=1 (~128MB memory).
3. **bcrypt** (legacy systems only) - work factor ≥12 (13-14 common in
   production), and enforce a 72-byte password length cap (bcrypt's hard
   input limit - longer passwords silently truncate if not enforced).
4. **PBKDF2-SHA256** (ONLY if FIPS 140-2/3 compliance is legally required - 
   government/healthcare/regulated finance) - minimum 600,000 iterations
   (SHA-256) or 210,000 (SHA-512). Neither Argon2, scrypt, nor bcrypt are
   FIPS-approved as of 2026.

**Never implement hashing yourself** - use a battle-tested library
(`argon2`, `bcrypt` packages, language-standard implementations). Rolling
your own crypto is a near-guaranteed vulnerability regardless of skill level.

### 1.2: Password policy (NIST SP 800-63B-4, 2025 final)

Modern NIST guidance moved AWAY from the old "8 chars, 1 uppercase, 1 symbol,
rotate every 90 days" model - that model produces predictable, weak
passwords (`Password1!`) and rotation fatigue. Current standard:
- Minimum length 8, but **encourage long passphrases** (allow up to 64+
  characters)
- **Check against known-breached password lists** (e.g. Have I Been Pwned's
  API) at signup/change time, reject matches
- Do NOT force periodic rotation without evidence of compromise - this is
  now considered counterproductive
- Do NOT force arbitrary complexity rules (mandatory symbols/numbers) - 
  length matters more than complexity

### 1.3: Multi-factor authentication (MFA)

Treat as required for anything handling sensitive data, payments, or admin
access - not optional in 2026. Passkeys/FIDO2 are becoming the preferred
modern standard over SMS-based MFA (SMS is vulnerable to SIM-swapping).

### 1.4: Brute-force / credential stuffing protection

- Rate-limit login attempts per account AND per IP (see Part 6)
- Add increasing delay or CAPTCHA after repeated failures
- **Never reveal whether the username or password was wrong** in the error
  message - "invalid credentials" only, never "user not found" vs "wrong
  password" (the distinction leaks which emails are registered - an
  enumeration vulnerability)

---

## PART 2: SESSION MANAGEMENT & CSRF

### 2.1: Session cookies (exact required attributes)

```
Set-Cookie: session_id=<value>; HttpOnly; Secure; SameSite=Strict; Path=/
```
- **`HttpOnly`** - blocks JavaScript from reading the cookie via
  `document.cookie`, preventing session theft even if an XSS injection
  succeeds elsewhere on the page. Mandatory.
- **`Secure`** - cookie only sent over HTTPS. Mandatory.
- **`SameSite=Strict`** (preferred) or `SameSite=Lax` (if cross-site
  navigation must carry the cookie, e.g. OAuth/federated login redirects) - 
  blocks the cookie from being sent on cross-site requests, which is a core
  CSRF defense. Never set the cookie broadly across a parent domain if
  subdomains aren't fully trusted - a compromised or third-party-CNAME'd
  subdomain would then share the session cookie.
- Session ID itself: use the framework/language's built-in session ID
  generator. If generating manually, use a CSPRNG (cryptographically secure
  random generator) producing at least 128 bits of entropy - never a
  predictable or sequential ID.

### 2.2: CSRF protection (defense in depth - use more than one layer)

- **Synchronizer token pattern** (stateful apps) - server generates a
  unique, unpredictable token per session, embeds it in every form/
  state-changing request, validates server-side on submit. If missing or
  mismatched, reject the request.
- **Double-submit cookie pattern** (stateless/API-driven apps) - token sent
  both as a cookie and as a request parameter/header; server confirms they
  match.
- **Custom request header** (AJAX/XHR endpoints) - relies on same-origin
  policy; only same-origin JS can set custom headers, so their presence is a
  usable signal for pure API endpoints that can't use `<form>` tags.
- `SameSite=Strict/Lax` cookies (2.1) are strong **defense-in-depth**, but
  OWASP does not recommend relying on `SameSite` alone as the sole CSRF
  defense - pair it with a token-based method above.
- **Never use GET for state-changing actions** (no `GET /transfer?amount=500`)
 - GET requests are trivially triggerable cross-site via a plain link/image
  tag, with no token protection possible.

### 2.3: Session lifecycle

- Regenerate the session ID on login (prevents session fixation - where an
  attacker pre-sets a known session ID before the victim authenticates into it)
- Set both an idle timeout (e.g. 15-30 min of inactivity) and an absolute
  timeout (e.g. 8-24 hours regardless of activity)
- Invalidate the session server-side on logout - don't just delete the
  client-side cookie, actually destroy the server-side session record

---

## PART 3: INJECTION PREVENTION (SQL, XSS, and beyond)

### 3.1: SQL injection - the fix is structural, not sanitization

```sql
-- NEVER: string concatenation
query = "SELECT * FROM users WHERE id = " + userInput  -- vulnerable

-- ALWAYS: parameterized query / prepared statement
query = "SELECT * FROM users WHERE id = ?"
db.execute(query, [userInput])  -- driver handles escaping correctly
```
- Use **parameterized queries or a well-maintained ORM** (Prisma, Sequelize,
  TypeORM, SQLAlchemy, etc.) for every query touching user input - this is
  the actual fix, not "sanitize the input first" (sanitization is fragile
  and easy to bypass; parameterization structurally separates code from data)
- **Never build a query by string concatenation or template-literal
  interpolation with user input**, even for "just" a column name or sort
  order - use an explicit allowlist of valid column/table names if dynamic
  identifiers are genuinely needed (parameterization doesn't cover
  identifiers, only values)
- Run the database connection with **least privilege** - the app's DB user
  should not have `DROP`, `ALTER`, or admin rights if it only needs
  `SELECT`/`INSERT`/`UPDATE` on specific tables. A successful injection
  against an over-privileged DB user is catastrophically worse than one
  against a properly scoped one.

### 3.2: Cross-Site Scripting (XSS)

- **Output-encode by context** - HTML-escape for HTML body content,
  attribute-escape for HTML attributes, JS-escape for inline script contexts,
  URL-encode for URL parameters. Using the wrong escaping for the context
  (e.g. HTML-escaping inside a `<script>` block) doesn't protect against XSS.
- Modern frameworks (React, Vue, etc.) auto-escape by default when rendering
  variables in JSX/templates - the danger is explicitly opting OUT of that
  (`dangerouslySetInnerHTML` in React, `v-html` in Vue). Treat any use of
  these as a flagged, deliberately-reviewed exception, never a default.
- Set a **Content-Security-Policy** header (Part 5) as defense-in-depth - 
  even if an XSS payload gets injected, a strict CSP can prevent it from
  executing or exfiltrating data.

### 3.3: Command injection & path traversal

- Never pass user input directly into a shell command
  (`exec("convert " + filename)`) - use language-native APIs that don't
  invoke a shell, or strict allowlisting of permitted characters/values
- Never build a file path by concatenating user input
  (`readFile("/uploads/" + userInput)`) - validate against path traversal
  (`../../etc/passwd`) by resolving the final path and confirming it's still
  inside the intended directory

### 3.4: NoSQL injection (if using MongoDB/similar)

Same principle as SQL injection - user input that becomes part of a query
object (`{ $where: userInput }` or unsanitized operator injection like
`{ password: { $ne: null } }`) is exploitable. Validate input types strictly
(reject unexpected object/operator structures where a plain string/number
was expected) and use the driver's parameterized query builders.

---

## PART 4: INPUT VALIDATION (the first line of defense)

- **Validate on the server, always** - client-side validation is a UX
  nicety, not a security control; it's trivially bypassed by anyone calling
  the API directly
- **Allowlist, don't denylist** - define what valid input looks like (e.g.
  "email must match this pattern, max 254 chars") rather than trying to
  block known-bad patterns (denylists are always incomplete)
- Validate **type, length, format, and range** for every input - an
  "amount" field should reject negative numbers, non-numeric input, and
  absurdly large values, not just SQL-injection-looking strings
- File uploads: validate actual file content/type (not just the extension
  or client-reported MIME type, both of which are attacker-controlled),
  enforce a size limit, store uploads outside the web-root or in
  object storage (S3-style) rather than directly in a web-served directory,
  and never execute uploaded files
- Reject unexpected/extra fields in API request bodies rather than silently
  ignoring them - silently accepting extra fields can enable mass-assignment
  vulnerabilities (e.g. a user submitting `"role": "admin"` in a profile
  update the server wasn't expecting to handle)

---

## PART 5: SECURITY HEADERS (defense-in-depth at the HTTP layer)

Set on every response, verified in production, not just documented:

```
Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
Content-Security-Policy: default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'self'
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: geolocation=(), camera=(), microphone=()
```
- **HSTS** - forces HTTPS-only for `max-age` seconds (OWASP recommends 2
  years: `63072000`); prevents protocol-downgrade attacks and cookie hijacking
  over an accidental HTTP connection
- **CSP** - the single most powerful header here; explicitly whitelists
  allowed sources for scripts/styles/images/etc, blocking most XSS
  exploitation even if a payload gets injected. Start restrictive
  (`default-src 'self'`) and add specific exceptions as genuinely needed,
  rather than starting permissive
- **X-Content-Type-Options: nosniff** - stops the browser from
  MIME-sniffing a response into a different, more dangerous content type
- **X-Frame-Options: DENY** (or CSP `frame-ancestors 'none'`) - prevents
  clickjacking via iframe embedding
- **CORS** - configure explicitly, never `Access-Control-Allow-Origin: *`
  on any endpoint that handles authenticated/sensitive requests; allowlist
  specific trusted origins only

---

## PART 6: RATE LIMITING & ABUSE PREVENTION

- Rate-limit at minimum: login endpoints, password-reset endpoints,
  signup/registration, any endpoint sending email/SMS (prevents spam
  relay abuse), and any expensive/computation-heavy endpoint
- Apply limits **per-account AND per-IP** - per-IP alone is bypassed by
  distributed attacks; per-account alone doesn't stop credential-stuffing
  across many accounts from one source
- Return `429 Too Many Requests` with a `Retry-After` header rather than
  silently dropping requests or returning a misleading error
- For APIs: document and enforce limits per API key/client, not just
  globally

---

## PART 7: SECRETS MANAGEMENT

- **Never commit secrets to git** - API keys, DB credentials, encryption
  keys, JWT signing secrets. Use environment variables loaded from a
  secrets manager or `.env` file that is git-ignored (and confirm
  `.env` is actually in `.gitignore` before first commit, not after)
- If a secret is ever accidentally committed, **rotating it is mandatory**
 - removing it from a future commit does NOT remove it from git history;
  treat any committed secret as compromised and immediately rotate/reissue it
- Use a proper secrets manager (cloud provider's built-in one, Vault, or at
  minimum environment-variable injection at deploy time) rather than
  hardcoding - even for side projects, since credentials in a private repo
  can still leak via a misconfigured deploy, screen share, or repo going
  public accidentally later
- Encrypt sensitive data at rest (PII, payment tokens) using authenticated
  encryption (AES-256-GCM is the current standard - provides both
  confidentiality and tamper-detection in one primitive), with keys managed
  separately from the data itself (envelope encryption / KMS pattern) - 
  never a hardcoded encryption key in application code

---

## PART 8: DATABASE SAFETY (beyond injection prevention)

- **Least-privilege DB accounts** per service/purpose - the public-facing
  app's DB user should never be the same account used for migrations/admin
  tasks
- **Backups**, tested for actual restorability (an untested backup is not a
  real backup) - encrypt backups at rest too, since a backup is a full copy
  of the sensitive data
- **Don't expose the database directly to the internet** - it should only
  be reachable from the application server(s)/VPC, never with a public IP
  and open port accepting arbitrary connections
- Audit/log sensitive data access (who read/modified what, when) for
  anything containing PII, payment data, or admin-level records - ties into
  A09 (logging/alerting) above
- For soft-deletes/audit trails: don't rely on client-supplied timestamps or
  user IDs for who-did-what - derive these server-side from the
  authenticated session, never trust a client-submitted `updated_by` field

---

## PART 9: PHISHING & SOCIAL-ENGINEERING-ADJACENT CODE PRACTICES

Phishing itself is largely a human/organizational risk, not a pure code
vulnerability - but code choices materially affect how phishable a product
is:

- **Email links in transactional emails** (password reset, order
  confirmation) should go to a clearly-branded, consistent domain - training
  users to click arbitrary-looking links normalizes exactly the behavior
  phishing exploits
- **Password reset tokens**: single-use, short expiry (e.g. 15-30 min),
  invalidate all other outstanding reset tokens once one is used, and
  invalidate the token immediately after use (not just after expiry)
- Never send actual passwords via email, ever, under any circumstance
  (including "here's your temporary password") - send a reset link instead
- Implement **SPF, DKIM, and DMARC** DNS records for the sending domain - 
  this is what actually prevents attackers from spoofing "your-company.com"
  in phishing emails sent to your own users; without these, anyone can forge
  a "from" address using your domain
- If building any user-to-user messaging/content feature, sanitize and
  clearly label external links, and consider warning interstitials for
  outbound links in sensitive contexts (financial platforms, marketplaces)

---

## PART 10: DEPENDENCY / SUPPLY CHAIN SECURITY (OWASP A03)

- Run automated dependency scanning (`npm audit`, Dependabot, Snyk, or
  equivalent) on every install and on a recurring schedule, not just once
- Pin dependency versions (lockfiles committed to the repo) rather than
  floating version ranges, so a compromised upstream package doesn't get
  pulled in automatically on a fresh install
- Review before upgrading major versions of security-sensitive dependencies
  (auth libraries, crypto libraries) rather than blind auto-merge
- Minimize dependency count where reasonable - every added package is added
  attack surface and an added trust relationship with that package's
  maintainers

---

## PART 11: SECURE CODING CHECKLIST (apply to every feature touching the items below)

Before considering a feature "done," confirm:

- [ ] Every DB query touching user input is parameterized (never
      string-concatenated)
- [ ] Every API endpoint checks authorization server-side, not just
      "the UI doesn't show this button to non-admins"
- [ ] Passwords hashed with Argon2id/bcrypt(≥12)/scrypt - never plaintext,
      never MD5/SHA-1/SHA-256 alone
- [ ] Session cookies have `HttpOnly`, `Secure`, `SameSite`
- [ ] State-changing requests (POST/PUT/DELETE) have CSRF protection
- [ ] All user input validated server-side (type/length/format/range)
- [ ] Output is context-appropriately escaped (HTML/attribute/JS/URL)
- [ ] File uploads validate actual content type, size-limited, stored
      outside web-root, never executed
- [ ] Error responses don't leak stack traces, internal paths, or
      framework/library version info to the client
- [ ] Sensitive endpoints are rate-limited
- [ ] No secrets in code/git history - only in environment
      variables/secrets manager
- [ ] Security headers (CSP, HSTS, X-Frame-Options, etc.) are set and
      verified in production, not just local dev
- [ ] CORS is explicitly allowlisted, never `*` on authenticated endpoints
- [ ] Dependencies scanned for known vulnerabilities before this feature ships
- [ ] Logging captures auth events and access-control failures (without
      logging the sensitive data itself - e.g. log "failed login for user
      X" not the attempted password)

---

## Tool index

- trimstray/the-book-of-secret-knowledge (MIT): curated CLI, network, pentest and hardening tools with one-liners. Use it to pick a tool, then verify the tool's own docs before running it, and only against systems the user owns or is authorized to test.

## Verification discipline

Security guidance shifts - hashing-parameter recommendations roughly 10x
every few years as attacker compute grows, the OWASP Top 10 itself was
reshuffled significantly in the 2025 edition versus 2021, and new CVEs in
commonly-used libraries appear continuously. Before finalizing anything
security-critical (auth flow, payment handling, admin access), verify current
guidance against OWASP's live Cheat Sheet Series
(cheatsheetseries.owasp.org) rather than trusting fixed numbers indefinitely
 - the *principles* in this file (parameterized queries, least privilege, fail
closed, defense-in-depth) are stable; the *exact parameters* (hash iteration
counts, header values) are the part most likely to need a refresh over time.

This file makes a system genuinely well-defended by current industry
standards. It does not make a system unhackable - ongoing monitoring
(Part 0, A09), prompt patching (Part 10), and periodic re-verification
against this checklist are what keep that defense real over the life of the
project, not a one-time pass.


---

## PART 12: LEGAL & COMPLIANCE (GDPR, Cookie Consent, Data Privacy)

**Legal disclaimer:** This section is engineering implementation guidance only - 
not legal advice. Privacy laws are complex and jurisdiction-specific. Consult
qualified legal counsel for compliance decisions in your specific markets.

Directly relevant for stores that serve Gulf and potentially
EU-adjacent buyers - even a site operated from India that collects data from
EU/UK visitors falls under GDPR jurisdiction. Implement these as engineering
defaults regardless of exact current legal exposure; the cost of retrofitting
consent architecture is far higher than building it correctly from the start.

### 12.1: Cookie consent (GDPR + ePrivacy requirements)

Under GDPR + the EU ePrivacy Directive, **non-essential cookies require explicit
opt-in consent before being placed** - not opt-out, not implied consent from
continuing to browse. This includes:
- Analytics cookies (Google Analytics, Mixpanel, etc.) - always require consent
- Marketing/advertising cookies - always require consent
- Functional cookies that are strictly necessary for the service to work
  (session cookies, shopping cart) - do NOT require consent, but must be
  disclosed in the privacy policy

**What a compliant consent banner must include:**
- Clear description of cookie categories in plain language (not technical jargon)
- Accept All button - prominently displayed
- Reject All button - equally prominent, same visual weight as Accept (making
  reject harder to find than accept has been the basis for real enforcement fines)
- Manage Preferences option for granular control
- No pre-ticked checkboxes for non-essential categories

**What makes consent invalid (and has triggered real DPA enforcement):**
- Analytics scripts firing before consent is granted - this is the most common
  violation; scripts must be technically blocked until consent is received, not
  just "supposed to" be blocked
- Accept visually prominent, Reject buried in small text or extra clicks
- Dark patterns that make rejection harder than acceptance - regulators
  explicitly look for this
- Cookie walls ("pay or accept cookies") - only valid under very specific
  conditions (EDPB Opinion 08/2024)

**Technical implementation:**
```js
// Scripts must be blocked BEFORE consent - do not load analytics
// scripts in the HTML head unconditionally, even with cookieless mode
// Use a CMP that technically blocks scripts pre-consent

// After consent granted:
if (consent.analytics) {
  // dynamically load analytics script
  loadScript('https://www.googletagmanager.com/gtag/js?id=G-XXXX')
}

// Google Consent Mode v2 (mandatory for Google Ads/GA4 in EEA since March 2024)
gtag('consent', 'default', {
  analytics_storage: 'denied',
  ad_storage: 'denied',
  wait_for_update: 500
})
// Update after user grants consent
gtag('consent', 'update', {
  analytics_storage: 'granted'
})
```

**Consent record-keeping** - store what the user consented to, when, and under
which version of the consent notice. This record is what a DPA (Data Protection
Authority) asks for during an investigation. A CMP (Consent Management Platform)
handles this automatically - building a fully compliant custom consent system
from scratch is a significant engineering effort; use an established CMP
(Cookiebot, CookieHub, Consenteo, or similar) rather than hand-rolling.

### 12.2: DMARC progression (email anti-spoofing - connects to Part 9)

Part 9 already states SPF/DKIM/DMARC are required. The specific progression
that matters for implementation:

p=none → monitoring only, no enforcement - start here
generates reports showing what's failing without blocking anything
p=quarantine → failing messages go to spam - move here once reports show
legitimate mail is passing correctly
p=reject → failing messages are outright rejected - final target,
maximum anti-spoofing protection


**Never jump straight to `p=reject`** without going through `p=none` first - 
if legitimate mail (e.g. a third-party CRM sending on your behalf) isn't
properly aligned, `p=reject` will silently kill it. The IETF published
updated DMARC specification (RFC 9989) in May 2026 - verify current DNS
record syntax against the updated spec when implementing.

### 12.3: Privacy policy & terms of service (technical requirements)

These are legal documents - their exact content requires legal counsel, not
an engineering skill file. What engineering owns:

- **Privacy policy must be reachable from every page** - footer link at minimum;
  this is a GDPR requirement (Article 13/14 transparency obligation), not just
  a nice-to-have
- **Cookie policy** - either a separate page or a section in the privacy policy,
  listing every cookie category used, purpose, and duration
- **Data deletion requests** - GDPR grants users the right to request deletion
  of their personal data ("right to erasure," Article 17). Implement a mechanism
  (a contact form is sufficient for a small-scale site) and a process for
  actually fulfilling requests within 30 days
- **Data breach notification** - GDPR requires notifying the relevant DPA within
  72 hours of discovering a personal data breach. This connects directly to
  Part 9's logging/alerting requirements - without proper monitoring (`security.md`
  Part 0, A09), a breach may go undetected long enough to miss the notification
  window

### 12.4: What data to collect (data minimization principle)

GDPR Article 5(1)(c): collect only what is **adequate, relevant, and limited**
to what is necessary for the stated purpose. Engineering translation:

- Every form field is a data-collection decision - default to NOT collecting
  a field unless there is a specific, documented purpose for it
- Don't store data longer than needed - define and implement retention periods
  (e.g. order data: 7 years for tax compliance; session logs: 90 days; abandoned
  cart data: 30 days)
- Log files that capture IP addresses are personal data under GDPR - anonymize
  or truncate IPs in logs after the operational purpose is served
- **Payment data** - never store raw card numbers (already covered in
  `ecommerce.md` Part 1 via tokenization). Store only what the payment gateway's
  token system requires for refunds/repeat billing.

### 12.5: Indian data law context (DPDPA 2023)

India's Digital Personal Data Protection Act 2023 (DPDPA) is now in effect - 
relevant for domestic operations (a store serving buyers in its home country). Key
engineering-relevant requirements:

- Explicit consent required before processing personal data - similar consent
  architecture to GDPR, though with different specifics
- Data localisation requirements for certain sensitive data categories - 
  verify with legal counsel whether the specific data types processed fall
  under localisation obligations
- Data Principal rights (Indian equivalent of GDPR's data subject rights) - 
  users can request access, correction, and deletion of their data

The DPDPA is newer and enforcement guidance is still developing - treat it as
requiring a similar consent-architecture and data-minimization standard to
GDPR, and monitor for implementation rules as they are issued.

### 12.6: Compliance pre-launch checklist

- [ ] Cookie consent banner technically blocks non-essential scripts pre-consent
      (verify with browser devtools - check Network tab before accepting cookies)
- [ ] Reject All button same visual prominence as Accept All
- [ ] Consent records stored (what, when, which version)
- [ ] Privacy policy linked from every page footer
- [ ] Cookie policy lists every cookie category, purpose, and duration
- [ ] Google Consent Mode v2 configured for any Google tags (mandatory for EEA
      since March 2024)
- [ ] Data deletion request mechanism exists and is operational
- [ ] SPF, DKIM, DMARC configured and aligned - DMARC at least at `p=none`
      with aggregate reports going to a monitored address
- [ ] Log anonymization/retention policy defined and implemented
- [ ] No raw card data stored (tokenization via payment gateway only)
- [ ] Breach notification process documented (who to notify, 72-hour window)