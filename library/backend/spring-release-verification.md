---
name: spring-release-verification
description: Verify a Spring Boot release with build gates, dependency and migration checks, container scan, smoke tests and rollback; use before every Spring deploy.
category: backend
triggers: [spring deploy, spring release, flyway migration, release checklist java, smoke test spring, rollback spring]
agents: [migration-safety, devops-master, runbook-generator]
---
# Spring Boot release verification

A release gate that proves a Spring Boot build is correct, secure and backward compatible, then confirms health after deploy.

## When to use
- Before tagging or deploying a Spring Boot service.
- When a release changes Flyway or Liquibase migrations, Spring Boot version or config.
- After a failed deploy, to tighten the process.

## Steps
1. CI gate on the exact commit: `./mvnw -B verify` (or `./gradlew build`), including unit, integration and Testcontainers tests, static analysis and formatter checks.
2. Dependency checks: OWASP Dependency-Check or another SCA scanner on the build, and review the Spring Boot release notes when bumping versions.
3. Build the image with `./mvnw spring-boot:build-image` or a Dockerfile using layered jars, run as non-root, then scan the image (for example with Trivy or Grype).
4. Review migrations for backward compatibility: additive changes only in this release (new nullable columns, new tables); drops and renames wait for a later release after code stops using them.
5. Run Flyway `validate` against a staging copy; then `migrate` before rolling pods, either as a job or with `spring.flyway.enabled=true` on a single instance.
6. Confirm config: required env vars present, `spring.profiles.active` correct, Actuator exposure limited, `spring.jpa.hibernate.ddl-auto` set to `validate` or `none`.
7. Deploy with rolling or blue-green; Kubernetes probes point to `/actuator/health/liveness` and `/actuator/health/readiness`.
8. Smoke tests after deploy: health endpoints, one authenticated read, one safe write in a test tenant, and one outbound integration call.
9. Watch error rate, p95 latency, JVM heap and GC pause, DB pool usage for 15 to 30 minutes versus baseline.
10. Rollback: redeploy the previous image tag; since migrations were additive, no schema rollback is needed. Note the tag in the release record.

## Checks (done when)
- CI is green on the commit and image digest being deployed.
- No critical or high vulnerabilities without an accepted exception.
- Migrations are additive and validated on staging data.
- Readiness turns green on new pods before old pods stop.
- Smoke tests and metrics stay within baseline after the watch window.

## Pitfalls
- `ddl-auto=update` in production silently changing schema.
- Readiness probe pointing at liveness, sending traffic before caches and pools are ready.
- Bumping Spring Boot major or minor versions without reading migration notes for property renames.
- Running Flyway from every replica at once without relying on its lock, or with long migrations blocking startup probes.
- No previous image tag recorded, making rollback slow under pressure.
