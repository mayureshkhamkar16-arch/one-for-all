---
description: Find the best skill for a need from one-for-all's library, your installed skills, Anthropic's official skills and GitHub, then pick and safely install one.
---

Run the `skill-finder` agent on `$ARGUMENTS` (what you want to do; default: ask in one line).

1. `python3 scripts/skill_finder.py "$ARGUMENTS" --top 5`
2. Show up to 5 options with source and why; let the user pick, option 1 by default.
3. Outside skills only after reading SKILL.md and a clean `python3 scripts/agent_scan.py --path <folder>`.
