---
name: linux-hardening
description: Hardens Linux servers with SSH lockdown, patching, firewalling, least privilege, auditing and scans; use when building or auditing exposed hosts.
category: devops
triggers: [linux hardening, ssh hardening, server security, cis benchmark, fail2ban, auditd, unattended upgrades, sudo, lynis, selinux apparmor]
agents: [security-master, devops-master]
---
# Linux Server Hardening

Servers expose only needed services, admin access is key-based and audited, patches apply automatically, and a benchmark scan confirms the baseline.

## When to use
- Provisioning a new Linux server or image.
- Auditing existing servers after a security review or incident.
- Preparing hosts for compliance requirements.

## Steps
1. Start minimal: current supported distribution release, only needed packages, and remove or disable unused services (`systemctl list-unit-files --state=enabled`).
2. Patching: enable automatic security updates (`unattended-upgrades` on Debian and Ubuntu, `dnf-automatic` on RHEL family) and schedule reboots for kernel updates, or use live patching where available.
3. SSH in `/etc/ssh/sshd_config` (or a drop-in under `sshd_config.d/`):
```
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
AllowGroups ssh-users
MaxAuthTries 3
X11Forwarding no
```
   Validate with `sudo sshd -t` before reloading, and keep an existing session open while testing a new one.
4. Users and sudo: named accounts only, sudo via a group, no shared accounts, `sudo` logging on; remove unused accounts and lock system accounts.
5. Firewall: default deny inbound with nftables, ufw or firewalld; allow only required ports, and restrict SSH to admin networks or a VPN where possible.
6. Brute-force protection: fail2ban or sshguard for SSH and other auth endpoints if SSH must be reachable publicly.
7. Mandatory access control: keep SELinux enforcing (RHEL family) or AppArmor enabled (Debian and Ubuntu); fix policies instead of disabling.
8. Kernel and network sysctls, for example `net.ipv4.conf.all.rp_filter=1`, `net.ipv4.conf.all.accept_redirects=0`, `net.ipv4.conf.all.send_redirects=0`, `kernel.kptr_restrict=2`, `fs.protected_symlinks=1`; apply with a file under `/etc/sysctl.d/` and `sudo sysctl --system`.
9. Filesystems: mount `/tmp` with `nodev,nosuid,noexec` where workloads allow; check world-writable files and unexpected SUID binaries.
10. Auditing and logs: enable `auditd` with rules for identity files, sudo use and privileged commands; forward journald and audit logs to central storage; keep time synced with chrony.
11. File integrity: AIDE or a similar tool baselined after setup.
12. Scan and track: run `sudo lynis audit system` or an OpenSCAP CIS profile, fix findings by priority, and rescan after changes. Encode the result in config management (Ansible or similar) so new hosts match.

## Checks (done when)
- Root and password SSH logins are refused; only members of the allowed group can log in.
- `ss -tulpn` lists only expected listening services.
- Security updates install automatically and pending reboots are tracked.
- SELinux reports enforcing or AppArmor profiles are loaded.
- Benchmark scan score improved and remaining findings have documented exceptions.

## Pitfalls
- Reloading sshd with a config error, or disabling passwords before keys work, locks you out; test with `sshd -t` and a second session.
- Disabling SELinux or AppArmor to fix an app instead of writing a policy.
- Hardening by hand on each server; drift returns. Use config management.
- `noexec` on `/tmp` can break installers or apps; test before enforcing broadly.
- Firewall rules that look correct while a container runtime adds its own rules that expose ports.
