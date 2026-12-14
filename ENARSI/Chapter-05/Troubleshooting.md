# ENARSI 05 · PBR and route filtering

[Cisco objectives](../../validation/SOURCES.md) · 1.2 / 1.3 / 1.6

Open **ENARSI-05-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Build area 0. Direct PC1 traffic through R3 via ingress PBR on R1. On R2 suppress only R3 Lo0 from the local OSPF RIB using prefix list HIDE.

## Acceptance tests

PC1 trace 172.16.105.4 crosses R3. Check show route-map PBR matches. R2 show ip route 172.16.105.3 has no /32 while show ip ospf database router 3.3.3.3 retains the LSA. Confirm R4 Lo0 remains installed.



Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
