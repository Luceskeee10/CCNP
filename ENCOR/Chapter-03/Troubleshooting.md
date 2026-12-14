# ENCOR 03 · Edge and root protection

[Cisco objectives](../../validation/SOURCES.md) · 3.1.c

Open **ENCOR-03-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Keep SW1 root for VLAN 10. Protect its PC edge against incoming BPDUs and its SW3 link against superior roots. Protect SW2 Gi0/1 against lost BPDUs.

## Acceptance tests

show spanning-tree interface gi0/2 detail on SW1 shows root guard. Inspect SW1 Gi0/3 with the same command for PortFast and BPDU Guard. Confirm loop guard on SW2 Gi0/1. No inconsistent ports in steady state.


