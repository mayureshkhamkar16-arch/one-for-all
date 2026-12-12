# Common rules (every language, every stack)

Hard rules. Any pack under `rules/<lang>.md` may tighten these but never loosen them.

## Correctness

- Every change ships with a test when the logic is non-trivial. The triad is happy, empty, max-n.
- No silent catches. Log and re-raise, or handle with a specific action.
- No comparing floats with `==`. Use an epsilon.
- No time-of-check vs time-of-use. Lock or use transactional operations.

## Security

- No secrets in code, repos, URLs, logs, screenshots, or client bundles.
- Validate at every trust boundary: user input, external API response, file upload, environment variable.
- Parameterised queries, no string concatenation into SQL, shell, or HTML.
- Authentication on every write path. Authorisation on every read path that returns someone else's data.
- Rate limit every endpoint reachable without auth.
- Headers: CSP, HSTS, Referrer-Policy, Permissions-Policy, X-Content-Type-Options, X-Frame-Options.
- Never disable TLS verification "temporarily".
- Secrets rotate on every incident touch.

## Performance

- State the Big-O before writing a non-trivial loop (reference 23).
- No N+1 in ORMs. Use eager loading, batch IN, or a single JOIN.
- EXPLAIN every query that touches a user-sized table.
- Cache only after measuring. Cache keys include the version or the dependency.
- Measure, then optimise. No optimisation without a number.

## Git

- One concern per commit. Explain the why in the body.
- Commit messages in the imperative: "Add", "Fix", "Refactor", not "Added" or "Adding".
- Never force-push to a protected branch. Never commit the working tree of a fellow worker.
- Keep the branch name short and kebab-case: `claude/<topic>`.
- PR titles under 70 characters; the body carries detail.
- Never commit generated files that are not reproducible.

## Testing

- Unit tests for pure logic, integration tests for IO, end-to-end for the three top user paths.
- Every bug fix lands with the regression test that fails without the fix.
- No sleep-based tests. Use deterministic clocks or fakes.
- No shared mutable state across tests.
- Flaky test is a bug. Quarantine and fix or delete; never let it run as flaky in CI.

## Error handling

- Return structured errors at service boundaries (RFC 9457 problem+json or equivalent).
- Never swallow. Never return `null` for an error. Never log and continue in a mutation path.
- Retry only idempotent calls. Use exponential backoff with jitter.
- Fail closed on auth, fail open only when the business says so and the log has an alert.

## Logging

- One line per log, structured key-value or JSON.
- Include request id, user id (never PII beyond that), route, latency, outcome.
- No secrets, no tokens, no raw bodies on PII endpoints.
- Retention policy declared per environment.

## Dependencies

- Verify every dependency exists and is maintained before adding it (reference 18).
- Pin exact versions in the lockfile. Review every new transitive dependency.
- Run `audit` on every CI run; CVEs fail the build until triaged.
- Never add a dependency for a few lines of code.

## Config and secrets

- All config from environment variables.
- Commit `.env.example`, never `.env`.
- Use a secrets manager in production: Vault, AWS Secrets Manager, GCP Secret Manager, 1Password Secrets Automation.

## Comments

- Comments explain why, never what. Delete any comment that restates the code.
- A `shortcut:` comment flags deferred work with the trigger that upgrades it.
- Public API methods have a one-line docstring that names the input, the output, and the error shape.

## Accessibility

- WCAG 2.2 AA minimum.
- Keyboard-reachable every interactive element. Visible focus state.
- Alt text on every meaningful image. Empty alt for decoration.
- Semantic HTML first; ARIA only to patch a gap.
- Reduced motion honoured on every animation.

## Data

- Migrations are forward-only and reversible with a separate migration.
- Never drop a column without a two-release deprecation window.
- Every table has a primary key and an index for every WHERE clause that runs more than once per hour.
- Foreign keys enforced, cascade behaviour declared.

## Deploys

- Changes behind a flag. Rollout gradual: 1%, 10%, 50%, 100%.
- Rollback path written and tested before the push.
- Health check green for 10 minutes before the next step.
- One changed service per deploy window when the change is risky.
