# Cloud architecture and cost control: AWS, GCP, Azure

Prices, quotas and service names change. Use each provider's pricing calculator and docs (UC-03) and record the date of every estimate. Small sites rarely need a hyperscaler: prefer Vercel, Netlify, cPanel or a single VPS until a real requirement appears.

## 1. Service map (starting point)
| Need | AWS | Google Cloud | Azure |
|---|---|---|---|
| Containers, simple | ECS with Fargate, App Runner | Cloud Run | Container Apps |
| Kubernetes | EKS | GKE | AKS |
| Functions | Lambda | Cloud Run functions | Functions |
| VMs | EC2 | Compute Engine | Virtual Machines |
| Object storage | S3 | Cloud Storage | Blob Storage |
| Relational DB | RDS, Aurora | Cloud SQL, AlloyDB | Azure Database, SQL Database |
| NoSQL | DynamoDB | Firestore, Bigtable | Cosmos DB |
| Queue and events | SQS, SNS, EventBridge | Pub/Sub | Service Bus, Event Grid |
| CDN and edge | CloudFront | Cloud CDN | Front Door |
| Secrets and keys | Secrets Manager, KMS | Secret Manager, Cloud KMS | Key Vault |
| IaC | CloudFormation, CDK | Deployment Manager alternatives, Terraform | Bicep |

## 2. Architecture method
1. Requirements: users, peak load, data size, latency, availability target, RPO and RTO, residency, compliance, team skills, budget.
2. Start simple: managed services, one region, multi-zone for the database, stateless compute, object storage, CDN. Add complexity only against a measured need.
3. Landing zone: separate accounts or projects per environment, central identity with SSO and MFA, least-privilege roles, no long-lived keys (use workload identity or OIDC from CI), audit logging on, budgets and alerts on day one, mandatory tags.
4. Network: private subnets for data, public edge only through load balancer or CDN with WAF, egress controls. Watch NAT gateway and cross-zone or cross-region data charges.
5. Data: backups with restore tests, point-in-time recovery, encryption at rest and in transit, lifecycle rules for cold data.
6. Resilience: health checks, autoscaling with limits, graceful degradation, DR tier chosen by RPO and RTO (backup and restore, pilot light, warm standby, active-active).
7. IaC for everything; changes through pull requests; drift detection; destroy-and-recreate rehearsal for non-prod.
8. Observability: logs, metrics, traces, SLOs with alerts on user impact; log retention set deliberately.

## 3. FinOps rules
- Estimate before building: unit economics such as cost per user, order or request. Compare against revenue per unit.
- Tag and allocate: team, service, environment; weekly cost review; anomaly alerts.
- Rightsize after two weeks of real metrics. Turn off idle non-prod on schedules.
- Commitments (savings plans, reserved instances, committed use) only after one to three months of stable baseline, and only for the steady portion.
- Spot or preemptible capacity for stateless and batch work with interruption handling.
- Storage tiers and lifecycle rules; delete orphaned volumes, snapshots and IPs.
- Egress: serve static assets from a CDN, keep chatty services in the same zone, compress.
- Serverless: model request count, duration and memory; watch cost cliffs at high steady load.
- Logs and metrics can cost more than compute: sample, filter, set retention.
- Free tiers expire or cap; calendar the end dates.

## 4. Security baseline
Root account locked with MFA and no daily use; org-level guardrails (service control policies or org policies); public storage blocked by default; patching via managed services; secrets in the secret manager; WAF and DDoS protection at the edge; cloud posture scanning; incident runbook with contacts.

## 5. Deliverables
Architecture diagram (C4 context and container), cost model with assumptions and date, IaC repo, runbooks, DR test record, tagging policy, budget alerts proof.
