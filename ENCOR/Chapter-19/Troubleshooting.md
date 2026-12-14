# ENCOR 19 · MST region and load sharing

[Cisco objectives](../../validation/SOURCES.md) · 3.1.c

Open **ENCOR-19-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Create MST region HQ revision 1. Map VLAN 10 to instance 1 and VLAN 20 to instance 2. Make SW1 and SW2 respective roots using priority 4096.

## Acceptance tests

Compare show spanning-tree mst configuration on all switches. Expect identical mappings and revision. Verify instance roots using show spanning-tree mst 1 and show spanning-tree mst 2. Confirm PC connectivity.


