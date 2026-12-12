---
name: workflow-build-mvp
description: Guides an agent from idea to a working minimum viable product: core job, thin vertical slice, deploy early and measure; use for new products or prototypes.
category: agents
triggers: [build mvp, minimum viable product, prototype app, new product from scratch, first version, quick launch, greenfield app]
agents: [product-jury, slice-builder, spec-writer]
---
# Build a Minimum Viable Product

A deployed, usable first version that does one core job end to end for real users, with the fewest moving parts and a way to learn whether it works.

## When to use
- Starting a new product or internal tool from nothing.
- Validating an idea before committing a team to it.
- A prototype exists only as mockups or notes.
- Scope keeps growing before anything ships.

## Steps
1. Write the core job in one sentence: who, what they need done, and how you will know it worked (one success metric, for example "10 users complete a booking in week one").
2. List features, then cut to the ones needed for that job once. Put everything else in a later list. Defaults beat settings; manual operations behind the scenes beat automation at this stage.
3. Pick a boring, well-documented stack the team knows, with managed hosting and a managed database. Avoid custom infrastructure.
4. Scaffold with the framework's official starter, add the formatter, linter, a test runner and one CI job from day one.
5. Build one thin vertical slice first: a single path from UI to data and back, deployed to a real URL. Then extend slice by slice.
6. Cover the basics that are costly to retrofit: authentication from a proven library or provider, input validation, secrets from environment variables, backups for the database, HTTPS.
7. Add minimal observability: error reporting and a few product events tied to the success metric.
8. Test the core path with one end-to-end test and unit tests on business rules.
9. Ship to a small group, watch usage and errors for a week, then decide: continue, change, or stop.

## Checks (done when)
- A real user can complete the core job end to end on a deployed URL.
- Only features needed for the core job are built; the rest are listed for later.
- CI runs lint and tests on every change.
- Auth, validation, secrets handling and backups are in place.
- The success metric is being measured.

## Pitfalls
- Building settings, roles and admin panels first: they delay learning. Do them by hand at first.
- Custom auth or payments: use proven providers.
- Never deploying until "ready": deploy the first slice early.
- No metric: you cannot decide what to do next.
