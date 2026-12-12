---
name: rules-distillation
description: Distills scattered agent instructions, review comments and lessons into a short, ranked rules file with no conflicts; use when rules files sprawl.
category: agents
triggers: [rules file, distill rules, agent instructions too long, clean up rules, project rules, conflicting instructions, condense guidelines]
agents: [context-curator, unslop, project-memory]
---
# Distill Agent Rules

One short, ordered rules file that states each project convention once, in testable language, with conflicts resolved and anything enforceable moved into tooling.

## When to use
- Instructions are spread across several rules files, READMEs and chat notes.
- The always-loaded rules file is long and the agent ignores parts of it.
- Two rules contradict each other and the agent picks one at random.
- Repeated review comments point to conventions that are not written down.

## Steps
1. Gather sources: every rules or memory file the host loads, contributing guides, lint configs, and the last 20 to 50 review comments on agent-made changes.
2. Extract candidate rules as single lines: one behaviour each, with the source noted.
3. Deduplicate: merge rules that say the same thing in different words; keep the clearest wording.
4. Resolve conflicts explicitly: decide which wins, delete the loser, and note the decision with a date. Ask the owner when unsure rather than guessing.
5. Rewrite each rule to be testable: "Use `pnpm`, not `npm`, for installs" instead of "use the right package manager". Add the reason in a few words when it is not obvious.
6. Remove rules the model already follows by default and rules that a tool enforces (formatter, linter, type checker). Point to the tool instead.
7. Rank by impact: safety and data rules first, then build and test commands, then style. Group under short headings.
8. Move topic-specific rules (for example, only for migrations or only for the mobile app) into files loaded on demand, and leave a one-line pointer.
9. Set a size budget for the always-loaded file (for example 100 to 200 lines) and keep it under budget at every change.
10. Validate on 3 recent tasks: run them with the new file and confirm no regressions in convention compliance.

## Checks (done when)
- Each rule appears once and is phrased so a reviewer can say pass or fail.
- No two rules conflict; resolved conflicts are noted.
- Tool-enforced rules are replaced by pointers to the tool.
- The always-loaded file is within its size budget.
- A trial on recent tasks showed equal or better compliance.

## Pitfalls
- Summarizing into vague principles: "write clean code" changes nothing. Keep concrete rules.
- Deleting the reason behind unusual rules: people later remove them as odd. Keep a short why.
- Silently picking a winner in a conflict: confirm with the owner.
- Letting the file regrow: review additions against the budget.
