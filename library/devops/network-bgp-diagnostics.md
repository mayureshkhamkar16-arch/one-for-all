---
name: network-bgp-diagnostics
description: Diagnoses BGP session, route and path problems with show commands, looking glasses and RPKI checks; use when peers flap or routes vanish.
category: devops
triggers: [bgp, bgp neighbor down, bgp flap, route not advertised, as path, rpki invalid, looking glass, prefix hijack, bgp troubleshooting]
agents: [devops-master, debug-loop, observability-watchdog]
---
# BGP Diagnostics

A structured path from symptom to cause for BGP issues: session state, what is received and advertised, best-path choice, and how the internet sees your prefixes.

## When to use
- A BGP neighbor is down, stuck in Active or Idle, or flapping.
- A prefix is missing at the peer or on the internet.
- Traffic exits or enters through an unexpected provider.
- Suspected route leak or hijack of your prefixes.

## Steps
1. Session state (Cisco IOS style; other vendors have equivalents):
```
show ip bgp summary
show ip bgp neighbors <peer-ip>
show logging | include BGP
```
   Idle or Active means no TCP session: check reachability (`ping <peer-ip> source <local-ip>`), TCP 179 filters, update-source, multihop or TTL settings, and the configured remote AS. NOTIFICATION messages in logs name the reason (bad AS, hold timer expired, authentication).
2. Flaps: correlate with interface errors and CPU; hold timer expiry often means packet loss or control-plane overload. Consider BFD for fast and clean failure detection.
3. Received routes: `show ip bgp neighbors <peer> received-routes` (needs soft-reconfiguration inbound) or `routes` for accepted ones. Missing prefixes usually mean inbound prefix-lists, route-maps or max-prefix limits.
4. Advertised routes: `show ip bgp neighbors <peer> advertised-routes`. A prefix is only advertised if it is in the BGP table, which for `network` statements requires an exact match in the routing table.
5. Best-path choice: `show ip bgp <prefix>` shows all paths and the best one. Order is roughly weight, local preference, locally originated, AS path length, origin, MED, eBGP over iBGP, IGP metric to next hop, then tie-breakers. Check next-hop reachability for iBGP paths.
6. Apply policy changes softly: `clear ip bgp <peer> soft in` or `soft out`, never a hard reset in production unless required.
7. Outside view: query public looking glasses and route collectors (for example RIPE RIS, RouteViews, bgp.tools or bgp.he.net) for your prefix to see origin AS and paths.
8. RPKI: verify your ROAs cover each announced prefix with the correct origin AS and max length; check validation state with a public RPKI validator or your router's RPKI table.
9. Inbound traffic engineering: AS-path prepending, more-specific announcements (within ROA max length), or provider communities documented by your upstream.
10. Record the timeline, configs before and after, and outputs in the incident notes.

## Checks (done when)
- Neighbor shows Established with a stable uptime and expected prefix counts in and out.
- Your prefixes appear in external collectors with the correct origin AS.
- RPKI state for every announced prefix is Valid.
- Traffic splits across providers match the intended policy in interface counters.
- The root cause and change that fixed it are documented.

## Pitfalls
- Hard `clear ip bgp *` in production drops every session and causes an outage.
- Announcing a more-specific prefix that exceeds the ROA max length makes it RPKI Invalid and dropped by many networks.
- Missing outbound filters can leak routes learned from one provider to another; always filter to your own prefixes.
- Assuming a `network` statement announces a prefix that has no matching route in the RIB.
- Changing policy on both ends at once makes it hard to tell which change helped.
