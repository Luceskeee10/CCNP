# ENARSI 04 · Mutual redistribution

[Cisco objectives](../../validation/SOURCES.md) · 1.1–1.4

Open **ENARSI-04-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Place R1–R2 in EIGRP 100 and R2–R4 in OSPF 1 area 0. Include loopbacks and PC network. At R2 export OSPF with seed 10000 100 255 1 1500 and tag 200. Export EIGRP with tag 100 and prevent reentry in both directions.

## Acceptance tests

R1 show ip route 172.16.104.4 should be D EX with AD 170. R4 show ip route 172.16.104.1 should be O E2 with AD 110. Check show route-map and show ip ospf database external. Ping across domains using loopback sources.

Draw the feedback path if a second redistribution point were added. This single border tests the policies without creating a live loop.

Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
