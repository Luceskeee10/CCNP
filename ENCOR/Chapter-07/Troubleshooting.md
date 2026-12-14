# ENCOR 07 · Area boundary

[Cisco objectives](../../validation/SOURCES.md) · 3.2.b

Open **ENCOR-07-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Run OSPF 1 with R3–R4 and R4 Lo0 in area 10. Use backbone elsewhere. Summarize area 10 loopbacks to 172.16.7.0/24 at R3. Use point-to-point on R1–R2 only.

## Acceptance tests

show ip ospf neighbor shows FULL without DR on R1. R3–R4 elect DR/BDR. On R1 inspect show ip route ospf for an O IA aggregate alongside specific backbone routes.


