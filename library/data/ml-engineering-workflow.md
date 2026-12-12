---
name: ml-engineering-workflow
description: Runs an end-to-end ML project from problem framing and baseline through evaluation, deployment, monitoring and retraining.
category: data
triggers: [machine learning project, mlops, model deployment, model monitoring, baseline model, ml pipeline, model registry, drift]
agents: [ai-engineering-master, observability-watchdog, devops-master]
---
# ML engineering workflow

A model that solves a defined business problem, beats a simple baseline offline and online, and is monitored and retrainable in production.

## When to use
- Starting a predictive feature (ranking, classification, forecasting, scoring).
- A notebook model needs to go to production.
- A production model's quality degraded and nobody knows why.
- Setting up shared practices for a team shipping models.

## Steps
1. Frame the problem: the decision the model supports, the prediction target, when the prediction is made, the cost of false positives vs false negatives, and the business metric it should move.
2. Check if rules or heuristics are enough. Build a baseline (majority class, last value, simple logistic or gradient boosted model) before anything complex.
3. Data: define the label precisely, build training data with point-in-time correctness (only features known at prediction time), split by time or group to avoid leakage, and version datasets.
4. Offline evaluation: pick metrics that match costs (precision at k, recall at a fixed precision, calibrated probabilities, MAE). Report on slices (region, device, new vs returning users) to catch hidden failures.
5. Track experiments: config, code version, data version, metrics, artifacts in a tracker. Register the chosen model with its metadata in a model registry.
6. Fairness and risk review for models affecting people: check performance gaps across relevant groups, document intended use and limits in a model card, and escalate to legal or compliance when decisions affect credit, employment, health or similar high-impact areas.
7. Serving: batch scoring when latency is not needed; online service with a fixed feature contract when it is. Share feature code between training and serving to avoid skew.
8. Release safely: shadow mode (predict but do not act), then canary or A/B test against the baseline on the business metric.
9. Monitor: input feature drift (population stability index or distribution distance), prediction distribution, latency, error rate, and actual quality when labels arrive. Alert on thresholds.
10. Retrain on a schedule or on drift, using the same pipeline, and only promote if the new model beats the current one on a fixed holdout and slices.

## Checks (done when)
- Baseline score is recorded and the model beats it on the primary metric and key slices.
- Training data generation is point-in-time correct (tested with a known future-leak case).
- Model card lists data, metrics, limits and owner.
- Online test or shadow results are recorded before full rollout.
- Drift and quality dashboards exist with alert owners.

## Pitfalls
- Optimizing a proxy metric (AUC) that does not move the business metric.
- Train and serve skew from reimplementing features in a different language or service.
- Labels that arrive late make online quality invisible for weeks; plan proxy metrics.
- Feedback loops where model decisions shape future training data; keep an exploration or holdout slice.
- Retraining automatically without a promotion gate ships regressions.
