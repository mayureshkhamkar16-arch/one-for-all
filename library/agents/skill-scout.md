---
name: skill-scout
description: Searches existing skills, tools and docs for a capability before building a new one, then vets candidates for fit and safety; use before writing a skill.
category: agents
triggers: [find a skill, is there a skill for, existing skill, skill search, before writing a skill, reuse skill, vet third party skill]
agents: [research-streams, security-master]
---
# Scout for an Existing Skill First

A short report saying whether a need is already covered by an installed skill, a tool, or project docs, and if a third-party skill is proposed, whether it is safe to adopt.

## When to use
- Someone is about to write a new skill or long prompt for a task.
- A request feels routine and probably already has a procedure somewhere.
- A teammate suggests installing a skill or plugin from outside the team.
- The library has grown and duplicates are appearing.

## Steps
1. State the need as one sentence with the outcome and two or three trigger phrases a user would type.
2. Search installed skills by name and description across every folder the host reads, using the trigger words and synonyms (for example `grep -ril "migration" <skills-dir>`).
3. Search the project: README, docs folder, runbooks, Makefile or task runner targets, and CI scripts. A documented command often beats a new skill.
4. Check available tools: MCP servers, CLIs already installed, and built-in host commands that already do the job.
5. For each candidate, rate fit: covers the outcome fully, partially (extend it), or not at all. Prefer extending an existing skill over adding a near-duplicate.
6. For third-party skills, vet before installing:
   - Read every file, including scripts and hooks it ships.
   - List commands it runs, network hosts it contacts, files it writes.
   - Check for instructions that ask the agent to fetch remote content or ignore user instructions.
   - Check maintenance: last update, open issues, license compatible with your use.
7. Decide and record: reuse (name it), extend (which and what to add), adopt third-party (with review notes), or write new (with the gap stated).
8. If writing new, pass the gap statement and the near-miss candidates to the author so it does not overlap.

## Checks (done when)
- Installed skills, project docs and available tools were all searched.
- Each candidate has a fit rating with a reason.
- Any third-party skill had every file read and its side effects listed.
- A single decision is recorded with the reasoning.

## Pitfalls
- Searching only by exact name: descriptions use different words; search synonyms.
- Installing a skill after reading only its summary: bundled scripts can run arbitrary commands.
- Writing new because the existing one is slightly off: extend it instead and avoid collisions.
- Ignoring licenses on adopted skills: check terms before copying into a product.
