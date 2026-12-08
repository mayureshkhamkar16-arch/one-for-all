# 41 - Council Framework (the shared pattern for every jury)

The `design-jury` showed the value: ten simulated audience perspectives beat one critic because each persona catches what the others miss. The pattern generalizes. Design, legal, security, product, code, launch - any decision that would benefit from a cross-functional review benefits from a jury.

This reference defines the SHARED structure every jury must follow. Future juries (translation, pricing, VC-pitch, UX-research) plug into the same contract.

## The shape of a jury

Every jury follows this contract:

1. **A fixed persona set (6-12 personas), each with:**
   - a role / profile
   - a bias (what they love, what they hate)
   - the lens they apply when scoring

2. **A single input artifact** (file path, URL, draft markdown, HTML, CSS, SQL schema, legal policy, PR diff, launch plan).

3. **A scoring call** for each persona:
   - Score 1-10 (how well does this serve ME / my lens)
   - 2-3 sentences of feedback in that voice (praise + critique + recommendation)

4. **An aggregation step:**
   - Scores table (persona | score)
   - Weighted average (per audience override, see below)
   - Dissent map (who loved it most, who hated it most, biggest gap)
   - Top 3 agreed fixes (changes that would raise the average by 2+)

5. **A verdict:**
   - `ship`: average >= 7.5 AND no persona below 5
   - `revise`: average 6.0-7.4 OR any persona below 5
   - `rethink`: average < 6.0 OR three or more personas below 5

6. **A loop:**
   - On `revise`, apply the top 3 fixes via the specialist agent, re-run jury
   - Max 3 rounds
   - On the 3rd `revise`, surface all three reports to the user to arbitrate

## Where each jury runs

| Jury | Agent file | Command | Input artifact |
|---|---|---|---|
| Design | agents/design-jury.md | /ofa-jury | HTML/CSS/compiled UI |
| Legal | agents/legal-jury.md | /ofa-legal-jury | policy, contract, legal question markdown |
| Security | agents/security-jury.md | /ofa-security-jury | threat model, architecture, auth flow |
| Product | agents/product-jury.md | /ofa-product-jury | PRD, roadmap, feature spec |
| Code review | agents/code-review-jury.md | /ofa-code-jury | PR diff, commit range, file path |
| Launch | agents/launch-jury.md | /ofa-launch-jury | launch checklist, GTM plan |

## Audience override (always optional)

If the brief names a primary audience, weight those personas 2x in the average. The weight is declared at the top of the jury report so the user knows how the score was computed.

Examples of common weighting:

- Design jury weighted 2x for "developers": dev-tool user, designer-dev, brutalist
- Design jury weighted 2x for "enterprise": enterprise buyer, 60-year-old, product manager
- Design jury weighted 2x for "gen z / consumer": Gen Z, maximalist, accessibility
- Legal jury weighted 2x for "US consumer-tech": US lawyer, pragmatic in-house
- Legal jury weighted 2x for "EU SaaS": EU lawyer, pragmatic in-house
- Security jury weighted 2x for "financial services": compliance auditor, CISO
- Product jury weighted 2x for "developer-tool launch": dev-tools PM, growth PM
- Code review jury weighted 2x for "money / auth / data mutation": security dev, test engineer

## When to call a jury

Always:
- Before shipping a user-visible design
- Before publishing a privacy policy or terms of service
- Before a security-sensitive change goes to production
- Before pushing a feature spec to engineering
- Before pressing the launch button on a public release

Sometimes:
- On a code review that touches money, auth, data mutations
- On a product pricing decision
- On a marketing copy draft

Rarely:
- On internal tooling with zero user exposure
- On a trivial typo PR
- On a one-off research spike

## Juries vs critics

- A **critic** (like `design-critic`, `plan-critic`) is ONE adversarial voice measuring craft against a scorecard. It is deterministic in style; it looks for specific failures.
- A **jury** is MULTIPLE audience voices measuring fit for their context. It is sampling-based; it reveals which audiences the artifact serves well and which it fails.

Both exist in v2.5+. Use them together:
1. Critic runs first (is the craft right?).
2. Jury runs second (does it serve the audience?).
3. If critic approves but jury splits hard (gap > 4), the artifact is a craft success and an audience fail. Revise toward the dissenters.

## Juries vs the multi-model council

- The `council` meta-agent (in `agents/council.md`, invoked by `/ofa-council`) calls several AI models (Anthropic + OpenAI + Google) on the SAME question. It reveals where models agree and where they diverge.
- A `jury` runs ONE model (or the same one) that simulates several audience perspectives. It reveals where the artifact serves which audience.

Both exist and are complementary. A high-stakes decision can route:
1. Jury first (which audiences does this serve?)
2. Council second (do independent models agree with the jury verdict?)

The `/ofa-council` dispatcher command (updated in v2.6) picks which flavor to run based on the topic:
- Design question -> design-jury
- Legal question -> legal-jury
- Security question -> security-jury
- Product decision -> product-jury
- Code question -> code-review-jury
- Launch readiness -> launch-jury
- General hard decision -> multi-model council (the original)

## Report format (every jury uses this)

```
# <Topic> jury report (<date>)

**Input:** <file path or URL>
**Audience weighting:** <none | 2x for X>
**Round:** <N of 3>

## Scores

| Persona | Score |
|---|---|
| <Persona 1> | X/10 |
| <Persona 2> | X/10 |
| ... | ... |
| **Weighted average** | **X/10** |

## Per-persona feedback

### <Persona 1 name>
<Score> - <one sentence praise> - <one sentence critique> - <one sentence recommendation>

### <Persona 2 name>
...

## Dissent map

- Highest score: <persona> (X/10) because <one sentence>
- Lowest score: <persona> (X/10) because <one sentence>
- Biggest gap: X points between <persona A> and <persona B>, meaning <interpretation>

## Top 3 agreed fixes

1. FIX: <specific change with file-line reference>
   AGREED BY: <N personas>
   EXAMPLE: "<one persona's exact words>"

2. FIX: ...
3. FIX: ...

## Verdict

<ship | revise | rethink>

Rationale: <one paragraph>
```

## Hard rules for all juries

- Each persona writes in their own voice. Do not merge voices.
- Scores reflect fit for the persona's lens, not overall quality.
- A unanimous `ship` requires the agreed-fixes list to be empty or trivial; otherwise `revise` wins.
- A jury never edits the artifact. The specialist agent (design-master, legal-compliance, security-master, etc.) applies the fixes.
- The user arbitrates on round 3 if the loop does not converge.

## Model class per jury

Default: M (medium) is enough for most jury runs because one call emits all persona votes in structured format.

Upgrade to L when:
- Round 2+ (the harder cases survive to later rounds)
- Jury split is wide (gap > 4) and the agreed fixes list is complex
- The decision is high-impact (launch, legal filing, security production change)

Upgrade to XL rarely:
- Flagship launches
- Legal documents that will be publicly filed
- Security incidents

## Why this pattern works

The council / jury pattern beats single-voice review because:

1. **Independent perspectives catch orthogonal failures.** A legal expert does not see UX slop; a designer does not see GDPR violations.
2. **Dissent surfaces risk.** If one persona hates what nine love, that persona's objection is often the thing that matters at scale.
3. **Agreed fixes are bulletproof.** Three personas from different backgrounds asking for the same change = a change worth making.
4. **Audience weighting routes attention.** If the artifact serves enterprise users, enterprise voices should decide, not generalist ones.
5. **The loop forces convergence.** Three rounds max forces the specialist to actually address the critique instead of hand-waving.

This file is the contract. Every new jury agent MUST follow it. The `/ofa-council` dispatcher reads this file to know which jury handles which topic.
