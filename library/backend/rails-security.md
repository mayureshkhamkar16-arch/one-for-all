---
name: rails-security
description: Secure Rails apps against injection, XSS, CSRF, IDOR and mass assignment, with safe config, secrets and dependency scanning; use before launch or audit.
category: backend
triggers: [rails security, brakeman, csrf rails, strong parameters, rails hardening, bundler audit, rails xss]
agents: [security-master, red-team-self, code-review-jury]
---
# Rails security hardening

A Rails app with secure defaults kept on, authorization on every record, no unsafe SQL or HTML, and automated scanners in CI.

## When to use
- Before launching a Rails app or major feature.
- During security review or after a pentest report.
- When upgrading Rails versions.

## Steps
1. Run Brakeman in CI (`bundle exec brakeman --no-pager`, fail on new warnings) and `bundle exec bundler-audit check --update` or another gem vulnerability scanner.
2. Production config: `config.force_ssl = true`, `config.consider_all_requests_local = false`, a correct `config.hosts` allowlist, and log filtering of secrets via `config.filter_parameters` (defaults include password, token, secret).
3. Keep `protect_from_forgery` (on by default in `ActionController::Base`); only API controllers using token auth skip it.
4. Strong parameters on every create and update; never permit `:role`, `:admin` or foreign keys the user should not set.
5. Authorization: scope finds through the current user or tenant (`current_user.orders.find(params[:id])`), and use a policy library (Pundit, Action Policy) with a check that every action called `authorize`.
6. SQL: use hash conditions or placeholders (`where("total > ?", min)`). Never interpolate params into `where`, `order`, `pluck` or `find_by_sql`; allowlist sort columns.
7. XSS: ERB escapes by default; avoid `html_safe` and `raw` on user content; sanitize with `sanitize(html, tags: [...])` when HTML is required. Configure the CSP in `config/initializers/content_security_policy.rb`.
8. Sessions and cookies: cookie store is signed and encrypted; set `secure`, `httponly` and `same_site: :lax`. Rotate `secret_key_base` if it ever leaked.
9. Passwords with `has_secure_password` (bcrypt); rate limit login with Rails 8 `rate_limit` in controllers or Rack::Attack.
10. File uploads via Active Storage: validate content type and size, serve via signed and expiring URLs, and never render uploaded HTML or SVG inline from the app domain.
11. Redirects: avoid `redirect_to params[:url]`; allowlist hosts or use `allow_other_host: false` (default in Rails 7+).

## Checks (done when)
- Brakeman and the gem audit run in CI with no unreviewed warnings.
- IDOR tests prove users cannot access other users' records by id.
- No `html_safe` or `raw` on user-controlled strings.
- Production responses send HSTS and CSP headers.
- Sensitive params are filtered in logs.

## Pitfalls
- `params.permit!` permitting everything for convenience.
- `order(params[:sort])` SQL injection through sort fields.
- Leaving `config.hosts` cleared in production, enabling host header attacks.
- Using `skip_before_action :verify_authenticity_token` on cookie-session controllers.
- Committing `config/master.key`; it decrypts all credentials.
