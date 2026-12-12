---
name: homelab-dns-filtering
description: Deploys network-wide DNS filtering with Pi-hole or AdGuard Home, with redundancy and bypass controls; use when blocking ads, trackers or malware domains.
category: devops
triggers: [pi-hole, adguard home, dns filtering, ad blocking network, dns sinkhole, block trackers, doh bypass, local dns resolver]
agents: [devops-master, security-master]
---
# Homelab DNS Filtering

All devices on the network use a filtering resolver that blocks ad, tracker and malware domains, stays up when one instance fails, and is hard to bypass.

## When to use
- Blocking ads and trackers for every device, including smart TVs and phones.
- Adding a malware and phishing domain layer for a home or small office.
- Wanting visibility into which devices talk to which domains.

## Steps
1. Choose software: Pi-hole (with its own FTL resolver) or AdGuard Home; optionally pair with Unbound as a local recursive resolver to avoid sending all queries to one upstream provider.
2. Run two instances on separate hardware (for example a small SBC and a VM) with static IPs, so DNS keeps working during maintenance. Sync lists and settings between them with a sync tool or manual export.
3. Point clients at them through DHCP: set the router's DHCP DNS option to both filter IPs. Avoid listing a non-filtering resolver as secondary; clients may use it at random.
4. Keep local names working: configure conditional forwarding for your local domain (for example `home.arpa`) and reverse zone to the router, or define local records in the filter.
5. Blocklists: start with a small, well-maintained set (ads, trackers, malware); large aggregated lists cause breakage. Update lists on a schedule.
6. Upstreams: with Unbound, run recursive resolution with DNSSEC validation on; otherwise use encrypted upstream (DNS over TLS or HTTPS) to resolvers you trust.
7. Reduce bypass: on the router, block or redirect outbound TCP and UDP 53 from clients to anything except the filters; block outbound 853 (DNS over TLS). Note that DNS over HTTPS on 443 cannot be blocked by port; use the filter's blocklist for known DoH endpoints and the browser policy to disable built-in DoH on managed devices.
8. Use client groups: stricter rules for kids or IoT, relaxed for work laptops that must reach corporate domains.
9. Privacy: set query log retention short (for example 7 days) and tell household or office users that DNS is logged.
10. Allowlist process: when a site breaks, check the query log for the blocked domain, allowlist minimally, and record why.

## Checks (done when)
- `dig @<filter-ip> doubleclick.net` (or another blocked test domain) returns a blocked answer, and a normal domain resolves.
- Stopping one filter instance does not interrupt browsing.
- Local hostnames resolve on clients through the filter.
- A client trying to use an outside resolver on port 53 is redirected or blocked.
- DNSSEC validation works (a known-bad DNSSEC test domain fails to resolve).

## Pitfalls
- Single filter instance on a device that reboots for updates takes the whole network offline.
- Pointing the router itself at the filter while the filter forwards to the router creates a loop.
- Huge blocklists break banking, shopping or smart-device apps; prefer quality over volume.
- Some devices hardcode public DNS; the port 53 redirect is what catches them.
- Running the filter as an open resolver reachable from the internet; it gets abused for amplification attacks.
