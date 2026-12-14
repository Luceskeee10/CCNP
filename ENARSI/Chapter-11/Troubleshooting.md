# ENARSI 11 · Backbone repair and filtering

[Cisco objectives](../../validation/SOURCES.md) · 1.10.c / 1.3

Open **ENARSI-11-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Use OSPF 1 with repeated-digit router IDs. Assign successive transit links areas 0, 10 and 20. Put Lo0s in areas 0,0,10,20 respectively. Bridge R2 and R3 through normal area 10 with a virtual link. Suppress only R4 Lo20 192.0.2.20/32 from area 20 exports.

## Acceptance tests

R2 show ip ospf virtual-links indicates adjacency with 3.3.3.3. R1 show ip route 172.16.111.4 shows O IA. R3 retains 192.0.2.20 while R1 must lack its type 3 LSA. Explain why testing the filter before restoring area 0 is inconclusive.



Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
