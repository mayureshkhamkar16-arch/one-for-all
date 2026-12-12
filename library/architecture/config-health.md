---
name: config-health
description: Validates application configuration with a typed schema at startup, checks environment parity and detects drift; use when config errors cause outages.
category: architecture
triggers: [config validation, environment variables, env parity, config drift, missing env var, startup check, settings schema]
agents: [devops-master, observability-watchdog, security-master]
---
# Keep configuration healthy

Every setting is declared once with a type and default, validated when the process starts, documented, and consistent across environments, so bad config fails fast in deploy instead of at 3 a.m.

## When to use
- Outages or failed deploys were caused by a missing or mistyped setting.
- Environments (dev, staging, production) behave differently for unclear reasons.
- Nobody knows which environment variables a service actually needs.
- Secrets and plain config are mixed in the same files.

## Steps
1. Declare all settings in one typed module using your stack's schema tool (for example pydantic-settings, zod, envalid, Spring `@ConfigurationProperties` with validation). Each entry has a name, type, default or "required", and a one-line description.
2. Validate at startup and exit non-zero with a clear message listing every invalid or missing key. Do not lazily read env vars deep in the code.
   ```ts
   const Env = z.object({ DATABASE_URL: z.string().url(), PORT: z.coerce.number().int().default(8080) });
   export const env = Env.parse(process.env); // throws with all issues at boot
   ```
3. Separate secrets from config: secrets come from a secret manager or injected env vars, are marked secret in the schema, and are never logged or echoed in error messages.
4. Generate `.env.example` (names, safe placeholders, descriptions) from the schema, and fail CI if it differs from the committed file.
5. Parity check: compare the set of keys defined per environment (deploy manifests, platform settings) against the schema; report missing and unknown keys. Run it in CI before deploy.
6. Readiness: the health or readiness endpoint verifies critical dependencies built from config (database reachable, required buckets exist) and reports which check failed without exposing values.
7. Drift detection: config lives in version control or infrastructure code; a scheduled job compares the live environment with the declared state and alerts on differences.
8. Log a redacted config summary at startup (keys and non-secret values, plus a hash of the full config) to compare instances quickly.
9. Changes to production config go through the same review and rollout as code, with a rollback path.

## Checks (done when)
- Starting the service with a missing required key exits immediately with a message naming that key.
- `.env.example` matches the schema and CI enforces it.
- The parity check reports zero missing keys for every environment.
- No secret value appears in logs, error output or the health endpoint (tested with a fake secret).
- Live config drift produces an alert.

## Pitfalls
- Defaults that are safe in dev but dangerous in production (debug on, permissive CORS): require explicit values for those in production.
- Reading `process.env` or `os.environ` all over the code: centralise access in the config module.
- Treating empty strings as valid values: validate non-empty where required.
- Putting secrets in `.env.example` or test fixtures: use placeholders like `<API_KEY>`.
- Changing production settings by hand in a console: drift becomes invisible. Declare them in code.
