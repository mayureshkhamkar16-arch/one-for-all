---
name: django-security-hardening
description: Harden a Django deployment with secure settings, CSRF, auth, headers, secrets and dependency checks; use before launching or auditing a Django app.
category: backend
triggers: [django security, django hardening, csrf, django settings, check deploy, django auth, secure django]
agents: [security-master, red-team-self, code-review-jury]
---
# Django security hardening

A Django app that passes the deploy check, uses safe defaults for cookies, headers and auth, and keeps secrets out of code.

## When to use
- Before the first production deploy of a Django app.
- During a security review or after a penetration test finding.
- After upgrading Django major versions.

## Steps
1. Run `python manage.py check --deploy --settings=config.settings.prod` and fix every warning.
2. Core settings in production:
```python
DEBUG = False
ALLOWED_HOSTS = ["api.example.com"]
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")  # only behind a trusted proxy
CSRF_TRUSTED_ORIGINS = ["https://app.example.com"]
```
3. Start HSTS with a short `SECURE_HSTS_SECONDS` (for example 3600), confirm HTTPS works everywhere, then raise it.
4. Keep `SecurityMiddleware`, `CsrfViewMiddleware` and `XFrameOptionsMiddleware` enabled with their defaults. Never add `@csrf_exempt` to cookie-authenticated views.
5. Passwords: keep `AUTH_PASSWORD_VALIDATORS`, prefer Argon2 by listing `Argon2PasswordHasher` first in `PASSWORD_HASHERS` (requires `argon2-cffi`). Add rate limiting or lockout on login.
6. Authorization: check object ownership in every queryset (`Order.objects.filter(owner=request.user)`), not only `login_required`. In DRF set default `permission_classes` to `IsAuthenticated`.
7. Never build SQL with string formatting in `raw()` or `extra()`; pass `params`. Never mark user input `mark_safe` or use `|safe` on it.
8. Add a Content Security Policy (built in since Django 6.0: `ContentSecurityPolicyMiddleware` with the `SECURE_CSP` setting; on older versions use a maintained middleware) and set `SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"`.
9. Move the admin to a non-default path, require staff 2FA, and restrict by network where possible.
10. Scan dependencies in CI with `pip-audit` and pin versions with hashes. Subscribe to Django security releases and patch within days.
11. Serve user uploads from a separate domain or object storage, validate type and size, and never execute or serve them as HTML.

## Checks (done when)
- `check --deploy` reports no issues for production settings.
- An external header scan shows HSTS, `X-Content-Type-Options: nosniff`, frame denial and a CSP.
- `DEBUG=False` verified in the running container, and a 500 shows a generic page.
- Every queryset in views scopes by the current user or tenant where data is private.
- `pip-audit` passes with no known vulnerable packages.

## Pitfalls
- Setting `SECURE_PROXY_SSL_HEADER` when not behind a proxy that strips the header, letting clients spoof HTTPS.
- `ALLOWED_HOSTS = ["*"]` in production, enabling host header attacks on password reset links.
- Logging full request bodies, leaking passwords and tokens; scrub sensitive fields.
- Committing `.env` or a default `SECRET_KEY`; rotate immediately if it was ever public.
- Jumping straight to long HSTS with preload before all subdomains serve HTTPS.
