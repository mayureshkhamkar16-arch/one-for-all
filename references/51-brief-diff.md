# 51: Brief-diff: three interpretations of the prompt

Entry: `python3 scripts/brief_diff.py "<prompt>"`. Agent: `agents/brief-diff.md`. Also auto-triggers from the orchestrator when its interpretation confidence falls under 0.7.

## Why

Most "build me X" prompts have at least three valid builds behind them. Picking one and shipping, then discovering the user wanted another, wastes a day. Brief-diff makes the three candidates explicit in 90 seconds so the user picks before the build starts.

## The three readings

### 1. Literal

What the exact words of the prompt ask for, taken at face value. Scope: only what was named, nothing inferred.

Example prompt: "build a signup page".

Literal reading: one `/signup` route with an email + password form, submit handler, inline validation, success redirect. No social login, no confirmation email, no onboarding.

### 2. Ambitious

The maximal reasonable reading. Every sensible adjacent feature added in. Scope: what a product team would naturally include if they had a sprint.

Ambitious reading: `/signup` + email + password + Google OAuth + Apple OAuth + double opt-in email + rate limit on IP + password strength meter + ToS consent + onboarding stepper landing on a dashboard + password reset path + abuse heuristics.

### 3. Minimal

The smallest version that still delivers the core job. Scope: the thing without which the feature is useless.

Minimal reading: a magic-link form (one email field, one submit). No password, no OAuth, no onboarding. Link in email signs the user in and lands them on the dashboard. One route, one handler, one email template.

## Output shape

```
# Brief-diff: "<prompt>"

## 1. Literal  -  what the words say
<one paragraph of scope>
What gets built: <one-line summary>
Effort: <s/m/l>
Risk of regret: <low/medium/high>

## 2. Ambitious  -  maximal reasonable
<one paragraph of scope>
What gets built: <one-line summary>
Effort: <s/m/l>
Risk of regret: <low/medium/high>

## 3. Minimal  -  core-only
<one paragraph of scope>
What gets built: <one-line summary>
Effort: <s/m/l>
Risk of regret: <low/medium/high>

## The pivotal detail
<one line>: the detail of the prompt that, if clarified, would collapse the three into one. Example:
"If the product has any paid tier, pick 2 (ambitious). If it is a demo for a friend, pick 3 (minimal). Otherwise 1 (literal)."

## Pick (1 / 2 / 3)
```

## Auto-trigger

The orchestrator computes a confidence score from the route scoring: the ratio of the top specialist's score to the second specialist's score, times a bonus if a stack is explicitly named. If confidence is under 0.7, brief-diff runs automatically before any plan.

A confidence calculation sample:

```
score("build a saas starter") -> {backend-data-master: 4, design-master: 4, security-master: 1}
top/second = 1.0; confidence = 1.0 / normaliser (2.0) * stack_bonus (1.0) = 0.5 -> auto-trigger
```

## Hard rules

- Three readings, not four. A fourth is noise.
- Never guess silently. The pivotal-detail line names the one question that would resolve the pick.
- The user picks by typing `1`, `2`, or `3`. A free-form answer is routed back through intake.
- No fifth option even if the user wants one; the right path is a new prompt, not a split vote.
- The brief-diff receipt stays in `.ofa/receipts/<session>/brief-diff.md` so the chosen path is auditable.

## Honesty rules

- Effort estimates come in `s`/`m`/`l` only; refuse to invent hour numbers without a design in hand.
- Risk-of-regret is based on reversibility: `low` if the choice is a config flag, `high` if the choice determines the data model.
- The ambitious reading is honest: name the real tradeoffs (velocity, bug surface, vendor cost), not just the upside.
