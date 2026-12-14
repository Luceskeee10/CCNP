# ENARSI 07 · MPLS L3VPN

[Cisco objectives](../../validation/SOURCES.md) · 2.1–2.2 · configuration extension

Open **ENARSI-07-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Use R2/R3 as adjacent PEs with OSPF 1 area 0 on the core and PE loopbacks only. Run LDP and VPNv4 AS 65000 between PEs. Use BLUE RD 65000:PE-number and RT 65000:10. Exchange static CE Lo0 host routes and configure reciprocal CE statics.

## Acceptance tests

Check show mpls ldp neighbor, show mpls forwarding-table and show bgp vpnv4 unicast all summary. R2 show ip route vrf BLUE includes 172.16.107.4 but global does not. R1 ping 172.16.107.4 source Lo0 succeeds.

MPLS-capable image required. Adjacent PEs can use implicit null for transport. Explain why a capture may show only the VPN label.

Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
