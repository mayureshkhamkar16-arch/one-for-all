---
name: recsys-pipeline
description: Builds a recommendation pipeline with candidate generation, ranking, business rules, offline metrics and online testing for products or content.
category: data
triggers: [recommendation system, recommender, recsys, personalization, related items, collaborative filtering, ranking model, you may also like]
agents: [ai-engineering-master, backend-data-master, growth-master]
---
# Recommendation pipeline

A recommender that starts with a strong simple baseline, adds learned ranking where it pays off, and proves value in an online test.

## When to use
- Adding "related items", "for you" or "next to watch" features.
- A catalog is too large for users to browse effectively.
- Existing recommendations are popularity only and engagement is flat.
- Planning the architecture for personalization at scale.

## Steps
1. Define the objective and the surface: what is recommended, where, how many slots, and the success metric (click-through, add to cart, watch time, retention). Add guardrails such as diversity and return rate.
2. Log interactions with context: user id, item id, event type (view, click, purchase), timestamp, surface, and position shown. Log impressions too; without them you cannot compute click-through or train unbiased rankers.
3. Baselines first: most popular in the last N days per segment, and item-to-item co-occurrence ("bought together") with a normalization such as cosine or lift. Ship these as the control.
4. Candidate generation (retrieve hundreds from millions): co-occurrence, matrix factorization (implicit ALS), or a two-tower embedding model with approximate nearest neighbor search. Blend several sources.
5. Ranking (order tens to hundreds): a gradient boosted model or neural ranker over user, item, and context features, trained on impressions with clicks or conversions as labels.
6. Business rules last: remove out-of-stock, already purchased or blocked items, enforce diversity (no more than K items per category), and apply legal or policy filters.
7. Cold start: content-based similarity from item attributes or text embeddings for new items, and popular or onboarding-based picks for new users.
8. Offline evaluation with a time-based split: recall at K for candidates, NDCG at K or MAP for ranking, plus coverage and diversity. Offline gains are a filter, not proof.
9. Online A/B test against the baseline on the business metric with guardrails. Watch for position bias and novelty effects.
10. Serving: precompute candidates in batch, rank online within a latency budget (for example under 100 ms p95), cache per user, and fall back to popular items on errors.

## Checks (done when)
- Impressions and interactions are logged with position and surface.
- Baseline is live and measured before learned models.
- Offline metrics use a time-based split with no future data.
- Online test result on the business metric is recorded.
- Fallback path works when the model service is down.

## Pitfalls
- Training only on clicks without impressions learns from what was shown, reinforcing popularity bias.
- Random train and test splits leak future interactions and inflate offline metrics.
- Recommending items the user just bought or cannot buy erodes trust; filter them.
- Filter bubbles and low catalog coverage; measure and enforce diversity.
- Using personal data for personalization without consent where required by local privacy law.
