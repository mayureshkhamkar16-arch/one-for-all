---
name: cisco-ios-config
description: Configures Cisco IOS and IOS XE devices with a secure baseline, interfaces, VLANs and safe change and rollback habits; use when building or changing Cisco gear.
category: devops
triggers: [cisco ios, ios xe, switch config, router config, cisco vlan, cisco ssh, running config, cisco baseline, access list]
agents: [devops-master, security-master]
---
# Cisco IOS and IOS XE Configuration

Devices run a consistent, hardened baseline and every change is backed up, applied in small steps, verified and reversible.

## When to use
- Bringing up a new Cisco switch or router.
- Making interface, VLAN, routing or ACL changes on production devices.
- Auditing a device against a security baseline.

## Steps
1. Before any change: `show running-config`, save a copy off-device (`copy running-config tftp:` or your config backup system), and note the IOS version with `show version`.
2. Safety net for remote changes: on IOS XE with archive configured, `configure terminal revert timer <minutes>` rolls back automatically unless you `configure confirm`. On older IOS, schedule `reload in <minutes>` before risky changes and `reload cancel` after verifying.
3. Secure management baseline:
```
hostname SW-CORE-01
service password-encryption
enable algorithm-type scrypt secret <ENABLE_SECRET>
username netadmin privilege 15 algorithm-type scrypt secret <ADMIN_SECRET>
ip domain name example.internal
crypto key generate rsa modulus 3072
ip ssh version 2
line vty 0 15
 transport input ssh
 login local
 access-class MGMT-ONLY in
 exec-timeout 10 0
no ip http server
no ip http secure-server
```
   Older IOS versions may not support `algorithm-type scrypt`; use `secret` with the strongest type available, and prefer AAA with TACACS+ or RADIUS for teams.
4. Logging and time: `ntp server <ntp-ip>`, `service timestamps log datetime msec localtime show-timezone`, `logging host <syslog-ip>`, `logging buffered 64000`.
5. SNMP: SNMPv3 with authPriv only; remove v1 and v2c communities.
6. Access port:
```
interface GigabitEthernet1/0/10
 description PC-ROOM-12
 switchport mode access
 switchport access vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
```
7. Trunk port: `switchport mode trunk`, `switchport trunk allowed vlan 10,20,99`, set an unused native VLAN, and disable DTP with `switchport nonegotiate`.
8. Shut unused ports and put them in an unused VLAN.
9. Verify: `show interfaces status`, `show vlan brief`, `show interfaces trunk`, `show ip interface brief`, `show logging`.
10. Save only after verifying: `copy running-config startup-config` (or `write memory`), then back up the new config.

## Checks (done when)
- Telnet and HTTP management are disabled; SSH v2 works only from the management ACL.
- `show running-config | include snmp-server community` returns nothing.
- Unused ports are shut down; access ports have BPDU guard.
- Running and startup configs match after the change and a backup exists.
- Time is synced (`show ntp status`) and logs reach the syslog server.

## Pitfalls
- Changing the VTY ACL or the management interface without a rollback timer locks you out.
- Forgetting `copy running-config startup-config` loses changes on reload.
- `switchport trunk allowed vlan <list>` without `add` replaces the whole list and can cut VLANs; use `switchport trunk allowed vlan add <id>`.
- Type 7 passwords (`service password-encryption`) are trivially reversible; use secret with strong hashing.
- VTP in server mode on a new switch can overwrite the VLAN database; use transparent or off mode unless managed deliberately.
