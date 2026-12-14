# ENARSI 11 · Backbone repair and filtering

[Cisco objectives](../../validation/SOURCES.md) · 1.10.c / 1.3

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Use OSPF 1 with repeated-digit router IDs. Assign successive transit links areas 0, 10 and 20. Put Lo0s in areas 0,0,10,20 respectively. Bridge R2 and R3 through normal area 10 with a virtual link. Suppress only R4 Lo20 192.0.2.20/32 from area 20 exports.


