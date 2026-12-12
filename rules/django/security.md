# Django: security
Load with rules/django.md when the task touches security.

## Do
- Load `SECRET_KEY`, database passwords and API keys from the environment (`os.environ["DJANGO_SECRET_KEY"]` or `django-environ`), never from committed settings.
- Set `DEBUG = False` and an explicit `ALLOWED_HOSTS` list in production.
- Turn on HTTPS settings: `SECURE_SSL_REDIRECT = True`, `SESSION_COOKIE_SECURE = True`, `CSRF_COOKIE_SECURE = True`, `SECURE_HSTS_SECONDS = 31536000`, `SECURE_HSTS_INCLUDE_SUBDOMAINS = True`.
- Set `SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")` only when the proxy strips that header from clients.
- Keep `CsrfViewMiddleware` on; use `{% csrf_token %}` in forms and `@csrf_exempt` only on webhook views that verify a signature.
- Use the ORM or parameterized `raw()`/`cursor.execute(sql, [param])`; never format values into SQL strings.
- Validate input with forms or DRF serializers and call `is_valid(raise_exception=True)` before using data.
- Check object ownership in every queryset: `Order.objects.filter(owner=request.user)` instead of `Order.objects.get(pk=pk)`.
- Set DRF defaults to deny: `DEFAULT_PERMISSION_CLASSES = ["rest_framework.permissions.IsAuthenticated"]`.
- Keep `AUTH_PASSWORD_VALIDATORS` on and use Argon2 by adding `Argon2PasswordHasher` first in `PASSWORD_HASHERS`.
- Rate limit login and password reset with `django-ratelimit` or DRF throttling (`DEFAULT_THROTTLE_RATES`).
- Validate uploads: check size, extension and content type, store them outside the code tree, and serve them from a separate domain or with `Content-Disposition: attachment`.

## Avoid
- `mark_safe`, `|safe` or `format_html` misuse on user input. Let auto-escaping work, or sanitize with `nh3` or `bleach` first.
- `extra()` and `RawSQL` with string formatting. Use expressions, `Q` objects or params.
- `fields = "__all__"` on ModelForms and serializers. List fields explicitly to stop mass assignment.
- Exposing the admin at `/admin/` with weak passwords. Move the URL, require 2FA, and restrict by IP or VPN when possible.
- `pickle` for session or cache data from untrusted sources. Keep the default JSON session serializer.

## Check
- `python manage.py check --deploy --settings=config.settings.production` reports no warnings.
- `bandit -r . -x ./tests` and `pip-audit` report no high findings.
- A test logs in as user A and requests user B's object; it must get 404 or 403.
