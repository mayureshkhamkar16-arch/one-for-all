---
name: skill-compliance-check
description: Validates skill files against a house format with a lint script and spot-tests that agents follow them; use in CI or before merging new or edited skills.
category: agents
triggers: [lint skills, validate skill format, skill compliance, check skill frontmatter, skill ci check, skill quality gate]
agents: [slop-guard, ci-pipeline, qa-jury]
---
# Check Skills Against the House Format

Every skill file passes an automated format check in CI, and a sample is tested to confirm agents actually follow the steps.

## When to use
- A team or repo has a written skill format and many contributors.
- Skills are generated or edited by agents and need a gate before merge.
- Skills render or load inconsistently because of malformed frontmatter.
- You want quality to stay even as the library grows.

## Steps
1. Write the format as rules a script can test: required frontmatter keys, allowed values, length bounds for description and body, required section headings in order, bullet counts per section, banned characters, and file name equal to the `name` key.
2. Implement the linter in the repo's main scripting language with no network access. Parse frontmatter with a strict parser or exact regex; report `file:line: problem` for each issue and exit non-zero on any.
3. Add content rules that catch common slips: placeholder text left in (`TODO`, `<fill in>`), secrets patterns (long hex or `sk-` style strings), links to local absolute paths, and duplicate `name` values across files.
4. Check cross-references: any agent, tool or skill id mentioned in frontmatter must exist in the allowed list.
5. Run it locally and in CI on every change to the skills folder:
   ```bash
   python3 scripts/check_skills.py library/
   ```
6. Behavioural spot-check: for a sample of changed skills, run one realistic prompt with the skill loaded and compare the agent's actions to the steps. Record pass or deviation.
7. Fix the skill, not the linter, unless the rule itself is wrong; rule changes need their own review.
8. Track metrics: files checked, failures per rule, and spot-check pass rate over time.

## Checks (done when)
- The linter runs in CI and blocks merges on failure.
- Every rule in the written format has a matching automated test or is listed as manual.
- The whole library passes with zero violations.
- At least one behavioural spot-check is recorded per batch of new skills.

## Pitfalls
- Loose regexes that pass malformed frontmatter: test the linter itself on known bad files.
- Format-only checks: a perfectly formatted skill can still give wrong commands. Spot-test behaviour.
- Silencing rules to get green: fix the content or change the rule through review.
- Linter that needs network or a heavy toolchain: contributors skip it. Keep it standard-library only.
