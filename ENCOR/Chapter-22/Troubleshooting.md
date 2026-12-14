# ENCOR 22 · Internal BGP mesh

[Cisco objectives](../../validation/SOURCES.md) · 3.2.c · iBGP extension

Open **ENCOR-22-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Use area 0 for transit and Lo0. Establish full mesh iBGP AS 65000 over Lo0. Originate each Lo0 and advertise R4 Lo10 198.51.100.4/32 exclusively in BGP.

## Acceptance tests

On R1 show ip bgp summary has three peers. show ip route 198.51.100.4 reports an internal BGP route. Explain why other clients cannot relay it in a plain mesh.


