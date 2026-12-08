---
description: Run the GAN self-review triad on a plan (generator, critic, evaluator). Three rounds max. Plan surfaces to user only at score ≥ 80.
---

Load `one-for-all`. Follow `references/31-gan-plan.md`.

Flow:

1. `plan-generator` writes the AG2 draft to `.ofa/plan-canvas.md`.
2. `plan-critic` attacks it; critique at `.ofa/plan-critique-<round>.md`.
3. `plan-evaluator` scores on 100; eval at `.ofa/plan-eval-<round>.md`.
4. If score ≥ 80 and verdict `ship`, show the plan to the user.
5. If `revise`, back to step 2 (max 3 rounds).
6. On exhaustion, show every artifact and ask the user to arbitrate.

Rules:

- Default cost per round: 1 XL (generator) + 1 L (critic) + 1 M (evaluator). Max two rounds.
- `--deep` flag bumps the critic to XL and raises the round cap to three; use only for migrations, pricing, security, legal.
- Trivial requests skip the triad; the orchestrator decides.
- Production launches, migrations, pricing, security, and legal changes default to GAN on.

Parse $ARGUMENTS: if it contains `--deep`, set round cap to 3 and critic class to XL; otherwise default (2 rounds, critic L, evaluator M). Strip the flag from the scope before passing it to `plan-generator`.

Scope: $ARGUMENTS
