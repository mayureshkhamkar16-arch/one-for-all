---
name: sdlc-docs
description: "Master reference for professional software/product documentation PRD, SRS/technical spec, architecture diagrams (C4 model), Architecture Decision Records, user stories, and test case design the standard document set MNCs produce before and during building software. Use whenever asked to document a project, write requirements, design architecture diagrams, or generate test cases, for new or existing projects."
---

SDLC Documentation Master - MNC-Standard Doc Set

This is a **template/process reference**, not a filled-in document for any
specific project. To produce real, accurate documentation for an actual
project (a store, a registration system, an export site, or anything else), the actual
codebase, live site, or detailed requirements must be provided - architecture
diagrams and test cases invented without seeing real code or requirements are
fabrication, not documentation, and can cause real production harm (missed
edge cases, wrong data flow assumptions). This file defines the *shape* every
project's documentation should take; the *content* comes from the real system.

---

## THE FULL DOCUMENT SET (what an MNC produces, in order)

```
1. BRD  (Business Requirements Document) - why, business case
2. PRD  (Product Requirements Document) - what, user-facing behavior
3. SRS/Tech Spec (Software Requirements) - how, technical detail
4. Architecture diagrams (C4 model) - system shape
5. ADRs (Architecture Decision Records) - why THIS design, not another
6. Test plan + test cases - how we verify it works
7. Runbook/operational docs - how we keep it running (post-launch)
```
Not every project needs all seven at full weight - see "Scaling the process"
at the end. Small feature = lightweight version of most of these in one doc.
New platform/system = all seven, separately, in full.

---

## PART 1: BRD vs PRD vs SRS (don't conflate these - common mistake)

| Document | Answers | Audience | Owner |
|---|---|---|---|
| **BRD** | *Why* are we building this? Business case, market opportunity, ROI | Executives, stakeholders | Business analyst / PM |
| **PRD** | *What* should it do, from the user's perspective? | Cross-functional team (eng, design, QA, PM) | Product manager |
| **SRS / Tech Spec** | *How* will it be built, technically? | Engineers, architects | Tech lead / architect |

Mixing solution design into a PRD, or business justification into an SRS, is
the most common documentation failure - keep the "why / what / how" boundary
clean. A PRD describing a dropdown menu instead of "faster checkout" is
prescribing implementation, not describing user need - push implementation
detail down into the SRS.

---

## PART 2: PRD (Product Requirements Document) Template

### 2.1: Structure

```markdown
# PRD: [Feature/Product Name]
Status: Draft | In Review | Approved | Shipped
Owner: [name]
Last updated: [date]

## 1. Problem Statement
Grounded in evidence - customer interviews, support tickets, data, not opinion.
"340 customers requested X in the past 12 months" beats "users want X."

## 2. Goals & Success Metrics
Specific, measurable. "Reduce checkout abandonment by 15%" not "improve checkout."

## 3. Non-Goals (explicitly out of scope)
Prevents scope creep - state what this PRD deliberately does NOT cover.

## 4. User Personas
Name, role, goals, pain points - 1-3 max, don't invent more than needed.

## 5. User Stories
"As a [user type], I want [goal] so that [benefit]."
Describes need, not implementation.

## 6. Functional Requirements
Numbered, behavior-based ("the system shall..."), not solution-prescriptive.

## 7. Acceptance Criteria (per requirement, Given/When/Then)
See Part 5 below - this is what makes a requirement testable.

## 8. Non-Functional Requirements
See ISO 25010 checklist below - performance, security, usability, etc.
Commonly buried or omitted; this is a recipe for rework if skipped.

## 9. UX/Design references
Wireframes, mockups, links to Figma/design files.

## 10. Dependencies & Risks
Technical dependencies, sequencing, open questions.

## 11. Release Criteria
What "done and ready to ship" means - functionality, performance thresholds,
reliability bar.
```

### 2.2: Non-Functional Requirements checklist (ISO/IEC 25010)

Use this as a literal checklist per PRD/SRS - NFRs get silently dropped far
more often than functional requirements, and the gap becomes a production
incident later, not a caught bug:

- **Functional suitability** - completeness, correctness, appropriateness
- **Performance efficiency** - response time, throughput, resource use (give
  actual numbers: "p95 < 500ms", not "fast")
- **Compatibility** - co-existence with other systems, interoperability
- **Usability** - learnability, accessibility, user error protection
- **Reliability** - availability, fault tolerance, recoverability
- **Security** - confidentiality, integrity, authentication, accountability
- **Maintainability** - modularity, reusability, testability
- **Portability** - adaptability, installability, replaceability

### 2.3: Acceptance criteria: Given/When/Then (Gherkin format)

```
Given [initial context/state]
When [user action / event]
Then [expected observable outcome]
```
Example:
```
Given a user has 2 items in their cart
When they apply a valid discount code
Then the cart total updates to reflect the discount
And the discount code field shows a success state
```
Rule: write criteria a non-developer can verify. Prefer specific thresholds
("page loads in <2s") over adjectives ("fast"). Cover the happy path AND
edge cases (errors, timeouts, permission failures, empty states) - a PRD
that only covers the happy path is incomplete by definition.

### 2.4: Prioritization (when trimming scope)

**MoSCoW**: Must have / Should have / Could have / Won't have (this time)

**RICE score** (when comparing competing features):
```
RICE = (Reach × Impact × Confidence) / Effort
```
- Reach: how many users/events per time period
- Impact: effect size when it happens (often scored 3=massive, 2=high, 1=medium, 0.5=low, 0.25=minimal)
- Confidence: how sure are you (as a %)
- Effort: person-time to build

---

## PART 3: Architecture Diagrams: The C4 Model

**Why C4 over UML**: UML has 14 diagram types; most teams use two or three
and still find it heavyweight. C4 (Simon Brown) has exactly 4 levels and a
small vocabulary (Person, Software System, Container, Component,
Relationship) - this is now the dominant lightweight standard, used at
organizations like Capital One and the UK Government Digital Service.
Notation-independent - can be hand-drawn, Mermaid, or a dedicated tool
(Structurizr).

### 3.1: The four levels (zoom in progressively, like Google Maps)

| Level | Shows | Audience | Common mistake |
|---|---|---|---|
| **1. System Context** | The system as ONE box, its users, and other systems it talks to. No internals. | Everyone, technical and non-technical | Adding internal detail here - this level should stay simple enough for a non-engineer stakeholder |
| **2. Container** | The major deployable/runnable units inside the system (web app, API, database, mobile app, queue) and how they communicate. **Note:** "container" here means a separately runnable unit - NOT necessarily Docker. | Engineers, architects, the whole dev team | Confusing this with Docker containers specifically |
| **3. Component** | Inside ONE container - its major logical components/modules and their responsibilities. Only draw this for containers complex enough to need it - not everything needs a Component diagram. | Engineers working on that specific container | Drawing Component diagrams for every simple container |
| **4. Code** | Class-level detail (rarely drawn by hand anymore - usually auto-generated by an IDE if needed at all) | Individual engineers, situational | Rarely needed; most teams skip this level entirely |

**The single most important C4 rule:** keep each diagram at ONE consistent
zoom level. Putting a Component on a Context diagram, or a class on a
Container diagram, is the most common mistake and destroys the whole value
of the model (predictable, scoped diagrams).

### 3.2: Supplementary diagram types (add only when needed)

- **System Landscape** - one level above Context; multiple systems across an
  organization and their relationships
- **Dynamic diagram** - how containers/components collaborate for ONE
  specific use case (like a sequence diagram, using C4 shapes)
- **Deployment diagram** - maps Container-level elements onto actual
  infrastructure (which server/cloud region/environment)

### 3.3: Minimal C4 Context diagram (Mermaid, for quick documentation)

```mermaid
graph TD
    User[Person: End User]
    Admin[Person: Admin]
    Sys[Software System: Your Product]
    Ext1[External System: Payment Gateway]
    Ext2[External System: Email Service]

    User -->|Uses| Sys
    Admin -->|Manages via| Sys
    Sys -->|Processes payments via| Ext1
    Sys -->|Sends notifications via| Ext2
```
Mermaid renders natively in most modern doc tools (GitHub, Notion, many
wikis) - a lightweight, versionable choice when a dedicated C4 tool isn't
available.

### 3.4: When to draw which level

Start every architecture doc at Level 1 (Context) even for small projects - 
it costs almost nothing and orients every reader. Add Level 2 (Container) for
anything with more than one deployable unit. Only add Level 3 (Component) for
containers complex enough that a new engineer would get lost without it - 
don't draw it reflexively for every container.

---

## PART 4: Architecture Decision Records (ADR)

### 4.1: What an ADR is for

Captures ONE significant, hard-to-reverse architecture decision - the context,
the decision, and the consequences (including the downsides - an ADR that
only lists positives signals shallow thinking). This is separate from the
PRD: **PRDs ask for outcomes, ADRs admit trade-offs.** If trade-offs are
hidden in the PRD, the team loses the ability to learn from them later; if
product intent leaks into the ADR, you lose accountability for the decision
itself.

### 4.2: Standard template (Nygard format - the original, still most common)

```markdown
# ADR-[number]: [Short title of the decision]

Status: Proposed | Accepted | Deprecated | Superseded by ADR-XXX
Date: [YYYY-MM-DD]
Deciders: [who made this decision]

## Context and Problem Statement
What is the issue we're seeing that motivates this decision? Be factual and
specific - include real constraints (team size, timeline, existing systems).

## Decision Drivers
What factors matter for this choice? (performance, cost, team familiarity,
time constraint, existing infra, etc.)

## Considered Options
List every option seriously considered - this section is often the MOST
valuable part of the document. Future engineers need to understand why
alternatives were rejected, not just why the chosen option was picked.

## Decision Outcome
Which option was chosen, and why (tie back to decision drivers).

## Consequences
Both positive AND negative. Every real decision has downsides - list them
honestly. This is what separates a trustworthy ADR from marketing copy for
a decision already made.
```

### 4.3: Operating rules that make ADRs actually useful (not "documentation theater")

- **Write it when the decision is made**, not months later - a retroactive
  ADR is a post-hoc rationalization, not a decision record
- **Accepted ADRs are immutable** - don't edit the substance later. If the
  decision changes, write a NEW ADR that explicitly supersedes the old one
  (link both directions). Typos/broken links are fine to fix; meaning is not.
- **Not every decision needs an ADR** - reserve for significant, hard-to-
  reverse architecture decisions (choice of database, monolith vs.
  microservices, sync vs. async processing, auth strategy). A routine
  implementation choice doesn't need one.
- **Store them in the repo**, versioned alongside the code, not in a
  separate wiki that drifts out of sync with what's actually true
- **Link to evidence**, not summaries - benchmarks, tickets, RFCs - so a
  future reader can verify the reasoning, not just trust a paraphrase

### 4.4: Lightweight variant (fast-moving teams / small decisions)

When the decision is real but the full template is overkill:
```markdown
# Mini-ADR: [title]
Context: [1-2 sentences]
Decision: [1-2 sentences]
Consequences: [1-2 sentences, including at least one downside]
```
Promote to the full template if the decision's impact grows later.

---

## PART 5: Test Case Documentation

### 5.1: Test case template

```markdown
Test Case ID: TC-[module]-[number]
Title: [short description of what's being tested]
Related requirement: [link to PRD/SRS requirement or user story]
Priority: Critical | High | Medium | Low
Type: Functional | Non-functional | Regression | Edge case | Security

Preconditions: [system state before test starts]

Steps:
1. [action]
2. [action]
3. [action]

Expected Result: [specific, observable outcome - same rigor as PRD acceptance criteria]
Actual Result: [filled in during execution]
Status: Pass | Fail | Blocked | Not Run
```

### 5.2: Test coverage categories (systematic, not ad hoc)

For each requirement, deliberately generate cases across:

1. **Happy path** - the intended, expected flow
2. **Edge cases** - boundary values (empty input, max length, zero, negative
   numbers, exactly-at-limit values)
3. **Error states** - invalid input, network failure, timeout, permission
   denied, malformed data
4. **Negative testing** - deliberately wrong input, confirming the system
   rejects it correctly rather than silently accepting bad data
5. **Concurrency/race conditions** - where relevant (double-submit, two
   users editing the same resource simultaneously)
6. **Cross-device/cross-browser** - pairs with the responsive-design
   checklist in `design-master.md` - a UI test suite is incomplete without
   this axis
7. **Accessibility** - keyboard-only navigation, screen reader labels,
   contrast, reduced-motion behavior
8. **Security** - auth boundaries, input sanitization, injection attempts
   (this pairs with the project's own security standards)
9. **Regression** - confirms a past bug fix stays fixed; add a case here
   every time a real bug is fixed, not just for new features

### 5.3: Traceability

Every test case should trace back to a specific requirement/acceptance
criterion (PRD → test case), and every bug found should trace back to the
test case that caught it (or should have). This closes the loop: requirement
→ acceptance criterion → test case → pass/fail → bug (if any) → fix →
regression test. Without this chain, "we tested it" is not a verifiable claim.

### 5.4: Severity vs Priority (commonly confused - they're different axes)

- **Severity** - how bad is the impact if this bug ships? (Critical: system
  down / data loss; Major: core feature broken; Minor: cosmetic/edge case)
- **Priority** - how urgently should this be fixed, independent of severity?
  (a Critical-severity bug in a rarely-used admin tool might be lower
  priority than a Minor-severity bug in the primary checkout flow)

A bug ticket needs both fields - collapsing them into one loses real
information for triage.

---

## PART 6: Documenting an EXISTING project (code or link given)

When actual code or a live site is provided, the process becomes reverse
documentation rather than forward design - the deliverables are the same
document types, but derived from what's actually there, not invented:

1. **System Context diagram** - derived from actual integrations found in
   the code (API calls, third-party SDKs, payment gateways, etc. - not
   assumed ones)
2. **Container diagram** - derived from actual deployed services/repos found
3. **ADRs for existing decisions** - reconstructed where a past decision is
   evident from the code (e.g. "why PHP/MySQL on Hostinger" for an existing
   stack) - mark these clearly as **reconstructed**, not contemporaneous,
   since the original context/alternatives-considered may not be fully
   knowable after the fact
4. **Test cases** - derived from actual observed behavior of the live
   site/app, covering what it currently does - not aspirational behavior it
   doesn't have yet
5. **Gaps document** - a distinct, honest section listing what's NOT
   currently covered by tests/docs, rather than papering over gaps to make
   the documentation look complete

This only works with real access - the actual repo, or a live URL to
inspect. Documentation "at a glance" from a description alone will miss real
edge cases that only show up in the actual code/behavior.

---
## PART 6B: TEST AUTOMATION TOOLING (turning Part 5's test cases into real, running verification)

Part 5 defines *what* a test case documents. This section defines *how it
actually runs* - without this, test cases are documentation, not
verification. Current (2026) JavaScript/TypeScript stack:

### 6B.1: The testing pyramid, current tools
▲  E2E (Playwright) - 5-15 tests, critical flows only
   ▲▲▲ Integration (Vitest/Jest + Supertest/MSW)
 ▲▲▲▲▲ Unit (Vitest/Jest + React Testing Library)

The pyramid shape is unchanged from older testing advice - most tests
should be fast unit tests, fewer integration tests, a thin top layer of
slow E2E tests. What changed is the *tooling* underneath it.

| Layer | Tool (2026 default) | Use for |
|---|---|---|
| Unit / component | **Vitest** (new projects) or **Jest** (existing/legacy codebases) | Individual functions, component rendering behavior |
| Component, user-focused | **React Testing Library** (pairs with either runner) | Test what a user sees/does, not internal implementation details |
| API / integration | **Supertest** + **MSW** (Mock Service Worker) | Backend endpoint behavior, mocked external API calls |
| End-to-end | **Playwright** | Full browser flows - signup, login, checkout, 1-2 other business-critical journeys |

**Vitest over Jest for any new project**: Vite-native, no separate
TypeScript/ESM config split from the app's own build config (eliminates a
real, recurring class of bug where the test environment silently makes
different assumptions than production), and benchmarked meaningfully
faster (commonly cited 2-10x depending on suite size). If an existing
project already has a large working Jest suite, migrating isn't urgent - 
Vitest's API is intentionally near-identical, so it's a low-risk migration
whenever it does happen, not a blocking decision.

**Playwright over Cypress for new E2E work**: multi-browser support
(Chromium/Firefox/WebKit) in the free tier (Cypress restricts
cross-browser testing to paid plans), auto-waiting for elements to become
actionable (reduces flaky tests), and built-in trace-viewer debugging.

### 6B.2: Keep the E2E layer deliberately small

**5-15 E2E tests, covering signup/login and the 1-2 genuinely
business-critical journeys** (for an e-commerce context: checkout
specifically) - this is the deliberate target, not a limitation. E2E tests
are slow and comparatively flaky; they belong at the *top* of the pyramid
as a final sanity check, not as the primary source of coverage. Most
feedback should come from the fast unit/integration layer underneath.

### 6B.3: CI structure (two-job split)

Split the pipeline into two jobs: a fast job (Vitest/Jest unit +
integration) that runs on every push, and a slower job (Playwright E2E)
that only runs if the fast job passes. This keeps the common case (a normal
commit) fast while still gating merges on full E2E coverage. This is the
CI-stage discipline from `devops-deployment.md` Part 1 applied specifically
to the test stage of that pipeline.

### 6B.4: What to actually test (behavior, not implementation)

The most common testing mistake, regardless of which tools are chosen, is
**testing implementation details instead of behavior** - asserting on
internal component state or exact DOM structure rather than what a user
would actually see or do. This makes tests brittle (they break on harmless
refactors) without actually catching real regressions. Test what the
Given/When/Then acceptance criteria in Part 5.3 describe - the observable
behavior - not the internal mechanism producing it.

### 6B.5: Accessibility testing in the pipeline

Add `axe-core` (or equivalent) as an automated accessibility check inside
the CI pipeline - this connects directly to the accessibility discipline in
`design-master.md`. Automated tools catch roughly 30-57% of WCAG issues
reliably (mainly contrast, missing alt text, missing labels); this is a
fast first-pass gate, not a substitute for the manual keyboard/screen-reader
testing `design-master.md` also requires - but it belongs in CI regardless,
so an accessibility regression is caught on the PR that introduced it
rather than discovered later.

---

## PART 6C: TRANSACTIONAL EMAIL (order confirmations, password resets, notifications)

Directly relevant to e-commerce and any auth flow - connects to
`ecommerce.md` Part 1 (payment confirmation) and `security.md` Part 9
(password reset token handling).

### 6C.1: Use dedicated transactional email infrastructure, never a generic SMTP/shared-hosting mailbox for anything user-facing

Transactional email (order confirmations, password resets, OTPs, shipping
updates) has different deliverability requirements than marketing email - 
it needs to arrive in seconds, not minutes, and a single spam complaint
spike on unrelated marketing sends should never be able to delay a
password-reset email. **Use a dedicated transactional email
provider/stream, on separate sending infrastructure (a dedicated IP and/or
subdomain like `mail.yourdomain.com`) from any marketing sends** - mixing
them means a bad marketing campaign's reputation damage can tank
password-reset deliverability too.

Common providers (verify current pricing/features at build time): Postmark
(speed-focused, publishes public deliverability data), Amazon SES
(cost-effective at scale), Resend (developer-experience focused), SendGrid
(broad feature set at scale).

### 6C.2: Authentication is now mandatory, not optional, for inbox delivery

**SPF, DKIM, and DMARC must all be configured and aligned to the visible
"From" domain** - this is the same requirement already stated in
`security.md` Part 9 for anti-phishing reasons, and it is *also* now a hard
deliverability requirement: Gmail and Yahoo began enforcing authentication
requirements for bulk senders starting February 2024, and moved to **hard
rejection** (permanent 5xx failure, not just spam-folder delivery) for
non-compliant senders from November 2025. Microsoft followed with
equivalent requirements. Together these three providers cover roughly 90%
of consumer/business email globally - unauthenticated transactional email
is not a "might land in spam" risk anymore, it can be outright rejected
before reaching any inbox.

### 6C.3: Speed and content requirements

- **Password resets and OTPs must arrive within seconds**, not minutes - 
  this is a hard UX requirement, not a nice-to-have; verify the chosen
  provider publishes or can demonstrate actual delivery-time data
- **Mobile-first design** - a large share of transactional email is opened
  on mobile; keep templates simple, single-column, and legible at small
  width
- **Clear, specific subject lines** - "Your order #4521 is confirmed," not
  a generic "Thank you"

### 6C.4: Compliance boundary: transactional vs. marketing email

CAN-SPAM and GDPR treat transactional and marketing email under different
rules - blurring the line (e.g. adding promotional content to a password
reset email) risks both compliance violations and deliverability damage
(receiving providers increasingly classify by actual content, not just
sender intent). Keep transactional messages strictly transactional; if
marketing content needs to reach the same user, send it as a clearly
separate, properly-consented marketing email - see `security.md` Part 12
for the GDPR/consent side of this boundary.

PART 7 - Scaling the process (don't over-document small work)

| Project size | What to actually produce |
|---|---|
| Small feature/bugfix | One-pager: problem, 2-3 user stories, acceptance criteria, test cases. No separate BRD/SRS/ADR needed. |
| Medium feature | Full PRD (Part 2), lightweight architecture note if it touches system design, test cases per requirement. Mini-ADR (Part 4.4) if any non-trivial technical choice was made. |
| New system/platform | Full document set: BRD → PRD → SRS → C4 diagrams (all 3 core levels) → full ADRs for major decisions → full test plan. |
| Existing system, adding docs after the fact | Part 6 process - reverse-derived from real code/live site, gaps clearly marked. |

The failure mode in both directions is real: skipping documentation on a
new platform causes exactly the problems these documents exist to prevent
(architecture misalignment, missed dependencies, untestable requirements);
producing a full 7-document set for a one-day bugfix is its own failure - 
process theater that nobody maintains. Match the weight to the actual
stakes and lifespan of the work.

---

## Verification discipline

This file defines format and process - it is deliberately free of any
specific project's actual requirements, architecture, or test cases,
because inventing those without real project access would be fabricated
documentation, not real documentation. When asked to produce actual filled-in
docs for a specific project (existing or new), the next required input is
either: the real requirements/constraints (for a new project), or the actual
code/live URL (for an existing one) - not assumptions standing in for either.