---
name: windows-server-ops
description: Operates Windows Server with PowerShell for patching, roles, services, event logs, backups and hardening; use when running or troubleshooting Windows workloads.
category: devops
triggers: [windows server, powershell, windows updates, event viewer, iis, active directory, windows services, rdp security, windows backup]
agents: [devops-master, security-master, runbook-generator]
---
# Windows Server Operations

Windows servers that are patched on a schedule, hardened, observable through event logs and backed up, managed with repeatable PowerShell rather than clicks.

## When to use
- Running IIS, file servers, Active Directory, SQL Server or line-of-business apps on Windows.
- Troubleshooting a service failure, disk or performance problem on a Windows host.
- Building a baseline for new Windows servers.

## Steps
1. Prefer Server Core or minimal installs and manage remotely with PowerShell Remoting (`Enter-PSSession`, `Invoke-Command`) over WinRM with HTTPS or Kerberos, or with Windows Admin Center.
2. Inventory and health:
```powershell
Get-ComputerInfo | Select-Object OsName, OsVersion, CsName
Get-WindowsFeature | Where-Object Installed
Get-Service | Where-Object { $_.StartType -eq 'Automatic' -and $_.Status -ne 'Running' }
Get-Volume | Select-Object DriveLetter, SizeRemaining, Size
Get-WinEvent -FilterHashtable @{LogName='System'; Level=1,2; StartTime=(Get-Date).AddDays(-1)}
```
3. Roles and features as code: `Install-WindowsFeature <Name> -IncludeManagementTools`, and use PowerShell DSC, Group Policy or a config management tool to keep settings consistent.
4. Patching: WSUS, Windows Update for Business or your management platform with rings (test, pilot, production) and a maintenance window; check pending reboots and reboot within the window.
5. Hardening: apply a security baseline (Microsoft Security Compliance Toolkit or CIS benchmark) through Group Policy; enable Windows Defender Firewall on all profiles; disable SMBv1 (`Set-SmbServerConfiguration -EnableSMB1Protocol $false`); require Network Level Authentication for RDP and never expose RDP directly to the internet (use VPN or a gateway).
6. Accounts: no shared admin accounts, separate admin and daily accounts, Windows LAPS for local administrator passwords, and service accounts with least privilege (group managed service accounts where possible).
7. Logging: forward Security, System and Application logs (Windows Event Forwarding or an agent) to central storage; enable PowerShell script block logging and advanced audit policy for logons and privilege use.
8. Backups: Windows Server Backup, VSS-aware backup software, or platform snapshots with application consistency; for AD, back up system state on domain controllers and test restores.
9. Performance: `Get-Counter '\Processor(_Total)\% Processor Time'`, Resource Monitor, and Performance Monitor data collector sets for longer captures.
10. Document each server's role, owner, patch ring and backup policy.

## Checks (done when)
- All servers report installed updates within the patch policy window.
- RDP is reachable only through VPN or a gateway, with NLA required.
- SMBv1 is disabled and the firewall is on for all profiles.
- Critical and error events are forwarded centrally and alerting on key IDs is configured.
- A restore test (file and, for DCs, system state) succeeded recently.

## Pitfalls
- RDP exposed to the internet is a top ransomware entry point.
- Same local admin password on every server enables lateral movement; use LAPS.
- Patching domain controllers all at once; stagger them to keep authentication available.
- Running services as Domain Admin or LocalSystem when a limited account would do.
- Restoring a domain controller from a VM snapshot without proper AD-aware procedures can cause replication problems.
