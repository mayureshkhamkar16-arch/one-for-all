---
name: self-hosting-small-vps
description: Runs apps on a single small VPS with a hardened host, reverse proxy, automatic TLS, backups and monitoring; use when a cheap self-hosted deploy is enough.
category: devops
triggers: [vps, self hosting, single server deploy, reverse proxy, caddy, nginx, systemd service, small server, docker on vps]
agents: [devops-master, security-master, cloud-finops-master]
---
# Self-Hosting on a Small VPS

One inexpensive server runs your app reliably: locked down, served over HTTPS, restarted on failure, backed up off-site and monitored from outside.

## When to use
- Side projects, internal tools or early-stage products with modest traffic.
- Managed platforms cost more than the value they add at this scale.
- You accept one-server availability (planned downtime for upgrades, restore from backup on failure).

## Steps
1. Provision a current LTS Linux release in a region near users; enable the provider's snapshots and firewall if offered. Add an SSH key at creation.
2. Harden first: create a sudo user, disable root and password SSH login (`PermitRootLogin no`, `PasswordAuthentication no` in sshd config), enable unattended security updates, and set the firewall to allow only 22, 80 and 443:
```bash
sudo ufw default deny incoming
sudo ufw allow OpenSSH && sudo ufw allow 80,443/tcp
sudo ufw enable
```
   Note: Docker-published ports can bypass ufw rules; bind containers to `127.0.0.1` and expose only the proxy.
3. Run the app either as Docker Compose services with `restart: unless-stopped`, or as a systemd unit with `Restart=on-failure`, a dedicated non-root user and `EnvironmentFile=` for config.
4. Put a reverse proxy in front with automatic TLS. Caddy example (`/etc/caddy/Caddyfile`):
```
app.example.com {
    reverse_proxy 127.0.0.1:3000
    encode zstd gzip
}
```
   Nginx with Certbot works too.
5. Database on the same box: bind to localhost only, tune memory to leave room for the app, and back it up (dump plus off-site copy) nightly at minimum.
6. Backups off the server: encrypted (restic or Borg) to object storage in another provider or region; test a restore to a fresh VPS.
7. Deploys: CI builds an image or artifact, then a deploy step pulls and restarts with a health check; keep the previous version for rollback.
8. Monitoring: external uptime check on the HTTPS endpoint, disk and memory alerts, and log rotation (journald limits or Docker log `max-size`).
9. Add swap (for example 1 to 2 GB) on small RAM instances to avoid sudden OOM kills, and watch swap usage.
10. Document the full rebuild in a script or IaC so a new VPS can replace the old one in under an hour.

## Checks (done when)
- `ssh root@host` and password logins are refused.
- An external port scan shows only 22, 80 and 443 open.
- The site serves valid HTTPS and HTTP redirects to HTTPS.
- Rebooting the server brings every service back without manual steps.
- A restore from off-site backup to a new server has been done once and timed.

## Pitfalls
- Assuming ufw protects Docker ports; Docker inserts its own iptables rules.
- Backups stored only on the same VPS or the same provider account vanish with it.
- Disk filling with logs or old images; set rotation and run periodic `docker image prune`.
- Running everything as root; one app bug becomes full server compromise.
- No external monitoring, so you learn about downtime from users.
