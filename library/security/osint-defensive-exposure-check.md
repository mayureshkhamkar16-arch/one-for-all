---
name: osint-defensive-exposure-check
description: Maps your own organization's public exposure, such as domains, leaked credentials, open services and code leaks, to fix them before attackers find them.
category: security
triggers: [attack surface, external exposure, osint for my company, exposed services, subdomain enumeration, leaked credentials check, digital footprint, dmarc check]
agents: [security-master, research-streams, red-team-self]
---
# Defensive OSINT exposure check

A list of your organization's internet-facing assets and public leaks, built from passive public sources about assets you own, with each risky item assigned a fix.

## When to use
- Building or refreshing an asset inventory for your own organization.
- After a merger, rebrand or cloud migration that may have left forgotten assets.
- Before a penetration test, to give testers an accurate scope.
- Periodically (for example quarterly) as part of attack surface management.

## Steps
1. Confirm authorization and scope: only your organization's domains, IP ranges, code and accounts, approved by the asset owner. Do not collect data about individuals beyond work accounts needed to assess exposure, and follow each data source's terms.
2. Domains and subdomains: list registered domains, then query certificate transparency logs (for example crt.sh) for subdomains. Compare against DNS records you control.
3. Dangling records: find CNAMEs pointing to deprovisioned cloud resources (subdomain takeover risk) and remove or reclaim them.
4. Exposed services: look up your own IP ranges in internet scanning search engines (for example Shodan or Censys) for open databases, admin panels, RDP, SSH with passwords, and outdated software banners.
5. Email security: check SPF, DKIM and DMARC records; aim for DMARC `p=quarantine` or `p=reject` after monitoring reports.
6. Code and secret leaks: search public code hosts for your domains, internal hostnames and key prefixes; enable secret scanning alerts on your organization.
7. Breached credentials: check your domain in a breach notification service (for example Have I Been Pwned domain search, after verifying domain ownership) and force resets where accounts match.
8. Cloud storage: check for public buckets or shared links under your accounts using your cloud provider's access analysis tools.
9. Record each finding with asset, evidence, owner and fix; prioritize exposed data and remote access first.
10. Repeat on a schedule and alert on new subdomains or newly open ports.

## Checks (done when)
- Written authorization covers every asset checked.
- An inventory lists all discovered domains, subdomains and public IPs with owners.
- No dangling DNS records remain.
- Exposed admin interfaces and databases are closed or behind access controls.
- DMARC is published and leaked credentials have triggered resets.

## Pitfalls
- Drifting into assets or people outside your organization; stop and confirm scope.
- Active scanning of third-party hosted assets without the provider's permission.
- Storing collected breach data insecurely; keep only what is needed to act.
- One-time checks; exposure changes weekly.
- Escalate to counsel before using breach data sources or when findings involve employees' personal accounts.
