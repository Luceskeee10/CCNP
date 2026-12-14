# ENCOR 09 · Multicast distribution

[Cisco objectives](../../validation/SOURCES.md) · 3.3.d

Open **ENCOR-09-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Run area 0 on all routers. Deploy sparse mode on transit links and loopbacks with R2 Lo0 as static RP. Make R4 Lo0 join 239.10.10.10.

## Acceptance tests

R3 show ip pim neighbor lists two peers. On R4 show ip igmp groups includes the join and show ip rpf 172.16.9.1 points to R3. Send repeated multicast pings from R1 Lo0 and inspect show ip mroute for source state.

Requires multicast support. Compare ASM with an SSM receiver specifying its source via IGMPv3.
