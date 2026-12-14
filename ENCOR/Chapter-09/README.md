# ENCOR 09 · Multicast distribution

[Cisco objectives](../../validation/SOURCES.md) · 3.3.d

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Run area 0 on all routers. Deploy sparse mode on transit links and loopbacks with R2 Lo0 as static RP. Make R4 Lo0 join 239.10.10.10.

Requires multicast support. Compare ASM with an SSM receiver specifying its source via IGMPv3.
