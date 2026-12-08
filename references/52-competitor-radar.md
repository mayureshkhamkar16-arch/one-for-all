# 52: Competitor radar

Entry: `python3 scripts/radar.py`. Agent: `agents/competitor-radar.md`. Reads up to 5 URLs from `.ofa/radar.yml`; writes `.ofa/radar/<date>.md`.

## Why

A competitor's homepage is a live PRD. Reading it once a week by hand is tedious; diffing it gives you the deltas that matter: pricing changes, hero-copy tests, new tier, feature additions, speed changes.

## Config shape

```yaml
# .ofa/radar.yml
targets:
  - name: Rival A
    url: https://rival-a.example/
  - name: Rival B pricing
    url: https://rival-b.example/pricing
  - name: Rival C blog
    url: https://rival-c.example/blog
```

Max 5 targets. More than 5 means the signal-to-noise drops; narrow the list.

## What gets diffed

For each target, the script extracts and stores:

1. **Pricing text and tier count**: regex-pulled from elements matching `class*="price"`, `class*="tier"`, `data-testid*="price"`.
2. **Hero copy**: the first `<h1>` plus the first `<p>` after it.
3. **Feature bullets**: text inside `<li>` elements under elements matching `class*="feature"`, or the first `<ul>` of the page when no feature class is present.
4. **Page speed**: a simple TTFB plus full-document-complete timing from `urllib` (not a Lighthouse score; for that, run Lighthouse separately).
5. **Meta**: `<title>`, `<meta description>`, `<meta og:title>`, `<meta og:image>`.

State lives at `.ofa/radar/.state/<target-slug>.json` with a hash per field. Current hash different from stored hash means "changed since last run".

## Hash noise filters

Timestamps, CSRF tokens, rotating ids and session cookies falsely trigger diffs. The hasher strips:

- Digit-only strings of length over 6 (likely timestamps or ids).
- Query strings on URLs inside the extracted blocks.
- `nonce-*` attributes.
- Analytics tracking params (`utm_*`, `gclid`, `fbclid`, `mc_cid`).
- Dates matching `YYYY-MM-DD` or `D MMM YYYY`.
- Price hint regex `[\$₹€£]\s*\d+(?:[.,]\d+)?` is preserved as a normalised token so a real price change still triggers.

## Output shape

```
# Competitor radar  -  2026-12-08

## Rival A (https://rival-a.example/)
### Pricing  -  CHANGED
- was: 3 tiers, Starter $19, Pro $49, Scale $149
- now: 4 tiers, Starter $15, Pro $39, Business $99, Enterprise contact

### Hero copy  -  CHANGED
- was: "Ship faster with the API that doesn't quit"
- now: "The data layer for serious teams"

### Feature bullets  -  unchanged

### Speed  -  faster
- was: TTFB 420 ms, DOM complete 1.8s
- now: TTFB 180 ms, DOM complete 0.9s

### Meta  -  CHANGED
- title: "Rival A  -  Data API" -> "Rival A  -  The Data Layer"
```

An unchanged target gets a single line "no change since last run".

## Hard rules

- Refuses when `OFA_OFFLINE=1`.
- Max 5 targets so the request budget stays tiny.
- One request per target per run; no retries on a non-200.
- Public pages only; a 401 or 403 target is dropped with a note.
- User agent: `one-for-all competitor-radar; +https://github.com/mayureshkhamkar16-arch/one-for-all`.

## Cadence

Manual by default (`/ofa-radar`). The user may set a daily or weekly cron on their side; the script is idempotent and safe to run repeatedly.

## Honesty rules

- A "faster" or "slower" verdict requires at least 30 percent change; smaller deltas are noise.
- A new tier added gets flagged as a price-architecture change, not a simple price change.
- Copy changes are quoted verbatim; never paraphrased in the diff.
- Image deltas are not pixel-diffed; an og:image hash change is flagged but not visualised.

## Follow-ups

The radar output feeds into `/ofa-plan` as context when the user is about to ship something adjacent. Example: a competitor just added a free tier -> the orchestrator surfaces that in the next pricing-jury run.
