# ENARSI 10 · Dual-domain branch outage

[Cisco objectives](../../validation/SOURCES.md) · 1.4 / 1.9 / 1.10 / 4.5

Open **ENARSI-10-Integrated-Challenge**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Restore the branch in 40 minutes. Use EIGRP 100 R1–R2 including PC1, OSPF 1 area 0 R2–R4 and all Lo0s. At R2 export EIGRP with tag 100 and OSPF with tag 200 and seed 10000 100 255 1 1500. Block returning tags. Track R4 Lo0 from R1 every ten seconds with SLA 7. Restore every physical transit and prove service through a second maintenance event.

## Acceptance tests

Confirm one R1 EIGRP peer and two R3 FULL neighbors. Inspect show ip protocols and show route-map on R2. PC1 ping 172.16.110.4 succeeds in both steady state and after restoring a transit flap. R1 show track 7 returns Up.

Distinguish a missing return route from a false monitoring alarm. Submit a timeline with evidence for each dependency.

Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
