---
name: homelab-network-setup
description: Builds a homelab network with a capable router, static leases, local DNS, firewall defaults and monitoring; use when turning a flat home LAN into a managed one.
category: devops
triggers: [homelab setup, opnsense, pfsense, openwrt, home router config, dhcp reservations, local dns, home firewall, mesh wifi backhaul]
agents: [devops-master, hardware-master]
---
# Homelab Network Setup

A home network with a router you control, predictable addressing, local name resolution, a default-deny inbound firewall and basic monitoring, all documented and backed up.

## When to use
- Replacing or supplementing the ISP router with OPNsense, pfSense, OpenWrt or a prosumer router.
- Servers keep changing IPs or are reached by numbers instead of names.
- Preparing the base before VLANs, DNS filtering or VPN.

## Steps
1. Topology: modem or ISP router in bridge mode (or with your router in its DMZ if bridge is unavailable), then your router, then a managed switch, then access points on wired backhaul where possible.
2. Initial router setup: update firmware, change admin credentials, enable MFA if supported, restrict the management UI to the LAN (never the WAN), and disable UPnP unless a device truly needs it.
3. Addressing: set the LAN to the subnet from your IP plan (for example `10.20.10.0/24`), DHCP pool in the upper range (for example `.100` to `.199`), and static reservations or static IPs below `.100` for servers, printers and APs.
4. Local DNS: enable the router resolver (Unbound or dnsmasq) and register DHCP hostnames, plus host overrides like `nas.home.arpa`. Use `home.arpa`, which is reserved for home networks, instead of made-up TLDs or `.local` (used by mDNS).
5. Upstream DNS: pick resolvers you trust; enable DNS over TLS upstream if the router supports it.
6. Firewall: default deny inbound from WAN, allow established and related, no port forwards unless needed; if you must forward, forward to one host and prefer VPN instead.
7. Time: run NTP on the router and point clients to it.
8. Wi-Fi: WPA3 or WPA2/WPA3 mixed for compatibility, separate guest SSID with client isolation, fixed channels chosen from a scan, and APs set to the same SSID for roaming.
9. Monitoring: enable SNMP or the router's built-in graphs, send syslog to a server if you have one, and add an uptime monitor (for example Uptime Kuma) for key services.
10. Back up the router config after every change and store a copy off-device; note the firmware version.
11. Document: a diagram and a table of subnets, reservations, port forwards and admin URLs.

## Checks (done when)
- Servers keep the same IP across reboots and are reachable by hostname from LAN clients.
- An external scan of your WAN IP shows no open ports (unless intentionally forwarded).
- Router admin UI is not reachable from the WAN.
- Guest Wi-Fi clients cannot reach LAN devices.
- A current config backup exists off the router.

## Pitfalls
- Double NAT left in place unknowingly; check that the router WAN gets a public IP or that the ISP box is bridged.
- Using `.local` for unicast DNS conflicts with mDNS and breaks discovery.
- DHCP reservations overlapping the dynamic pool cause IP conflicts.
- Wireless mesh with wireless backhaul halves throughput; wire APs where possible.
- Enabling UPnP lets any compromised device open inbound ports.
