---
name: research-ops
description: Runs desk research end to end: frames the question, gathers sources, grades evidence, tracks citations and delivers a sourced brief with confidence levels.
category: operations
triggers: [research brief, desk research, compare options, find sources, literature scan, market scan, cite sources, evidence summary]
agents: [research-streams, source-verifier, competitor-radar]
---
# Research Operations

A research question turns into a short brief where every claim has a source, conflicting evidence is shown, and confidence is stated.

## When to use
- A decision needs facts from outside the team.
- Comparing vendors, tools, methods or markets.
- Someone asks "what does the evidence say about X".
- Building a repeatable research process for a team.

## Steps
1. Frame the question in one sentence with the decision it feeds, the scope (region, period, segment) and the deadline.
2. Split it into 3 to 6 sub-questions. Each must be answerable with evidence.
3. Pick source types per sub-question and rank by reliability: primary data and official documentation, peer-reviewed work, reputable reporting, vendor material, forums.
4. Keep a source log with: id, title, publisher, date, URL, type, what it supports, access date.
5. Read with skepticism: who funded it, sample size, date, whether the claim is the source's own or quoted.
6. Grade each finding: strong (several independent reliable sources agree), moderate (one reliable source), weak (single low-reliability or old source).
7. Look for disconfirming evidence on purpose for the top 3 claims.
8. Write the brief:
   - Answer first, in 3 to 5 bullets with confidence.
   - Findings per sub-question with citations like `[S4]`.
   - Conflicts and gaps.
   - What would change the conclusion.
9. Hand off the source log with the brief so others can verify.

## Checks (done when)
- Every factual sentence in the brief cites a source id in the log.
- Each key claim has a confidence grade.
- At least one disconfirming search was run for each top claim and recorded.
- Sources are dated and none older than the agreed window without a note.
- A reviewer can open each cited URL and find the claim.

## Pitfalls
- Searching for confirmation of a preferred answer; write the disconfirming queries first.
- Citing a summary of a study instead of the study.
- Treating vendor benchmarks as neutral; label them as vendor claims.
- Fabricated or hallucinated citations; only cite sources actually opened and read.
- Mixing regions or years silently; state scope on every number.
