---
name: devops-deployment
description: "Industry-standard DevOps, CI/CD, and deployment reference - pipeline stages, environment strategy, deployment patterns (blue-green, canary, rolling), rollback discipline, and platform-specific guidance for Vercel/Node/cPanel-Hostinger stacks. Use when setting up a build pipeline, configuring environments, deploying an app, or making a release-process decision."
---

DevOps / CI-CD / Deployment Master Reference

Companion to `backend-architecture.md` (what's being deployed) and
`security-master:references/appsec/00-guide.md` (secrets management, dependency scanning - both directly
enforced inside the pipeline this file defines). This file covers how code
gets from a commit to running safely in production, repeatably.

---

## PART 1: THE PIPELINE (CI stages, in order)

```
Commit & Lint → Build & Compile → Test Suite → Security Scan → Deploy
```

**Each stage is a gate.** If linting fails, tests don't run. If tests fail,
security scans don't run. If security scans fail, deployment doesn't
happen. This fail-fast ordering saves compute and gives the fastest
possible feedback to whoever pushed the change - don't run expensive stages
before cheap ones that would have caught the problem first.

### 1.1: Stage breakdown

| Stage | What runs | Why here |
|---|---|---|
| **Commit & Lint** | Type checking, ESLint/Prettier (or language equivalent), commit-message linting | Cheapest checks, catch syntax/style issues before anything expensive runs |
| **Build & Compile** | Actual build, container image build if applicable, artifact generation | Confirms the code actually compiles/bundles before spending time testing it |
| **Test Suite** | Unit tests, integration tests, E2E tests | Confirms behavior is correct |
| **Security Scan** | SAST (static analysis), dependency/secret scanning (`security-master:references/appsec/07-supply-chain-and-js-frameworks.md`) | Confirms nothing insecure ships - no longer optional in 2026, supply-chain attacks (Log4j-class incidents) made this standard practice |
| **Deploy** | Staging first, then production (Part 3) | Only after everything above passes |

### 1.2: Build once, deploy anywhere

**Produce one build artifact per commit, then promote that same artifact
through QA → staging → production** - never rebuild for each environment.
Rebuilding per environment breaks the guarantee that what was tested is
what ships (subtly different dependency resolution, different build-time
environment variables baked in, etc. can produce a different artifact each
time). Tag artifacts with the Git commit SHA at minimum, so any
production build is traceable back to exact source.

### 1.3: Example GitHub Actions structure (GitHub Actions is the dominant
2026 CI/CD platform - deep GitHub integration, no external system to manage,
free for public repos)

```yaml
name: CI Pipeline
on:
  pull_request:
    branches: [main, develop]
  push:
    branches: [main]

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true   # cancel superseded runs on new pushes - saves compute

jobs:
  lint:
    name: Lint & Type Check
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm ci
      - run: npm run lint
      - run: npm run typecheck

  test:
    needs: lint
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm ci
      - run: npm test

  security:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - run: npm audit --audit-level=high
      # or Snyk/Dependabot equivalent - see security-master:references/appsec/07-supply-chain-and-js-frameworks.md
```
`concurrency` + `cancel-in-progress` is a small but real efficiency win - 
if someone pushes twice quickly, the first (now-superseded) run cancels
instead of burning compute on a result nobody needs.

---

## PART 2: ENVIRONMENT STRATEGY

### 2.1: Minimum three environments

```
Development (local)  →  Preview/Staging  →  Production
```
- **Development** - local machine, developer's own database/config
- **Preview/Staging** - mirrors production as closely as practical, used
  for QA and final verification before release
- **Production** - live, real users, real data

**Never point a preview/staging environment at the production database.**
This is a specific, common, serious mistake - staging environment
variables must reference a staging/test database and staging-scoped
third-party credentials (payment gateway test keys, not live keys), never
production resources.

### 2.2: Environment variables (the discipline, not just the mechanism)

- Every variable is scoped explicitly to the environment(s) it applies to
 - a variable set for Production should not silently leak into a Preview
  build, and vice versa
- **Never commit `.env` files** - verify `.gitignore` includes them before
  the first commit, not after (`security-master:references/appsec/06-secrets-database.md`)
- Changes to environment variables do **not** retroactively apply to
  already-built deployments - a new value takes effect on the *next*
  deployment/build. This is a *feature*, not a bug: it's what makes
  rollbacks predictable (Part 4) - an old deployment keeps running with the
  exact variable values it was built with, so rolling back to it restores
  exact prior behavior.
- Mark genuinely sensitive values (API secrets, DB credentials, signing
  keys) with any "sensitive"/encrypted flag the platform provides - this
  typically prevents the value from being read back later even by someone
  with dashboard access, which matters for credential hygiene
- **If a secret is ever exposed unmarked/in a log/in a client-readable
  bundle, rotate it immediately** - this is the same non-negotiable rule as
  `security-master:references/appsec/06-secrets-database.md`; a secret that was ever exposed is treated as
  compromised regardless of whether it's since been "fixed"

### 2.3: Platform-specific: Vercel (primary deployment target for this stack)

- Vercel provides three built-in environments: **Production**, **Preview**,
  **Development** - Production deploys from the configured production
  branch (commonly `main`); Preview auto-deploys every other branch and
  every pull request; Development only populates a local `.env.local` via
  `vercel env pull`
- Every push to a non-production branch, and every PR, gets an automatic
  preview deployment with its own URL - use this for stakeholder review
  before merging, not just automated CI
- `vercel env pull` downloads environment variables into `.env.local`,
  which is gitignored by default in Next.js and most frameworks - don't
  manually maintain a separate local `.env` that can drift out of sync
- **Promoting a deployment to production** re-uses the exact already-built
  artifact and re-points production traffic at it - this is the "build
  once, deploy anywhere" principle (Part 1.2) applied concretely: a preview
  build that's been verified can be promoted directly rather than
  triggering a fresh production build from source
- Connect a real error-monitoring tool (Sentry or equivalent) - Vercel's
  own logging covers deployment/build status well, but real-time
  application error tracking with stack traces needs a dedicated tool
- Set spend/budget alerts - Vercel's pricing is consumption-based
  (function invocations, bandwidth, edge middleware executions); a traffic
  spike or an inefficient function can escalate cost faster than expected,
  and a budget alert means finding out from an email rather than a billing
  surprise

### 2.4: Platform-specific: PHP/MySQL on Hostinger/cPanel (common shared-hosting stack)

- No native preview-deployment equivalent to Vercel - approximate it with a
  **staging subdomain** (`staging.example.com`) pointed at a separate
  directory and a separate (non-production) database, manually or via a
  deploy script
- Deploy via Git-based deployment where cPanel supports it (Git Version
  Control feature), or an SFTP/rsync-based deploy script run from CI - 
  avoid manual FTP upload of changed files as the deployment mechanism,
  since it has no audit trail and is easy to desync from what's actually in
  version control
- Environment-specific config (DB credentials, API keys) should live
  outside the web-root and outside version control - a `.env`-style file
  read by PHP, or cPanel's environment variable support if the hosting
  plan provides it - never hardcoded directly in a committed PHP config file
- Database migrations on a shared-hosting MySQL setup still deserve the
  same discipline as Part 8 of `architecture-master:references/backend-data/00-guide.md` - forward-only, tested against
  a staging copy first, no manual untracked schema changes made directly in
  phpMyAdmin without a corresponding migration file recording the change

---

## PART 3: DEPLOYMENT PATTERNS

| Pattern | How it works | Use when |
|---|---|---|
| **Rolling update** | Gradually replaces old instances with new ones | Default for most stateless applications |
| **Blue-green** | New version ("green") deployed fully alongside the old ("blue"), then traffic switches all at once | When an instant, clean cutover (and instant rollback by switching back) matters more than gradual exposure |
| **Canary** | New version deployed to a small subset of users/servers first, expanded gradually if healthy | When you want real production signal on the new version before full exposure - the safest pattern for high-risk changes |

For a serverless/Vercel-style deployment, the platform's own preview →
promote-to-production flow (Part 2.3) is effectively a manual blue-green
pattern - the "green" (new) version is fully live at a preview URL before
traffic is deliberately switched to it.

### 3.1: Deploy through stages, even without full automation

Even without a fully automated continuous-deployment pipeline, deploy
through explicit stages - dev → staging → production - with a manual
approval gate before production if the team/regulatory context calls for
it. **True continuous deployment** (every change that passes all automated
checks ships to production automatically, no human gate) is increasingly
common but not mandatory - a manual approval step before production is a
legitimate, common choice, especially for smaller teams or
higher-consequence changes (payment/inventory-affecting code).

---

## PART 4: ROLLBACK & INCIDENT RESPONSE

### 4.1: Every deployment strategy must include a recovery plan - this is not optional

"No rollback plan" is one of the most commonly cited real-world CI/CD
failure modes. Define the rollback mechanism *before* you need it, not
during an incident.

- **Fixed, immutable deployments** (Part 1.2, "build once") make rollback
  predictable - rolling back means re-pointing traffic/promoting a
  previous known-good artifact, not attempting to reverse-apply code
  changes live
- Automated rollback triggers: wire monitoring (Part 5 concept, shared with
  `backend-architecture.md` Part 5 observability) to auto-trigger a
  rollback on a sudden error-rate spike or failed post-deployment health
  check - don't rely solely on a human noticing
- **Database migrations are the hard part of rollback** - code can roll
  back to a previous artifact instantly; a destructive schema change
  generally cannot be un-run cleanly. This is exactly why `architecture-master:references/backend-data/00-guide.md`
  Part 8 mandates forward-only, additive-first migrations gated by feature
  flags - it makes the *code* rollback-safe even when the *schema* isn't
  trivially reversible

### 4.2: Emergency/hotfix path

Maintain a separate, expedited path for critical hotfixes that bypasses
non-essential approval steps while still running the security scan stage
(Part 1.1) - speed for a genuine production emergency should never come at
the cost of skipping the check that would catch shipping a *second*,
worse problem while fixing the first.

### 4.3: Post-incident

If a production deployment fails or causes degradation: trigger the
rollback immediately to restore service first, diagnose the root cause in a
non-production environment second. Don't debug live in production while
users are actively affected if a known-good rollback target exists.

---

## PART 5: SECURITY IN THE PIPELINE (DevSecOps - enforced automatically, not a manual review step)

This section is the CI/CD-specific application of `security-master:references/appsec/00-guide.md` - the
practices exist there in detail; this is where they get *enforced*
mechanically:

- **Never hardcode secrets in pipeline YAML/config** - use the CI
  platform's own secrets store (GitHub Actions Secrets, etc.), referenced
  by name, never pasted as a literal value anywhere in a committed file
- **Dependency/vulnerability scanning runs as a pipeline stage** (Part 1.1)
 - not a quarterly manual review; `security-master:references/appsec/07-supply-chain-and-js-frameworks.md`'s dependency
  scanning discipline is enforced here, automatically, on every push
- **Secret scanning** - scan the diff of every commit/PR for
  accidentally-committed credentials (many CI platforms and GitHub itself
  offer this natively) - catching a leaked secret in the PR before merge is
  far cheaper than rotating a credential that's already been live in git
  history (`security-master:references/appsec/06-secrets-database.md`)
- Production deployments require **environment protection rules** - a
  dedicated production environment configuration with required reviewers
  and branch protections, so a production deploy can't happen from an
  arbitrary branch by an arbitrary contributor without the intended gate

---

## PART 6: COMMON PIPELINE FAILURE MODES (avoid these specifically)

- **Rebuilding artifacts per environment** - breaks the "build once" 
  guarantee (1.2); a subtly different artifact ships to production than
  what was actually tested in staging
- **No rollback plan** - covered in Part 4; the most commonly cited
  real-world CI/CD gap
- **Hardcoded secrets** - in YAML, in code, anywhere outside the
  platform's secrets mechanism
- **Manual environment configuration** - causes the classic "works on
  staging, breaks in production" problem when an environment's actual
  config silently drifts from what's documented/intended; environment
  config should be defined declaratively (IaC-style, or at minimum a
  checked-in config template) wherever the platform allows it
- **Long-running builds** - if a build/test cycle takes 40+ minutes,
  developers stop committing frequently, which defeats the point of
  continuous integration; keep the fast-feedback stages (lint, unit tests)
  genuinely fast, and consider parallelizing or moving only the slowest
  tests (full E2E suites) to a less blocking stage
- **Treating staging as optional** - skipping straight from local dev to
  production deployment removes the one environment specifically designed
  to catch environment-specific issues before real users see them

---

## PART 7: CONNECTION TO THE OTHER SKILL FILES

- What gets deployed (the backend's actual structure) is defined in
  `backend-architecture.md`
- The database migrations that run as part of a deployment follow
  `architecture-master:references/backend-data/08-migrations-and-orms.md`'s forward-only discipline
- Every security practice enforced in this pipeline (secrets, dependency
  scanning, no hardcoded credentials) is defined in full in `security-master:references/appsec/00-guide.md`
- Frontend build/deploy specifics (asset optimization, CDN, image
  formats) connect to the performance discipline in `design-master.md`
  and `seo-master.md` Part 1.3 (SSR/SSG for crawlability)

---

## Verification discipline

Platform-specific mechanics (Vercel's exact environment-variable UI flow,
GitHub Actions' exact YAML syntax and pricing tiers, cPanel's Git
integration availability on a specific hosting plan) change over time and
vary by hosting plan/tier - verify against the platform's current
documentation before treating a specific command or UI flow in this file as
guaranteed accurate at the moment of use. The underlying discipline
(fail-fast staged pipeline, immutable build-once artifacts, forward-only
migrations, mandatory rollback plan, staging never pointed at production
data) is stable and platform-independent - that's the part to hold onto
even as exact tool mechanics shift.