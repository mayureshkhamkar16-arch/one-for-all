---
name: skill-stocktake
description: Inventories installed agent skills, finds overlaps, stale or unused entries and trigger collisions; use to produce a keep, merge or retire list.
category: agents
triggers: [skill inventory, audit skills, too many skills, duplicate skills, unused skills, clean up skills, skill library review]
agents: [context-curator, slop-guard]
---
# Take Stock of an Agent Skill Library

A table of every skill with its purpose, usage and health, and a decision for each (keep, fix, merge, retire), so the library stays small and every skill earns its place.

## When to use
- The skill list has grown past what anyone can remember.
- Agents load the wrong skill or two skills fight over the same request.
- Skill descriptions alone take a noticeable share of the context window.
- Tools, commands or conventions changed and skills may be stale.

## Steps
1. List every skill from every location the host reads (project, user, plugin folders). Record path, name, description, line count and last modified date.
2. Measure usage where possible: host logs of which skills loaded, or search past session transcripts for skill names. Mark skills unused in the last 60 to 90 days.
3. Group by job. Put skills with overlapping descriptions or trigger words side by side. Two skills that answer the same request are a collision.
4. Check health per skill:
   - Description says what and when in user vocabulary.
   - Commands, flags and paths still exist (run or dry-run a sample).
   - Steps match current project conventions.
   - It stands alone without hidden dependencies.
5. Score each: keep (healthy and used), fix (used but stale or vague), merge (overlaps another), retire (unused and not needed).
6. For merges, keep the better-triggered name, fold in the unique steps from the other, and redirect or delete the loser.
7. Measure the context cost of skill metadata before and after (count tokens of all descriptions together).
8. Apply changes through version control with a short changelog, and set a recurring review (for example quarterly).

## Checks (done when)
- A table lists every skill with location, usage and decision.
- No two remaining skills share the same primary trigger.
- Every kept skill's commands were spot-checked against the current setup.
- Retired skills are removed from all locations the host reads.
- Before and after metadata token counts are recorded.

## Pitfalls
- Judging by name only: read the body, names often mislead.
- Retiring rarely used but critical skills (incident response, release): mark them keep with a reason.
- Merging into one huge skill: keep each focused on one job.
- Forgetting user-level or plugin copies: a retired skill keeps loading from another folder.
- One-time cleanup only: libraries regrow; schedule the next stocktake.
