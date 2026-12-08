# 31 - GAN self-review for plans

Three agents circling one AG2 plan. The plan does not reach the user until the triad signs off.

## Flow

```
plan-generator  --->  plan-critic  --->  plan-evaluator
      ^                                        |
      |________________ revise ________________|
                        (max 2 rounds default, 3 with --deep)
```

1. `plan-generator` writes the draft.
2. `plan-critic` writes an attack report.
3. `plan-evaluator` scores on a 100-point rubric.
4. If score ≥ 80 and verdict is `ship`, surface the plan to the user.
5. If `revise`, generator revises; back to step 2.
6. After two `revise` rounds (three with `--deep`), surface all critiques and the current draft to the user and ask for arbitration.
7. Two `reject` outcomes in a row stops the loop; the user reshapes the request.

## Cost (cheap by default, deep when it matters)

Routing per reference 25, default:

- `plan-generator`: **XL**. The plan shapes the next week; the one big brain lives here.
- `plan-critic`: **L**. The adversarial lens needs a different brain, not the biggest. Breaking a plan is often easier than writing one.
- `plan-evaluator`: **M**. The rubric is deterministic; scoring deterministic work with a small model is correct.

Default cost per round: **1 XL + 1 L + 1 M**. Two rounds worst case: **2 XL + 2 L + 2 M**. Down from the XL/XL/XL original (`6 XL`) by ~70% in tokens without quality loss; the rubric is empirical, not generative.

`--deep` flag bumps critic to XL and raises the round cap to three, for migrations, pricing moves, security and legal changes.

## Why three agents

- Writing a plan and attacking a plan use different muscles. One head does one well and the other poorly.
- Scoring outside the generator avoids rubber-stamping.
- The critic is explicitly adversarial; a single reviewer softens in practice.

## Overhead

- Three agent calls per round, up to three rounds. Worst case nine XL calls. In practice the plan converges in one or two rounds on well-shaped requests.
- Tokens: critic and evaluator read the plan, the ledger entries, and the rubric; neither needs the full repo.

## When to run the triad

- `/ofa-gan` flag on any `/ofa-plan` call.
- Default for plans flagged high-impact (production launch, data migration, pricing change, security change, legal change).
- Default off for small bug fixes and routine refactors.

## When NOT to run the triad

- Trivial changes where the plan is one paragraph; the overhead exceeds the gain.
- Time-sensitive incidents; `/ofa-incident` runs serially, not adversarially.
