---
name: network-interface-health
description: Checks network interface health with error counters, duplex, optics levels and utilization trends; use when links are slow, flapping or dropping packets.
category: devops
triggers: [interface errors, crc errors, packet drops, link flapping, duplex mismatch, optic levels, interface utilization, output drops, ethtool]
agents: [devops-master, observability-watchdog, debug-loop]
---
# Network Interface Health

A repeatable check that finds physical, configuration and congestion problems on links, with counters trended over time instead of read once.

## When to use
- Users report slowness or intermittent loss on a path.
- A link flaps, or monitoring shows rising errors or discards.
- Routine health review of uplinks and server ports.

## Steps
1. Get the baseline on network gear (Cisco style; other vendors are similar):
```
show interfaces GigabitEthernet1/0/1
show interfaces counters errors
show interfaces status
show interfaces transceiver detail
```
   On Linux hosts: `ip -s link show <ifname>`, `ethtool <ifname>` (speed, duplex, link), `ethtool -S <ifname>` (driver counters), and `ethtool -m <ifname>` for optics where supported.
2. Read counters as rates, not totals: clear or record values, wait a fixed interval, compare. A large total from months ago may be history.
3. Interpret common counters:
   - CRC or FCS errors, input errors, runts: physical layer issue (cable, connector, optic, dirty fiber) or duplex mismatch; check the receiving side.
   - Late collisions or collisions on full duplex links: duplex mismatch; set both ends to auto, or both to the same fixed speed and duplex.
   - Output drops or discards: congestion or microbursts on egress; check utilization and buffer and QoS settings.
   - Input queue drops or overruns: the device cannot process traffic fast enough (CPU or punt path).
4. Optics: compare transmit and receive power to the module thresholds in the transceiver output; low receive power points to the far end optic, fiber, or a dirty connector. Clean and inspect fiber before replacing parts.
5. Flaps: check logs for link up and down events with timestamps, look at both ends, and check power or PoE budget on PoE ports.
6. Utilization: trend 1 to 5 minute averages and peaks via SNMP or streaming telemetry; sustained above about 70% on uplinks warrants capacity planning, and short averages hide microbursts.
7. Check MTU consistency end to end and for jumbo frames on storage or overlay networks; test with ping using do-not-fragment and a large size.
8. Fix in order: reseat and replace cable or patch, clean or swap optic, correct speed and duplex, move to another port to isolate the port, then escalate hardware replacement.
9. Monitor continuously: alert on error rate above zero sustained, discards over a threshold, link state changes, and optic levels near warning thresholds.

## Checks (done when)
- Error and discard counters stay flat over a measured interval after the fix.
- Both ends agree on speed and duplex.
- Optic receive and transmit levels are inside thresholds with margin.
- No link up or down events over the observation window.
- Interface error, discard and utilization metrics are graphed and alerting.

## Pitfalls
- Reading only one end of a link; errors usually show on the receiving side.
- Hard-coding speed and duplex on one end only causes duplex mismatch with the autonegotiating end.
- Judging congestion from 5 minute averages misses microbursts; look at discards and higher-resolution telemetry.
- Replacing optics before cleaning fiber connectors, which is the most common fix.
- Clearing counters without noting the values first destroys evidence.
