---
name: threat-modeling
description: Runs a lightweight threat model for a feature or system using a data flow diagram and STRIDE, then turns ranked threats into tracked mitigations.
category: security
triggers: [threat model, threat modeling, stride, data flow diagram, attack surface, security design review, trust boundaries, abuse cases]
agents: [security-master, diagram-maker, plan-critic]
---
# Threat modeling

A one-page threat model with a data flow diagram, trust boundaries, ranked threats and owned mitigations, done before code so fixes are cheap.

## When to use
- Designing a new service, feature, integration or data store.
- Adding payments, personal data, auth changes, file handling or AI agents.
- Before a security review gate or a compliance assessment.
- When a system changed a lot since its last review.

## Steps
1. Set the scope in one sentence and list assets worth protecting (customer data, money movement, credentials, availability, reputation).
2. Draw a data flow diagram: external actors, processes, data stores, data flows, and trust boundaries where privilege or ownership changes. Mermaid is enough:
   ```mermaid
   flowchart LR
     U[User browser] -->|HTTPS| API[API]
     API --> DB[(Orders DB)]
     API -->|webhook| PSP[Payment provider]
   ```
3. For each element that crosses a trust boundary, walk STRIDE:
   - Spoofing: can someone pretend to be this user or service?
   - Tampering: can data be changed in transit or at rest?
   - Repudiation: can an actor deny an action for lack of logs?
   - Information disclosure: what leaks if this is read by the wrong party?
   - Denial of service: what exhausts it?
   - Elevation of privilege: how could a caller gain more rights?
4. Add abuse cases from the business view: refunds to another card, coupon stacking, scraping, insider misuse.
5. Rank each threat by likelihood and impact (1 to 3 each, multiply) and mark existing controls.
6. For each threat above your bar, choose: mitigate, transfer, accept (with named approver and expiry) or avoid by design change.
7. Turn mitigations into tickets with owners and acceptance tests, and link them from the model.
8. Store the model next to the code (for example `docs/threat-model.md`) and update it when the diagram changes.

## Checks (done when)
- The diagram shows every external actor, store and trust boundary.
- Each boundary crossing has STRIDE notes.
- Threats are ranked and each high one has a mitigation ticket or a signed acceptance.
- Mitigation tickets include a test that proves the control works.
- The model lives in the repository and has a review date.

## Pitfalls
- Modeling the whole company at once; scope to one feature or service per session.
- Listing generic threats with no link to a component; tie each to a flow or store.
- Producing a document and no tickets, so nothing changes.
- Skipping internal actors and third-party services as threat sources.
- Never revisiting the model after the architecture changes.
