---
name: cost-optimization-cloud
description: Cuts cloud spend with tagging, rightsizing, commitments, storage tiering and waste cleanup; use when the bill grows faster than usage or nobody owns costs.
category: devops
triggers: [cloud cost, finops, aws bill, rightsizing, savings plans, reserved instances, spot instances, egress cost, idle resources, cost allocation]
agents: [cloud-finops-master, devops-master]
---
# Cloud Cost Optimization

Spend is attributed to owners, waste is removed, steady load is on discounted pricing, and cost per unit of business value is tracked over time.

## When to use
- The monthly bill jumped and nobody can explain why.
- No one owns cloud costs, or costs cannot be split by team or product.
- Planning commitments (reservations, savings plans, committed use discounts).

## Steps
1. Allocate: enforce tags or labels (`owner`, `service`, `env`, `cost-center`) through IaC defaults and policy; activate them as cost allocation tags in the billing console. Report untagged spend as its own line.
2. Visibility: enable the detailed billing export (AWS CUR or Data Exports, GCP billing export to BigQuery, Azure cost exports) and build a weekly report by service and owner. Set budgets with alerts at 50%, 80% and 100%, plus anomaly detection.
3. Remove waste first: unattached volumes, old snapshots, idle load balancers, unused elastic or static IPs, stopped instances with disks, forgotten dev environments, oversized log retention.
4. Rightsize from data: compare 2 to 4 weeks of CPU and memory p95 to allocation; move to smaller sizes or newer and ARM-based instance families where the software supports them.
5. Schedule non-production: shut down dev and test outside working hours (often a large share of their weekly cost).
6. Commit for steady baseline only: cover the always-on floor with savings plans, reservations or committed use discounts after rightsizing; start with 1-year terms and partial coverage (for example 60 to 80% of baseline).
7. Use spot or preemptible capacity for fault-tolerant batch, CI runners and stateless workers, with interruption handling and mixed instance pools.
8. Storage: lifecycle rules to move cold objects to infrequent access or archive tiers and expire temp data; check minimum storage duration charges before tiering small or short-lived objects.
9. Network: find egress and cross-zone or NAT gateway charges in the bill; use VPC endpoints for cloud services, a CDN for public assets, and keep chatty services in one zone where availability allows.
10. Kubernetes: set requests close to real use, enable cluster autoscaling, and use a cost allocation tool (OpenCost or similar) per namespace.
11. Track unit economics: cost per request, per active user or per order, reviewed monthly with each owning team.

## Checks (done when)
- Over 95% of spend is attributed to an owner via tags or accounts.
- Budget and anomaly alerts are active and routed to owners.
- A waste sweep found and removed idle resources, with savings recorded.
- Commitment coverage and utilization are reported, and utilization stays high.
- Unit cost trend is on a dashboard reviewed monthly.

## Pitfalls
- Buying commitments before rightsizing locks in waste for 1 to 3 years.
- Deleting "unused" snapshots or buckets that are someone's only backup; confirm with owners and check retention rules.
- Ignoring data transfer: egress and NAT charges often rival compute.
- Optimizing tiny line items while the top three services drive most of the bill; sort by spend first.
- Spot for stateful or latency-critical workloads without interruption handling causes outages.
