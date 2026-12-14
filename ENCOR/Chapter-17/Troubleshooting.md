# ENCOR 17 · Remote port analysis

[Cisco objectives](../../validation/SOURCES.md) · 4.3

Open **ENCOR-17-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Mirror both directions of PC1 traffic to the PC2 analyzer port using RSPAN 90 and session 1. Disable the spare SW1 Gi0/1 trunk.

## Acceptance tests

show monitor session 1 on SW1 and SW3 should connect the PC1 edge through VLAN 90 to the analyzer. Check show interfaces trunk. Generate ARP from PC1 and capture on the PC2 link using EVE.

Requires RSPAN support. PC2 cannot forward normally as a destination. For local SPAN remove session 1 and mirror SW1 Gi0/3 to the disconnected spare Gi0/1 after isolating its far end.
