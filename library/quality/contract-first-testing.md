---
name: contract-first-testing
description: Defines an API contract in OpenAPI or a consumer pact first, then tests both providers and consumers against it to stop integration breaks.
category: quality
triggers: [contract testing, contract first, openapi tests, pact, consumer driven contract, api schema test, provider verification, breaking api change]
agents: [api-contract, test-swarm, ci-pipeline]
---
# Contract-first testing

The API contract is written and reviewed before code, and CI fails whenever a provider or consumer drifts from it, so integration breaks show up in pull requests instead of production.

## When to use
- Two or more teams or services share an API.
- Frontend and backend are built in parallel and need a stable agreement.
- Releases keep breaking a mobile app or partner integration you cannot redeploy instantly.
- You are versioning a public API and need to detect breaking changes.

## Steps
1. Write the contract first in `openapi.yaml`: paths, request and response schemas, required fields, error format (for example RFC 9457 problem details), status codes, auth.
2. Lint it in CI: `npx @stoplight/spectral-cli lint openapi.yaml`. Add rules for naming, required descriptions and error schemas.
3. Review the contract in a pull request with both provider and consumer owners before implementation starts.
4. Let consumers build against a mock generated from the contract: `npx @stoplight/prism-cli mock openapi.yaml`.
5. Provider side: validate real responses against the schema in tests. Use a schema validator (Ajv, `openapi-core`, or framework middleware) on every integration test response, or run a property-based fuzzer such as Schemathesis against a running instance.
6. Consumer-driven option (Pact): consumers write tests that record the interactions they rely on, producing a pact file. Publish it to a broker; the provider runs verification against those pacts in its CI.
7. Gate deployments: provider cannot deploy if verification fails for any consumer version in production. Pact's `can-i-deploy` check does this when using a broker.
8. Detect breaking changes on every PR by diffing the contract against the main branch with an OpenAPI diff tool. Breaking: removed fields, new required request fields, narrowed enums, changed types.
9. For breaking changes, version (new path or header), keep the old version, and plan deprecation with dates.
10. Keep examples in the contract real and use them as test fixtures so docs and tests share one source.

## Checks (done when)
- The contract lints clean and is versioned in the repo next to the code.
- Provider CI fails when a response field is removed or its type changes.
- Each consumer has tests against the mock or pact covering the fields it uses.
- A PR that introduces a breaking change is flagged automatically.
- Error responses are part of the contract and tested, not only success cases.

## Pitfalls
- Writing the spec after the code, generated from annotations, then calling it contract-first. The review step before code is the point.
- Consumers asserting on every field of a response. Assert only what they use so providers can add fields freely.
- Mock drift: hand-written mocks that differ from the contract. Generate mocks from the contract.
- Treating additive enum values as safe. Strict consumers that switch on enums break. Document how consumers must handle unknown values.
- Skipping auth and error paths in the contract, which are where integrations fail most.
