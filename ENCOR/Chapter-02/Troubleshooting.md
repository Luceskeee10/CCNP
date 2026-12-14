# ENCOR 02 · Root election and convergence

[Cisco objectives](../../validation/SOURCES.md) · 3.1.c

Open **ENCOR-02-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Deploy rapid PVST+. Give SW1, SW2 and SW3 successive VLAN 10 priorities starting at 4096 in steps of 4096.

## Acceptance tests

show spanning-tree vlan 10 identifies SW1 as root and one alternate parallel port on SW2. Ping PC2 from PC1 while disabling the active parallel link. Restore it and record port roles.

Repeat in MST region HQ revision 1 with VLAN 10 in instance 1 on all three switches. Use show spanning-tree mst configuration to compare mappings.
