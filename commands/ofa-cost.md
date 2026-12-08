---
description: Estimate the cloud cost of the current plan before deploy. Reads infra files (Terraform, SAM, serverless.yml, Dockerfile, k8s manifests) and emits a monthly-cost preview with named assumptions.
---

Load `cloud-finops-master`. Scan the repo for infra files, estimate monthly spend per service (compute, storage, egress, database, queue, CDN, build-minutes, logs), and return a table with assumptions.

Numbers are estimates, not quotes. Pricing snapshot date + currency are stated. Where the config is missing a dimension (e.g., expected traffic), it asks once.

Target: $ARGUMENTS
