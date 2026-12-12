---
name: ml-adoption-playbook
description: Guides a team from an AI or ML idea to a scoped, measured pilot with clear value, data readiness, risk review and a go or no-go decision.
category: data
triggers: [ai adoption, ml use case, ai pilot, ai strategy, should we use ai, ai roadmap, llm pilot, use case prioritization]
agents: [ai-engineering-master, product-jury, legal-compliance]
---
# AI and ML adoption playbook

A shortlist of AI use cases ranked by value and feasibility, and one pilot with success criteria, owners and a decision date.

## When to use
- Leadership asks "where should we use AI?".
- Many AI ideas compete for a small team.
- A vendor pitch needs an internal evaluation frame.
- A pilot ran but nobody agreed whether it worked.

## Steps
1. Collect candidate use cases from teams as problem statements: who, task, current time or cost, error rate, volume per month. Reject ideas stated only as technology ("use an LLM").
2. Score each on value (time or money saved, revenue, quality) and feasibility (data available and accessible, tolerance for errors, integration effort, risk). Use a simple 1 to 5 scale and a 2x2 grid.
3. Prefer first pilots that are high volume, low risk, have a human in the loop, and have a measurable baseline (for example drafting support replies that an agent edits).
4. Check data readiness: where the data lives, who owns it, quality, labels or examples available, and permission to use it for this purpose.
5. Risk review: personal data and privacy law in the markets you serve, intellectual property, security of prompts and outputs, bias in decisions about people, and sector regulation. Escalate to legal or compliance professionals for high-impact decisions about people, regulated data or cross-border transfers.
6. Choose the approach: buy (SaaS feature), configure (hosted LLM with retrieval and prompts), or build (custom model). Start with the lightest option that meets the requirement.
7. Define the pilot: scope, users, duration (4 to 8 weeks), baseline, success metric with threshold (for example "median handling time down 20 percent with no drop in quality score"), cost ceiling, and a named owner.
8. Build an evaluation set of real examples with expected outputs before building the solution, and measure quality on it weekly.
9. Run the pilot with logging of usage, edits or overrides, errors, and cost per task. Collect structured user feedback.
10. Decide on the date: scale, iterate once with a specific change, or stop. Write the decision and reasons down.

## Checks (done when)
- Use case list is scored and the pilot choice is justified in writing.
- Pilot has baseline, metric, threshold, cost ceiling and owner before start.
- Risk review is recorded with escalations done where required.
- Evaluation set exists and results are tracked over the pilot.
- A go, iterate or stop decision is recorded on the planned date.

## Pitfalls
- Starting with the hardest, highest-risk use case to impress stakeholders.
- No baseline, so any result looks like success or failure depending on who asks.
- Measuring usage instead of outcomes; high usage of a tool that is wrong costs more.
- Ignoring change management: users need training and a way to report bad outputs.
- Letting pilots run forever without a decision date.
