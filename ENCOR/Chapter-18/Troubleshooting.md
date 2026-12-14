# ENCOR 18 · Inter-VLAN routing

[Cisco objectives](../../validation/SOURCES.md) · 3.1.a / 3.2 · routing extension

Open **ENCOR-18-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Configure both router trunks for VLANs 10 and 20 only. Use matching subinterface IDs and host numbers 1 and 2 in 192.168.18.0/24 and 172.20.18.0/24. Move PC2 to VLAN 20.

## Acceptance tests

Use PC1 gateway 192.168.18.1 and PC2 address 172.20.18.12/24 gateway 172.20.18.1 instead of the baseline. Ping PC2 from PC1. Verify show interfaces trunk and show ip route connected on R1.


