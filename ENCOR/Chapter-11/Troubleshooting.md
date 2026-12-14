# ENCOR 11 · PAT and time service

[Cisco objectives](../../validation/SOURCES.md) · 3.3.a–b

Open **ENCOR-11-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Run OSPF area 0. Overload the PC1 subnet on R1 toward R2 using ACL 1. Synchronize R1 with R2 Gi0/0 acting as stratum 5.

## Acceptance tests

While PC1 pings 10.11.1.2, show ip nat translations maps its address to 10.11.1.1. Check show ntp associations for a selected peer after convergence.


