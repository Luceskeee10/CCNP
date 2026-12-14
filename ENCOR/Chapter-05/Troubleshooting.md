# ENCOR 05 · VRF-Lite static forwarding

[Cisco objectives](../../validation/SOURCES.md) · 2.2.a

Open **ENCOR-05-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Move R1–R2 Gi0/0 into BLUE RD 65000:10. Preserve link IPs. Create BLUE Lo10 addresses 192.0.2.1 and .2 /32 respectively and reciprocal static routes.

## Acceptance tests

show ip route vrf BLUE lists the remote host. On R1 ping vrf BLUE 192.0.2.2 source Lo10 works. Global lookup must fail.


