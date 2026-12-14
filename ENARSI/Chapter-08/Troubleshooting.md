# ENARSI 08 · Edge and control-plane protection

[Cisco objectives](../../validation/SOURCES.md) · 3.1–3.3

Open **ENARSI-08-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Use area 0. On R1 apply strict uRPF and allow only PC1 IPv4 source on Gi0/2. Use 2001:db8:108::1/64 there with inbound IPv6 Telnet denied and other IPv6 allowed. Police SSH to CPU at 64 kbps. Use local VTY AAA with ops / LabOnly901 and SSH only.

## Acceptance tests

PC1 ping 172.16.108.4 succeeds. Check show ip interface Gi0/2, show access-lists 111 and show ipv6 access-list EDGE6. show policy-map control-plane must classify TCP 22. Confirm VTY login list with show running-config | section line vty.

CoPP depends on platform. For IPv6 TCP testing replace PC1 with an IPv6-capable client. Use console throughout.

Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
