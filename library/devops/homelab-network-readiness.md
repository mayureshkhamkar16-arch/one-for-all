---
name: homelab-network-readiness
description: Audits a home or small-office network before a homelab build: ISP limits, hardware, addressing, power and risks; use before buying gear or exposing services.
category: devops
triggers: [homelab, home network audit, cgnat, isp router, home server, network inventory, ups, homelab planning, ip plan]
agents: [devops-master, hardware-master, plan-critic]
---
# Homelab Network Readiness Check

A clear picture of what the current network, ISP and hardware can do, what is missing, and a plan that avoids lockouts and surprises.

## When to use
- Before building a homelab, adding VLANs, self-hosting or remote access.
- Unsure whether the ISP allows inbound connections or gives a public IP.
- Planning hardware purchases for routing, switching, Wi-Fi or servers.

## Steps
1. Check the WAN: compare the router WAN IP to what a public "what is my IP" service reports. If they differ or the WAN IP is in `100.64.0.0/10`, you are behind CGNAT and inbound port forwarding will not work; plan a VPN relay, tunnel, or ask the ISP for a public IPv4 or IPv6.
2. Check IPv6: whether the ISP provides it and the prefix size delegated (a /56 or /60 allows multiple subnets; a single /64 limits segmentation).
3. Read the ISP terms for hosting restrictions and whether the ISP router supports bridge mode, or whether your router can sit behind it.
4. Inventory every device: name, MAC, current IP, purpose, wired or wireless, and owner. Use the router's DHCP lease table plus a local scan you are authorized to run on your own network, for example `nmap -sn 192.168.1.0/24`.
5. Hardware capability: does the router support VLANs, multiple SSIDs mapped to VLANs, a firewall between subnets, WireGuard, and custom DNS? Do switches support 802.1Q (managed or smart)? Do access points support VLAN tagging per SSID?
6. Draft an IP plan using private ranges that avoid common defaults (skip `192.168.0.0/24` and `192.168.1.0/24` to prevent VPN overlaps), for example `10.20.<vlan>.0/24`.
7. Power and resilience: a UPS sized for router, modem, switch and key servers with enough runtime for clean shutdown; check whether devices support UPS signaling (USB with NUT).
8. Physical: wired backhaul paths, cooling and noise for servers, and a labeled patch layout.
9. Plan safe access: keep a laptop with a known static IP and a direct cable path to the router management interface during changes; export the current router config first.
10. List what you will expose to the internet (ideally nothing directly) and how (VPN first).

## Checks (done when)
- You know whether you have a public IPv4, CGNAT, and IPv6 prefix size.
- A complete device inventory with planned subnet per device exists.
- Router, switch and AP capabilities for VLAN, firewall and VPN are confirmed from model documentation.
- A backup of the current router configuration is saved off the router.
- The IP plan has no overlap with common VPN, office or ISP ranges.

## Pitfalls
- Planning port forwards while behind CGNAT; they will never be reachable.
- Buying unmanaged switches for a VLAN design; they cannot carry tagged traffic properly.
- Double NAT with the ISP router causing broken port forwards and some games or VoIP issues.
- Changing management settings without an out-of-band way back in.
- Forgetting IoT devices that only support 2.4 GHz or only one subnet for discovery features.
