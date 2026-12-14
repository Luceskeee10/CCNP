# ENCOR 06 · EIGRP feasibility

[Cisco objectives](../../validation/SOURCES.md) · 3.2.a

Open **ENCOR-06-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Run classic EIGRP AS 100 over every routed link and loopback. Set R1 Gi0/1 delay to 500 microseconds.

## Acceptance tests

R1 show ip eigrp neighbors shows two peers. Compare show ip eigrp topology all-links with show ip route 172.16.6.4. R2 wins. Test whether R3 reported distance is strictly below feasible distance before removing the primary link.


