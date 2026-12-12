---
name: homelab-vlan-segmentation
description: Segments a home or small-office network into VLANs with inter-VLAN firewall rules for IoT, guests, servers and management; use when isolating untrusted devices.
category: devops
triggers: [vlan, network segmentation, iot vlan, 802.1q, trunk port, inter vlan routing, guest network, mdns reflector, management vlan]
agents: [devops-master, security-master, hardware-master]
---
# Homelab VLAN Segmentation

Devices are grouped by trust into VLANs, untrusted devices cannot reach trusted ones, and needed flows (casting, printing, admin) work through explicit rules.

## When to use
- IoT, cameras or smart TVs share a network with laptops and NAS.
- Guests or lab experiments should not see household or office devices.
- Exposing a homelab service and wanting to contain a compromise.

## Steps
1. Design VLANs and subnets, for example:
   - 10 Trusted (`10.20.10.0/24`), 20 Servers (`10.20.20.0/24`), 30 IoT (`10.20.30.0/24`), 40 Guest (`10.20.40.0/24`), 99 Management (`10.20.99.0/24`) for switch, AP and router admin.
2. Router: create VLAN interfaces on the LAN parent, each with its own gateway IP, DHCP scope and DNS setting.
3. Switch: the router uplink is a trunk carrying all tagged VLANs; AP ports are trunks with the management VLAN untagged (native) if the AP needs it; end-device ports are access ports untagged in one VLAN. Keep VLAN 1 unused for user traffic.
4. Access points: map each SSID to a VLAN tag (Trusted, IoT, Guest). Put AP management on VLAN 99.
5. Firewall rules per interface, evaluated top-down, with default deny between VLANs:
   - Trusted: allow to any (or to Servers and IoT only as needed).
   - Servers: allow established replies; allow specific outbound (updates, DNS).
   - IoT: allow DNS and NTP to the router, internet as needed, block all RFC 1918 destinations.
   - Guest: internet only, block all private ranges, client isolation on the SSID.
   - Management: reachable only from Trusted admin hosts.
6. Discovery across VLANs (casting, AirPlay, printers): enable an mDNS repeater or reflector between Trusted and IoT only, plus firewall rules for the specific device and ports, from Trusted to IoT only.
7. Migrate one VLAN at a time, starting with Guest, then IoT, keeping a laptop on a port in the old network or management VLAN as a way back in.
8. Re-check DHCP reservations and DNS records after moving devices.
9. Log blocked inter-VLAN traffic for a few days to find needed flows, then add narrow allow rules.
10. Document VLAN IDs, subnets, port assignments and rules; back up switch and router configs.

## Checks (done when)
- From an IoT device or IoT-connected laptop, pinging a Trusted host fails while internet works.
- Guest clients reach the internet only and cannot see each other.
- Switch and AP admin pages load only from the management VLAN or allowed admin hosts.
- Casting or printing from Trusted to IoT works through the mDNS repeater and narrow rules.
- Config backups exist for router, switch and controller.

## Pitfalls
- Misconfigured trunk or native VLAN locks you out of the switch; change the uplink last and keep console or a direct port.
- "Allow all" rules left from testing above the deny rules; rules are evaluated in order.
- Blocking DNS from IoT to the router breaks devices; allow DNS and NTP explicitly to the gateway only.
- Some smart-home hubs need multicast or same-subnet discovery; place the hub with its devices.
- Forgetting IPv6: apply equivalent rules or IoT may reach Trusted over IPv6.
