---
name: patent-data-search
description: Searches patent databases by keywords, classification codes and families to map prior art and competitors, with documented queries and legal caveats.
category: data
triggers: [patent search, prior art, patent landscape, cpc classification, ipc code, patent family, freedom to operate, espacenet]
agents: [research-streams, legal-compliance, competitor-radar]
---
# Patent data search and landscaping

A documented patent search across offices that groups results by family, maps technologies and players, and states clearly what it does not cover.

## When to use
- Checking prior art before filing or before investing in an idea.
- Mapping competitors' patent activity in a technology area.
- Finding licensing partners or expired patents that are free to use.
- Preparing input for a patent attorney.

## Steps
1. Write the invention or technology as 3 to 5 key concepts, then list synonyms, technical variants and terms in other languages for each concept.
2. Find classification codes: search a few known relevant patents and note their CPC (Cooperative Patent Classification) and IPC codes. Classification searches catch documents that use unexpected wording.
3. Pick sources for worldwide coverage: free tools such as Espacenet (EPO), Google Patents, WIPO PATENTSCOPE, and national office databases (for example USPTO, JPO, CNIPA, KIPO), or a commercial database if available. Note each source's coverage dates and languages.
4. Build queries combining concepts with AND, synonyms with OR, and classification codes; use proximity operators where the tool supports them. Search titles, abstracts and claims separately when possible.
5. Group results by patent family (the same invention filed in several countries) so each invention is counted once. Note the earliest priority date per family.
6. Read status carefully: kind codes distinguish applications and granted patents (for example A vs B in many offices), and legal status (pending, granted, lapsed, expired) is country specific. Check status in the national register before relying on it.
7. Screen: titles and abstracts first, then claims of the relevant families. Claims define what is protected, not the description.
8. Landscape analysis: count families by year of priority, applicant (normalize company name variants), country and classification. Visualize trends and white spaces.
9. Include non-patent literature (papers, standards, products) for prior art, since it counts too.
10. Record every query, source, date and result count in a search log.

## Checks (done when)
- Search log lists sources, queries, classification codes, dates and counts.
- Results are grouped by family with priority dates.
- Applicant names are normalized before counting.
- Legal status of key patents is checked in the relevant national register.
- Report states coverage limits and that it is not a legal opinion.

## Pitfalls
- Treating a search as a freedom-to-operate or validity opinion; escalate to a registered patent attorney or agent before product, filing or litigation decisions.
- Keyword-only searches miss patents with unusual terminology; add classification searches.
- Counting each country filing as a separate invention inflates numbers; count families.
- Assuming a published application is enforceable, or that a patent is valid everywhere.
- Recent applications are unpublished for about 18 months after priority, so the latest activity is invisible.
