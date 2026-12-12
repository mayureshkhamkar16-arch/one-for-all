---
name: homelab-wireguard-vpn
description: Sets up WireGuard remote access to a homelab with per-device peers, key hygiene and CGNAT workarounds; use when reaching home services from outside.
category: devops
triggers: [wireguard, vpn, remote access homelab, wg-quick, wireguard peer, cgnat vpn, split tunnel, site to site vpn]
agents: [devops-master, security-master]
---
# Homelab WireGuard VPN

Remote devices reach chosen home services through WireGuard with one key pair per device, limited access, and no other inbound ports exposed.

## When to use
- Accessing home servers, NAS or admin pages while traveling.
- Replacing port forwards for individual services with one VPN entry point.
- Linking two sites (home and family, or home and a VPS).

## Steps
1. Choose the server: the router (OPNsense, pfSense, OpenWrt and many prosumer routers support WireGuard) or a Linux host. Behind CGNAT, run the server on a small VPS and connect home to it as a peer, or use a mesh overlay built on WireGuard.
2. Generate keys per device, on that device where possible; never share a private key between devices:
```bash
umask 077
wg genkey | tee client.key | wg pubkey > client.pub
```
3. Pick a dedicated tunnel subnet that overlaps nothing (for example `10.99.0.0/24`), and a UDP port; forward only that UDP port to the server.
4. Server config `/etc/wireguard/wg0.conf` (Linux example):
```
[Interface]
Address = 10.99.0.1/24
ListenPort = 51820
PrivateKey = <SERVER_PRIVATE_KEY>

[Peer]
# phone
PublicKey = <PHONE_PUBLIC_KEY>
AllowedIPs = 10.99.0.2/32
```
   On a Linux server, enable IP forwarding (`net.ipv4.ip_forward=1`) and add firewall rules to route tunnel traffic.
5. Client config: `Address = 10.99.0.2/32`, `DNS = <home DNS IP>`, `Endpoint = <home public name>:51820`, and `AllowedIPs` set to home subnets only for split tunnel (for example `10.20.10.0/24, 10.20.20.0/24`) or `0.0.0.0/0, ::/0` for full tunnel. Add `PersistentKeepalive = 25` for clients behind NAT.
6. Restrict access with firewall rules on the WireGuard interface: each peer reaches only the hosts and ports it needs; admin peers get management access, others do not.
7. Dynamic home IP: use a dynamic DNS name for the endpoint.
8. Bring up and enable: `sudo systemctl enable --now wg-quick@wg0`; check with `sudo wg show` (latest handshake and transfer counters).
9. Revoke a lost device by deleting its peer block and reloading; keep a peer inventory with device name, owner, IP and date.
10. Keep the VPN server patched and monitor handshakes for unknown activity.

## Checks (done when)
- From mobile data, a client reaches allowed home services and is blocked from others.
- `sudo wg show` shows a recent handshake for active peers.
- An external scan of the home IP shows only the WireGuard UDP port (it does not answer unauthenticated probes).
- Removing a peer immediately stops its access.
- DNS names of home services resolve over the tunnel.

## Pitfalls
- Tunnel or home subnet overlapping the remote network (common `192.168.1.0/24`) breaks routing; use unusual ranges.
- `AllowedIPs` wider than needed on the server side lets one peer spoof another's addresses.
- Forgetting IP forwarding or NAT rules: handshake works but no traffic flows.
- Copying one config to several devices; you cannot revoke one without breaking all.
- Private keys pasted in chat or stored in synced notes; generate on device and keep files at mode 600.
