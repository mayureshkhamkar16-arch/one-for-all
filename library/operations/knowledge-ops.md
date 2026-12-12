---
name: knowledge-ops
description: Builds and maintains a team knowledge base with page types, ownership, review dates and search-friendly structure so answers stay findable and current.
category: operations
triggers: [knowledge base, team wiki, internal docs, stale docs, faq page, how-to page, document decisions, wiki cleanup]
agents: [docs-master, project-memory, context-curator]
---
# Knowledge Operations

The knowledge base answers the top recurring questions, every page has an owner and review date, and stale pages are found before they mislead someone.

## When to use
- The same questions repeat in chat every week.
- The wiki exists but nobody trusts it.
- Onboarding takes too long because knowledge sits in heads.
- Feeding internal docs to an assistant or search tool.

## Steps
1. Collect demand: export the last 60 days of help-channel questions and support macros, cluster them, and rank by frequency.
2. Use four page types only, each with a template:
   - How-to: goal, prerequisites, numbered steps, verification.
   - Reference: tables of facts (limits, endpoints, contacts).
   - Explanation: why things are the way they are.
   - Decision record: context, options, decision, date, owner.
3. Write the top 20 answers first. Title each page as the question people type ("How do I rotate the API key?").
4. Add a header block on every page: owner (a team, not one person), last reviewed date, status (current, outdated, archived).
5. Set review cadence by risk: 90 days for procedures that touch production or money, 12 months for explanations.
6. Run a monthly stale report: pages past review date, pages with no views in 6 months, pages owned by departed people. Owners update, merge or archive.
7. Link, do not copy. One canonical page per fact; other pages link to it.
8. Close the loop: when a question is answered in chat, reply with the page link or create the page.
9. If an assistant reads the base, keep pages chunkable: short sections with descriptive headings, no key facts only in images.

## Checks (done when)
- The top 20 recurring questions each have a page and are linked from the home page.
- Every page shows owner, status and a review date in the future.
- The stale report has no overdue page older than one cycle.
- Search for 5 sample questions returns the right page in the top 3.
- No fact is maintained in two places.

## Pitfalls
- Migrating everything from the old wiki; migrate the pages people use and archive the rest.
- Owners as individuals; when they leave, pages orphan. Use team owners.
- Long narrative pages that bury the steps; put the answer in the first lines.
- Screenshots of config as the only source; they cannot be searched or diffed.
- Storing secrets or customer personal data in pages; link to the vault or system of record instead.
