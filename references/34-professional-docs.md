# 34 - Professional documentation templates

Every doc the skill writes follows a named shape. One template per deliverable, each under 300 lines. The orchestrator fills them in; the user edits.

Store all docs in the project under `docs/` with a short slug and the date: `docs/2026-12-08-auth-redesign-rfc.md`.

## 1. BRD (Business Requirements Document)

```md
# BRD - <project>

## 1. Executive summary
One paragraph a CEO reads.

## 2. Business objectives
Three bullets, each with a metric and a target date.

## 3. Scope
### In scope
- ...
### Out of scope
- ...

## 4. Stakeholders
| Name | Role | Decision authority |
|---|---|---|

## 5. Success metrics
| KPI | Baseline | Target | How measured |

## 6. Assumptions and dependencies

## 7. Constraints (budget, time, regulatory)

## 8. High-level timeline (Gantt)

## 9. Sign-off
```

## 2. PRD (Product Requirements Document)

```md
# PRD - <feature>

## Problem
Who, what pain, how often, what it costs them.

## Goal
One sentence. The metric that moves.

## Non-goals
Three bullets; protect scope.

## Users
Primary persona, secondary persona, one anti-persona.

## User stories
- As a <role>, I want <capability>, so that <outcome>.

## Acceptance criteria
Per story:
- Given <state>, when <action>, then <outcome>.

## UX
Link to designs or embed a storyboard. Include `DESIGN.md` reference (reference 28).

## Rollout
Phase 1 (internal), 2 (10% of users), 3 (50%), 4 (GA). Flag name.

## Metrics
Primary, secondary, guardrail.

## Risks
Top 5 with mitigation.

## Timeline
Milestone, owner, date.

## Open questions
```

## 3. SRS (Software Requirements Specification, IEEE 830 influenced)

```md
# SRS - <system>

## 1. Introduction
Purpose, audience, scope, definitions.

## 2. Overall description
Product perspective, functions, user characteristics, constraints, assumptions.

## 3. Specific requirements
### Functional
F-1 to F-N, each with ID, description, inputs, outputs, errors.
### Non-functional
Performance, security, availability, usability, maintainability (name the number).
### Interface
API contracts, UI, hardware.

## 4. Supporting information
Appendices, data dictionary.
```

## 4. HLD (High-Level Design)

```md
# HLD - <feature or system>

## 1. Overview
What it is, who owns it, which upstream system it serves.

## 2. Context diagram
C4 Level 1 (reference 33).

## 3. Container diagram
C4 Level 2.

## 4. Data model
ER diagram, key tables, PK, indexes.

## 5. External dependencies
Services, APIs, SLAs.

## 6. Non-functional targets
Latency p50/p95, availability, cost per request, scale target.

## 7. Trade-offs
Three alternatives considered. For each: why rejected.

## 8. Risks
Top 5.
```

## 5. LLD (Low-Level Design)

```md
# LLD - <feature>

## 1. Component diagram
C4 Level 3.

## 2. Class or module diagram
UML class, one per subsystem.

## 3. Sequence diagrams
One per critical flow; the happy path, the error path, the retry path.

## 4. Data model (detailed)
Full ER, every column, every index, migration order.

## 5. APIs
OpenAPI spec path (`docs/openapi.yaml`) or inline table:
| Verb | Path | Auth | Request | Response | Errors |

## 6. Edge cases
List every edge case considered and how it is handled.

## 7. Observability
Metrics, logs, traces, dashboards, alerts (with thresholds).

## 8. Testing strategy
Unit, integration, E2E, load, chaos.
```

## 6. ADR (Architecture Decision Record)

```md
# ADR - <number>: <title>

## Status
Proposed | Accepted | Deprecated | Superseded by ADR-<n>

## Context
Three paragraphs. The forces. What was tried. What constraints apply.

## Decision
One paragraph. The chosen option.

## Consequences
### Positive
- ...
### Negative
- ...
### Neutral
- ...

## Alternatives considered
### Option A
Pros, cons, why not.
### Option B
...

## References
Links.
```

ADRs live in `docs/adr/NNNN-slug.md`, four-digit numbered.

## 7. RFC (Request for Comments)

```md
# RFC - <slug>

## Summary
One paragraph.

## Motivation
Why now, why this, what breaks if we do not.

## Proposal
What exactly.

## Implementation
Phases, owners, timeline.

## Compatibility
Backward, forward, migration path.

## Alternatives
...

## Drawbacks
Three honest ones.

## Unresolved questions

## Reviewers
Person, role, due date.
```

RFCs live in `docs/rfc/NNNN-slug.md`.

## 8. Runbook

```md
# Runbook - <alert or scenario>

## Summary
One sentence the on-call reads at 3am.

## Severity
S1 | S2 | S3 | S4 (reference 29).

## Detection
How the alert fires. Dashboard link.

## First actions
Numbered steps the on-call runs. Copy-paste commands.

## Diagnosis
Common causes with probability.

## Fix
Per cause.

## Communication
Status page, Slack channel, template message.

## Escalation
Who, when, how.

## Postmortem trigger
Which severity triggers a written postmortem.
```

## 9. Postmortem (blameless)

```md
# Postmortem - <date> <title>

## Summary
Impact, duration, affected users.

## Timeline
UTC timestamps. T+0 is detection. T-N is the root cause change.

## Impact
Users, requests, revenue, data.

## Root cause
Technical, not personal.

## Trigger
What change or event triggered the chain.

## Resolution
What fixed it.

## Lessons
### What went well
### What went badly
### Luck

## Action items
Owner, due date, priority. Only items that would have prevented or shortened this incident.
```

## 10. API spec (OpenAPI)

Keep the full spec at `docs/openapi.yaml` or `docs/openapi.json`. In the doc, embed:

```md
# API - <service>

## Base URL
https://api.example.com/v1

## Auth
Bearer token in `Authorization` header.

## Resources
- `GET /users` - list
- `POST /users` - create
- `GET /users/{id}` - read
- `PATCH /users/{id}` - update
- `DELETE /users/{id}` - delete

## Error shape (RFC 9457)
...

## Rate limits
Per key: 1000 req / minute. 429 with `Retry-After`.

## Versioning
URI versioning (`/v1`). New major version for breaking changes.

## Changelog
Latest at top.
```

## 11. Release notes (public and internal)

```md
# Release - vX.Y.Z

## Highlights
Three to five items, one line each, user-facing.

## What is new
Per feature: one paragraph, link to docs, link to video if one exists.

## Fixes
One line each.

## Breaking changes
If any; include migration steps.

## Known issues

## Contributors
```

## 12. Onboarding doc

```md
# Onboarding - <project>

## Welcome
One paragraph.

## Day 1
Accounts, repos, local setup, your first PR.

## Day 2-5
Tour of the codebase (architecture diagram link).

## Week 2
First shipped change.

## Who to ask what
Table: topic, person, backup person.
```

## Doc rules

- Every doc has an owner (person) and a reviewer (person).
- Every doc has a date and a status; a doc with no status is a draft.
- Every doc links to the diagrams it mentions; diagrams never float alone.
- Every doc is under 300 lines; longer goes in a linked appendix.
- Every doc uses plain English. No jargon that is not defined on first use.
- Every doc passes `lint_text.py`: no emojis, no em dashes.

## Model routing (reference 25)

- Shape and skeleton: M.
- Content writing: L.
- Trade-offs, risks, ADR decision rationale: XL.
- Release notes copy: L (XL only for a public launch).
