---
name: logistics-exceptions
description: Detects and resolves shipment exceptions such as delays, failed deliveries, damage and lost parcels with tracking rules, playbooks and customer updates.
category: operations
triggers: [shipment delayed, lost package, failed delivery, damaged parcel, tracking exception, where is my order, carrier claim, delivery issue]
agents: [integrations, ecommerce-master, runbook-generator]
---
# Logistics Exceptions

Problem shipments are detected from tracking data before customers complain, each exception type has a playbook, and claims are filed inside carrier deadlines.

## When to use
- "Where is my order" tickets dominate support.
- Lost and damaged parcels are refunded without carrier claims.
- Tracking events from several carriers need one view.
- Peak season is coming and exception volume will spike.

## Steps
1. Normalize carrier tracking events (via carrier APIs, webhooks or an aggregator) into one status set: `label_created`, `in_transit`, `out_for_delivery`, `delivery_failed`, `exception`, `delivered`, `returned_to_sender`.
2. Define exception rules per service level:
   - No scan 48 hours after label creation: not handed over.
   - No movement for more than 3 business days in transit: stalled.
   - Past promised date by 2 business days: late.
   - Delivered but customer reports not received: disputed delivery.
3. Open an exception record automatically: order, carrier, tracking number, rule hit, owner, due date.
4. Playbooks:
   - Not handed over: check warehouse dispatch, rescan or re-label.
   - Stalled: open a carrier trace; notify customer with a new estimate.
   - Failed delivery: confirm address, offer redelivery or pickup point.
   - Damaged: collect photos of box and contents within a set window; keep packaging.
   - Lost: wait the carrier's minimum investigation period, then reship or refund and file a claim.
5. Notify the customer proactively at the first exception with a realistic next update time.
6. File carrier claims with evidence (invoice value, photos, proof of shipment) before the carrier's deadline; track claim status and recovered amount.
7. Decide reship vs refund by margin, stock and customer preference; never both without a reason.
8. Review weekly: exception rate by carrier, lane and warehouse; claim recovery rate; top root causes.

## Checks (done when)
- Every carrier's events map into the common status set.
- Exception rules open records automatically with an owner and due date.
- Customers were notified on first detection, not after they asked.
- Claims are filed with evidence within carrier deadlines and tracked to closure.
- The weekly report shows exception rate by carrier and lane.

## Pitfalls
- Waiting for customer complaints instead of detecting stalls from data.
- Refunding lost parcels without filing claims, leaving recoverable money behind.
- Declaring "lost" too early; parcels often reappear within the carrier's trace period.
- Discarding damaged packaging before photos; claims often require it.
- Address errors repeating from the same checkout field; fix validation at the source.
