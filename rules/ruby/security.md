# Ruby: security
Load with rules/ruby.md when the task touches security.

## Do
- Whitelist params: `params.require(:user).permit(:name, :email)`, or `params.expect(user: [:name, :email])` on Rails 8.
- Query with hash conditions or placeholders: `where(email: email)`, `where("name LIKE ?", "#{sanitize_sql_like(q)}%")`.
- Let views auto-escape; use `sanitize(html, tags: %w[b i a p])` for rich text.
- Keep `protect_from_forgery with: :exception` and `csrf_meta_tags` in the layout.
- Set `config.force_ssl = true` in production.
- Store passwords with `has_secure_password` (bcrypt).
- Keep secrets in `bin/rails credentials:edit`; supply `RAILS_MASTER_KEY` from the environment.
- Compare tokens with `ActiveSupport::SecurityUtils.secure_compare`; generate them with `SecureRandom.urlsafe_base64(32)`.
- Run commands in multi-argument form: `system("convert", src, dst)` or `Open3.capture3("git", "log", ref)`.
- Keep `raise_on_open_redirects` on and never pass `allow_other_host: true` with user input.
- Rate-limit sensitive actions with Rails 7.2 `rate_limit to: 10, within: 3.minutes` or `rack-attack`.
- Add secrets and tokens to `config.filter_parameters`.
- Define a Content-Security-Policy in `config/initializers/content_security_policy.rb`.

## Avoid
- `params.permit!`. List each permitted key.
- `send(params[:action_name])`, `constantize` or `public_send` on input. Map input to an allowlist.
- `html_safe` or `raw` on user content.
- `Marshal.load` or `YAML.unsafe_load` on untrusted data. Use JSON or `YAML.safe_load`.
- `render inline:` with interpolated input.

## Check
- `bundle exec brakeman -q -w2`
- `bundle exec bundler-audit check --update`
- `bundle exec rubocop --only Security`
