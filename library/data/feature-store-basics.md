---
name: feature-store-basics
description: Sets up point-in-time correct ML features with shared definitions for offline training and online serving, using a feature store only when needed.
category: data
triggers: [feature store, feast, ml features, point in time join, training serving skew, online features, feature pipeline, feature engineering]
agents: [ai-engineering-master, backend-data-master]
---
# Feature store basics

Features defined once, computed consistently for training and serving, and joined to labels without leaking the future.

## When to use
- Several models reuse the same features (customer spend, item popularity).
- Online predictions need fresh features with low latency.
- Training and production predictions disagree because features are computed differently.
- Deciding whether to adopt a feature store at all.

## Steps
1. Decide if you need one. A single batch model can use a versioned SQL feature table. Adopt a feature store (open source such as Feast, or your cloud platform's offering) when you have multiple models, online serving, and a need to share and govern features.
2. Define each feature with: entity key (customer_id), value type, computation, freshness (how stale may it be), owner, and the source tables. Keep definitions in version control.
3. Store features as time-stamped rows: `(entity_id, feature_value, event_timestamp)`. Never overwrite history in the offline store; history is what makes point-in-time joins possible.
4. Build training sets with point-in-time joins: for each label row at time t, take the latest feature value with timestamp at or before t (and within a maximum age). In SQL this is an as-of join; in Feast it is `get_historical_features` with an entity dataframe holding `event_timestamp`.
5. Materialize the latest values to an online store (Redis, a key-value database) on a schedule or from a stream, and read them at prediction time by entity key.
6. Use the same transformation code for offline and online paths. If a feature is computed at request time (for example, cart value), log the computed value with the prediction so training can reuse exactly that.
7. Log feature values used for every online prediction. These logs become future training data and let you detect skew.
8. Monitor: freshness lag per feature view, null rate, value distribution drift vs training, and online read latency.
9. Govern: mark features containing personal data, restrict access, and apply retention rules to the offline store.

## Checks (done when)
- A test training set built for a past date contains no feature value timestamped after its label time.
- Online and offline values for the same entity and time match within tolerance on a sample.
- Each feature has an owner, freshness target and definition in version control.
- Freshness and null rate alerts exist for online features.
- Prediction logs include the feature values used.

## Pitfalls
- Joining features on the latest snapshot instead of as-of the label time leaks future information.
- Reimplementing a feature in the serving language produces subtle differences (rounding, time zones, null handling).
- Missing online values silently defaulting to zero; define explicit defaults and track how often they are used.
- Adopting a full platform for one model adds operational cost with no payoff.
- Using wall clock time in batch feature jobs makes backfills inconsistent; parameterize by the as-of time.
