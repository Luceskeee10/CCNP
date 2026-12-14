# ENCOR 01 · Packet forwarding

[Cisco objectives](../../validation/SOURCES.md) · 3.2.a / 4.1 · CEF extension

Open **ENCOR-01-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Install OSPF 1 area 0 across the diamond including loopbacks. Discard unused 172.16.1.0/24 destinations while pinning R4 Lo0 via R2 on R1.

## Acceptance tests

On R1 compare show ip route 172.16.1.4 and show ip cef 172.16.1.4 detail. Expect the static /32 via R2. Ping 172.16.1.4 source Lo0 succeeds. Repeat for 172.16.1.99 and explain the drop using longest prefix match.


