---
name: platform-factory
description: Builds golden-path templates that create new services with build, deploy, observability and security preset; use for repeatable service creation.
category: architecture
triggers: [golden path, service template, platform engineering, scaffolding, internal developer platform, new service template, paved road]
agents: [devops-master, ci-pipeline, observability-watchdog]
---
# Build a platform factory for new services

A maintained template and one command that create a new service already wired for CI, deployment, logging, metrics, tracing, secrets and ownership, so teams start from a safe default instead of copying an old repo.

## When to use
- Teams create new services or apps several times a quarter.
- Each service has a different CI setup, logging format or deploy method.
- Security or compliance baselines are applied by hand and often forgotten.
- Onboarding a service to production takes weeks.

## Steps
1. Survey the last five to ten services: list what every one needed (CI, container build, deploy manifests, health checks, logging, metrics, tracing, secret access, alerts, runbook, ownership). That list is the template scope.
2. Choose one golden path per runtime you support (for example one for a typed web service, one for a worker). Do not template every possible stack.
3. Build the template repository with placeholders (`{{service_name}}`, `{{owner_team}}`) using a scaffolding tool your org already uses (for example Cookiecutter, Copier, Yeoman, or a developer portal's template feature).
4. Include in the template:
   - CI pipeline: lint, test, build, dependency and container scanning, publish image.
   - Deploy config for your platform (Kubernetes manifests or Helm chart, or serverless config) with resource limits and liveness and readiness probes.
   - Structured JSON logging, a `/healthz` endpoint, metrics endpoint, OpenTelemetry tracing setup.
   - Secrets loaded from the secret manager, never from files in the repo.
   - `CODEOWNERS`, `README.md`, `CONTEXT.md`, runbook skeleton, default alerts.
5. Provide one entry command or portal form that renders the template, creates the repository, registers it in the service catalogue and runs the first pipeline.
6. Make the generated service deploy to a non-production environment on the first run, end to end, as the template's acceptance test.
7. Version the template. Support updating existing services (Copier, for example, supports template updates) or publish upgrade notes per version.
8. Measure: time from "create" to first production deploy, number of services on the latest template version, template-related support requests.
9. Treat the platform as a product: a named owner team, a changelog, and feedback sessions with service teams.

## Checks (done when)
- One command creates a service that passes CI and deploys to a test environment without manual edits.
- Generated services have health checks, structured logs, metrics, tracing and owner metadata.
- No secrets exist in the template or generated repository.
- The template has a version and a documented upgrade path.
- Time to first deploy is measured and reported.

## Pitfalls
- Templates that fork and rot: without an upgrade path, services drift within months.
- Too many options in the generator: each option doubles test cases. Keep the paved road narrow.
- Mandating the template with no escape hatch: allow documented deviations with review.
- Building a portal before the template works: get the command-line path solid first.
- Untested templates: render and deploy the template in CI on every change.
