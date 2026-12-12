---
name: product-capability-map
description: Maps product capabilities to user jobs, segments, maturity and gaps; use for roadmap planning, positioning or explaining what a product does.
category: growth
triggers: [capability map, feature inventory, product map, jobs to be done, roadmap gaps, feature audit, product portfolio, maturity model]
agents: [product-jury, archify, diagram-maker]
---
# Product capability map

Creates a single map of what the product can do, which user jobs each capability serves, how mature it is, and where the gaps are.

## When to use
- Planning a roadmap and needing a view beyond the feature request list.
- Explaining the product to new staff, partners or investors.
- Positioning against competitors by capability rather than feature lists.
- After years of growth, nobody knows the full feature set.

## Steps
1. List user jobs first, in the form "When [situation], I want to [motivation], so I can [outcome]". Group into 4 to 8 job areas from interviews and support data.
2. Inventory capabilities from the product, docs, settings pages, API reference and changelog. A capability is a user-level ability ("schedule reports"), not a screen or component.
3. Organize into a hierarchy: job area, capability, sub-capability. Keep it to 3 levels.
4. For each capability record:
   - Jobs served and target segments.
   - Maturity: 0 missing, 1 basic, 2 usable, 3 strong, 4 differentiating.
   - Usage: share of active accounts using it in the last 30 days.
   - Quality signals: support tickets, satisfaction, known defects.
   - Owner team and key dependencies.
5. Add competitor columns for the top 2 or 3 rivals with the same maturity scale, using public sources and dated notes.
6. Mark gaps: high-importance jobs where maturity is 0 to 1, or where competitors are 2 or more levels ahead.
7. Mark waste: low-usage, high-cost capabilities that are candidates to simplify or retire.
8. Visualize as a heat map grid (job areas as columns, capabilities as rows, color by maturity) or a layered diagram. Keep the source table as the truth.
9. Derive roadmap themes: close critical gaps, deepen differentiators, retire waste. Each theme links to the capabilities it moves.
10. Refresh every quarter from usage data and the changelog.

## Checks (done when)
- Every capability links to at least one user job.
- Maturity and usage are filled for every capability, or marked unknown.
- Gaps and retirement candidates are explicitly listed.
- Competitor ratings carry sources and dates.
- Roadmap themes reference specific capabilities.

## Pitfalls
- Listing screens and components instead of user abilities; the map becomes an architecture diagram.
- Rating maturity by internal pride rather than usage and customer feedback.
- Too much granularity (hundreds of rows) that nobody maintains; stay at a level a leader can read.
- Ignoring the cost side, which hides retirement opportunities.
- Letting the map drift from reality; tie refreshes to quarterly planning.
