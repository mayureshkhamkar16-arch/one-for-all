---
name: workflow-change-feature
description: Guides an agent through changing existing behaviour safely: map usages, pin behaviour with tests, change, migrate and communicate.
category: agents
triggers: [change feature, modify existing behaviour, update feature, alter functionality, change how it works, behaviour change, feature update]
agents: [migration-safety, tdd-loop, deprecation-planner]
---
# Change an Existing Feature Safely

Existing behaviour is mapped and pinned by tests before it changes, every caller and stored data is handled, and users or API consumers are told what changed.

## When to use
- Altering how a shipped feature behaves (rules, outputs, defaults, UI flow).
- Changing an API response, config option or data format others depend on.
- A change request touches code with unclear or missing tests.
- The feature has stored data that must stay valid after the change.

## Steps
1. Write the change as before and after examples, including who is affected and whether it is breaking.
2. Map usage: search all callers, routes, jobs, config keys, feature flags and docs that touch the feature (`rg -n "<symbol>"`). Include other services and clients that call its API.
3. Pin current behaviour: add characterization tests for the paths you will change, run them, and see them pass on the old code.
4. Plan compatibility: for breaking changes, choose a path (versioned API, flag, dual-read or dual-write, deprecation period) and a timeline.
5. Update tests to the new expected behaviour first; confirm the changed ones fail for the right reason.
6. Implement in slices, keeping unrelated behaviour identical. Run the full related suite after each slice.
7. Migrate stored data if needed with a reversible migration, tested on a copy of realistic data, with a rollback step.
8. Roll out behind a flag or to a subset when risk is high; monitor errors and key metrics.
9. Communicate: changelog entry, API consumer notice, docs and help text updated.

## Checks (done when)
- Before and after examples are documented.
- All callers and data stores affected were found and handled.
- Characterization tests existed before the change and now reflect the new behaviour.
- Data migrations are reversible and tested on realistic data.
- Changelog and docs describe the change.

## Pitfalls
- Changing without pinning old behaviour: side effects go unnoticed.
- Missing external callers: other teams' clients break. Search beyond the repo and check API logs.
- Irreversible data changes shipped with the code: separate and test them.
- Silent breaking changes: announce with a timeline.
