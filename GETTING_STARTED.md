# Getting started with one-for-all (first 10 minutes)

Pick one path.

## 1. "I have an idea, build it"

```bash
/ofa-start I want a landing page for my coffee brand with a story-first hero and a pricing page
```

What happens:

1. OFA reads the idea, prints three interpretations (literal, common, ambitious) as concrete drafts.
2. You pick 1, 2, or 3 (or "mix 1 and 3 but drop X").
3. OFA researches, then sends every open question in one message, each with a recommended answer. Answer any, say `yes` to the rest, or skip one; nothing is asked twice.
4. OFA writes the plan and previews it.
5. Say `yes` and OFA starts building in waves (design -> build -> harden -> ship).

Nothing destructive runs without a preview step. Receipts at `.ofa/receipts/`.

## 2. "Audit a project"

```bash
/ofa-audit .
```

Read-only. Returns gap reports from each specialist: security, legal, design, SEO, performance, accessibility.

## 3. "Check my app before launch"

```bash
/ofa-prelaunch .
```

A four-step security audit of your own app, then a privacy, consumer-law and lawsuit-risk check against each country's current law. Read-only until you approve each fix; details go to a git-ignored `AUDIT.md`.

## 4. "Fix one thing fast"

Pick the verb:

- `/ofa-harden <scope>`  for security
- `/ofa-unslop <path>`  for AI-looking designs
- `/ofa-dsa <path>`  for performance / Big-O review
- `/ofa-code-jury <diff>`  for a 6-persona code review
- `/ofa-qa-jury <live-url>`  to let 6 fake customers bang on your deployed site

## 5. "Just chat"

Say what you want in plain words, in any language. OFA refines it to English and routes to the right agents without a verb.

## Common commands (install once, use forever)

Install:

```bash
python3 scripts/install_commands.py
python3 scripts/install_hooks.py
```

The hook pack adds: a destructive-command guard, text-lint on every write, a compaction nudge, a session-resume banner, a stop receipt, and a live handoff (`.ofa/handoff.md`, rewritten after every turn with no model tokens) that a new or compacted session reads instead of the whole chat. In chat AIs without hooks, type `/ofa-handoff` before a long session ends and paste the block into the next chat.

## Tokens: keep the bill small

Default output style is ADHD (reference 24). To drop even further:

```bash
/ofa-combo
```

Combo = ADHD reply shape + ponytail code + caveman density. One command, every reply gets smaller.

Lazy-load only what you need:

```bash
/ofa-only design
/ofa-only backend
/ofa-only legal
```

Loads just those references and agents. Everything else stays dormant.

## Output quality: don't settle for AI slop

Any design output routes through:

1. 47-pattern anti-slop check (reference 36)
2. 32-reference craft canon ranking (reference 37)
3. 11 psychology-driven palette recipes (reference 38)
4. 24 anchor concepts you MUST pick before code (reference 39)
5. 20 tested typography pairings (reference 40)
6. design-critic adversarial score (10 axes, verdict approve/revise/reject)
7. design-jury 10-persona vote (brutalist, maximalist, a11y, Gen Z, enterprise, Awwwards, dev-tool, 60-year-old, PM, designer-dev)

If a draft scores below 98/100 on the critic or 9.8/10 on the jury, OFA revises automatically, up to 5 rounds, then shows you the best draft and what is left.

## Juries (6 full councils + 1 live-site tester)

| When | Command |
|---|---|
| Any UI | `/ofa-jury` |
| Code diff | `/ofa-code-jury` |
| Security review | `/ofa-security-jury` |
| PRD / spec | `/ofa-product-jury` |
| Pricing page | `/ofa-pricing-jury` |
| UX flow | `/ofa-ux-jury` |
| Launch assets | `/ofa-launch-jury` |
| Policy / contract | `/ofa-legal-jury` |
| LIVE URL bugs | `/ofa-qa-jury` |

## What if something breaks

```bash
/ofa-doctor       # honest health check on the install
/ofa-rollback --last --dry-run   # preview an undo of the latest session
/ofa-rollback --last             # actually undo
```

## Full list of verbs

All 106 commands are in `commands/`. You never need to memorise them; `/ofa-start` chains the common path for you.

## The one rule

OFA competes on breadth, not on "we are faster than X". Numbers in the README come from `scripts/bench.py` runs on this repo. No marketing.
