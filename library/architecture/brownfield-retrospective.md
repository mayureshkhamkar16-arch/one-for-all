---
name: brownfield-retrospective
description: Reviews an existing codebase's history, hotspots and incidents to learn what works and what hurts; use before planning major changes to a legacy system.
category: architecture
triggers: [brownfield, legacy codebase, code archaeology, hotspots, churn analysis, retrospective, inherited project, tech debt review]
agents: [understand-anything, archify, project-memory]
---
# Run a brownfield retrospective

A written assessment of an existing system built from evidence (history, churn, incidents, tests), naming the parts to protect, the parts to fix first, and the lessons that shape the next plan.

## When to use
- You inherited a codebase or a team took over a service.
- Before a rewrite, re-platforming or large refactor proposal.
- Delivery has slowed and nobody can say exactly why.
- After a run of incidents in the same area.

## Steps
1. Collect facts before opinions: repository history, issue tracker, incident reports, deploy frequency, test results and on-call notes for the last 6 to 12 months.
2. Find change hotspots (files changed most often):
   ```bash
   git log --since="12 months ago" --format= --name-only | grep -v '^$' | sort | uniq -c | sort -rn | head -30
   ```
3. Cross hotspots with size and complexity (line counts from `cloc` or `tokei`, or your linter's complexity report). Large, complex and frequently changed files are the top refactor candidates.
4. Find knowledge risk: authors per hotspot with `git shortlog -sn HEAD -- <path>`. One dominant author who left means a bus factor problem.
5. Find coupling: files that often change together in the same commit across module boundaries point to a hidden dependency.
6. Map incidents and bugs to modules; count per area. Note recurring causes (config, data migrations, third-party outages).
7. Check safety nets: test coverage per hotspot, CI duration, flaky test count, time from merge to production, rollback ability.
8. Interview two to four people who work in the code: what they fear to touch, what they work around, what docs are wrong.
9. Write the retrospective (two pages max):
   - Keep: parts that are stable and well understood.
   - Fix first: the top three hotspots with evidence and a proposed approach.
   - Lessons: patterns behind incidents and slowdowns.
   - Unknowns: areas needing a spike.
10. Turn "fix first" items into tickets with a characterization-test step before any refactor.

## Checks (done when)
- Hotspot, ownership and incident data are attached or linked, not only summarised.
- Each "fix first" item cites at least two pieces of evidence (churn, incidents, complexity, interviews).
- Knowledge risks are listed with a mitigation (pairing, docs, tests).
- The report fits in two pages and has been reviewed with the current maintainers.
- Follow-up tickets exist with owners.

## Pitfalls
- Judging the code by style alone: weight evidence of pain (churn, incidents) over taste.
- Proposing a full rewrite by default: most value comes from fixing the top hotspots.
- Counting churn from generated files, lock files or vendored code: exclude them from the analysis.
- Blaming individuals in the write-up: focus on systems and constraints.
- Refactoring hotspots without tests first: write characterization tests that pin current behaviour.
