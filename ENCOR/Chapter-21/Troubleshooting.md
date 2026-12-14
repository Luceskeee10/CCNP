# ENCOR 21 · Static translation

[Cisco objectives](../../validation/SOURCES.md) · 3.3.b

Open **ENCOR-21-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Use OSPF area 0. Provide a one-to-one translation for PC1 to 198.51.100.10 via R1 Gi0/0. Route that address back from R2 using a static host route.

## Acceptance tests

From R2 Gi0/0 ping 198.51.100.10. On R1 show ip nat translations maps the public address to PC1. Verify both interfaces with show ip nat statistics.


