---
name: product-lens
description: Reviews a feature, idea or product decision through user, business, feasibility and risk lenses; use before committing build time to it.
category: growth
triggers: [product review, product lens, feature idea, should we build, product decision, prioritize feature, product critique, opportunity assessment]
agents: [product-jury, plan-critic, ux-research-jury]
---
# Product lens review

Gives a structured go, change or stop verdict on a product idea by testing it against user value, business value, feasibility and risk, with evidence for each.

## When to use
- Someone proposes a feature and the team needs to decide quickly.
- A roadmap item has been debated for weeks without data.
- A spec is about to move into build.
- A shipped feature underperforms and needs a reassessment.

## Steps
1. Restate the idea in one sentence: for whom, what change, what outcome. If this cannot be written, stop and clarify.
2. User lens:
   - Which job or problem does it address, and how do users solve it today?
   - Evidence: number of support tickets, interview quotes, usage data, requests (count unique accounts, not votes).
   - How often does the problem occur and how painful is it (rate 1 to 5 each)?
3. Business lens:
   - Which metric moves (activation, retention, expansion, conversion, cost to serve) and by roughly how much?
   - Which segment benefits and how much revenue sits there?
   - Does it strengthen positioning or just match a competitor?
4. Feasibility lens:
   - Rough effort (t-shirt size), dependencies, unknowns, and the smallest version that tests the value.
   - Ongoing cost: support load, maintenance, infrastructure, documentation.
5. Risk lens:
   - Usability risk (will people find and understand it), value risk (will they use it), viability risk (legal, privacy, security, brand), and reversibility.
6. Experience lens: sketch the user flow in 5 to 8 steps and check it against existing patterns, accessibility needs and onboarding.
7. Alternatives: list at least two other ways to reach the same outcome, including doing nothing and a non-code fix (docs, settings default, process change).
8. Verdict: go, go with changes, test first, or stop. Name the smallest experiment that would raise confidence and the success threshold that would justify full build.
9. Record the review with date, evidence links and decision so it can be revisited.

## Checks (done when)
- The one-sentence statement names user, change and outcome.
- Each lens has at least one piece of evidence or is marked as an assumption.
- At least two alternatives are compared.
- The verdict includes a success metric and threshold.
- The decision is recorded with date and owner.

## Pitfalls
- Counting loud requests from a few large customers as broad demand; count unique accounts and weigh by segment.
- Skipping the ongoing cost; every feature adds support and maintenance load forever.
- Treating "a competitor has it" as user evidence.
- Approving the full version when a small test would answer the key question.
- Reviews that end with "it depends"; force a verdict with conditions.
