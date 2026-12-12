---
name: auth-and-sessions
description: Implements or reviews login, password storage, MFA and session handling with current standards so accounts resist stuffing, theft and fixation.
category: security
triggers: [authentication, login security, password hashing, session management, secure cookies, mfa, passkeys, jwt sessions, session fixation]
agents: [security-master, backend-data-master, code-review-jury]
---
# Authentication and sessions

Sign-in, password storage, multi-factor and session handling that follow current guidance and survive credential stuffing, session theft and account takeover attempts.

## When to use
- Building login, signup, password reset or MFA.
- Choosing between server sessions and tokens.
- Reviewing an inherited auth system or a framework migration.
- After an account takeover report or a spike in failed logins.

## Steps
1. Prefer a well-maintained identity provider or framework auth module over custom code. Custom code still needs every step below.
2. Store passwords with Argon2id (a common minimum: memory 19 MiB, iterations 2, parallelism 1) or bcrypt with cost 10 or higher. Never use plain SHA or MD5. Use the library's verify function, which is constant time.
3. Password policy: minimum length 8 when used with MFA and 15 or more when it is the only factor, allow at least 64 characters, no composition rules, block known-breached passwords (for example via a k-anonymity range lookup).
4. Offer MFA: passkeys (WebAuthn) or TOTP first, SMS only as fallback. Store recovery codes hashed.
5. Sessions: random ID of at least 128 bits from a CSPRNG, stored server-side; regenerate the ID on login and privilege change; invalidate on logout and password change.
6. Cookies:
   ```
   Set-Cookie: __Host-session=<id>; Path=/; Secure; HttpOnly; SameSite=Lax
   ```
7. Timeouts: idle timeout (for example 30 minutes for sensitive apps) and an absolute lifetime; re-authenticate before changing email, password, MFA or payout details.
8. If using JWTs: pin the algorithm, verify `iss`, `aud`, `exp`; keep access tokens short (minutes); rotate refresh tokens and detect reuse; keep a revocation path.
9. Password reset: single-use, random token stored hashed, expires in under an hour, same response whether or not the email exists.
10. Throttle by account and by IP, add bot checks after repeated failures, and alert on many accounts failing from one source.
11. Log sign-in, failure, MFA change and session revocation events with user, IP and user agent.

## Checks (done when)
- Password hashes use Argon2id or bcrypt with documented parameters.
- Session ID changes after login; old ID is rejected.
- Logout and password change revoke existing sessions server-side.
- Cookies carry Secure, HttpOnly and SameSite, and the `__Host-` prefix where possible.
- Login and reset endpoints are rate limited and do not reveal whether an account exists.
- MFA is available, and required for admin roles.

## Pitfalls
- Storing JWTs in localStorage, where any XSS can read them.
- Long-lived access tokens with no way to revoke them.
- Different error messages or response times for "no such user" and "wrong password".
- Reset links that stay valid after use or after a password change.
- Locking accounts permanently after failures, which lets attackers lock out real users; use backoff instead.
