---
name: deep-research
description: Runs multi-source research with a question plan, parallel searches, source grading and cited synthesis; use for decisions that need evidence, not recall.
category: agents
triggers: [deep research, research this topic, compare options with sources, literature review, find evidence, cited report, investigate question]
agents: [research-streams, source-verifier, council]
---
# Do Deep Research With Sources

A cited answer to a specific question, built from several independent sources, with each claim traceable and the confidence and gaps stated.

## When to use
- A technical or product decision depends on facts that may have changed recently.
- Comparing tools, vendors, standards or approaches.
- The model's memory is likely outdated or uncertain on the topic.
- Stakeholders need sources they can check.

## Steps
1. Write the question precisely, with scope (time range, region if relevant, domain) and the decision it informs. Define what a good answer contains.
2. Break it into 3 to 7 sub-questions that can be answered independently.
3. For each sub-question, plan searches with varied phrasing and source types: official docs and specifications, release notes, standards bodies, peer-reviewed papers, reputable practitioner write-ups, and issue trackers for real-world problems.
4. Run sub-question searches in parallel where the tooling allows. Read the actual pages, not just search snippets.
5. Grade each source: primary or secondary, date, author expertise, possible bias (vendor writing about itself), and whether it gives evidence or opinion.
6. Extract claims with a citation each (URL and date accessed). Note when sources disagree and why.
7. Cross-check important claims with at least two independent sources; a single source is marked as such.
8. Synthesize: answer first, then supporting points per sub-question, then disagreements, gaps and confidence (high, medium, low with reason).
9. List what would change the conclusion and what to check again later (for example, a beta feature).

## Checks (done when)
- Every factual claim has a citation.
- Key claims are supported by two or more independent sources or flagged.
- Sources are dated, and anything older than the decision needs is flagged.
- Disagreements and gaps are stated, not smoothed over.
- The answer directly addresses the original question and decision.

## Pitfalls
- Citing search snippets without reading the page: snippets mislead. Open the source.
- Vendor marketing as evidence: label it and seek independent confirmation.
- Stale sources for fast-moving topics: check publication and update dates.
- Fabricated or misattributed citations: every link must be one that was actually opened.
- Answering a broader question than asked: keep to the decision at hand.
