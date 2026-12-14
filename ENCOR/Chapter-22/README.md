# ENCOR 22 · Internal BGP mesh

[Cisco objectives](../../validation/SOURCES.md) · 3.2.c · iBGP extension

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Use area 0 for transit and Lo0. Establish full mesh iBGP AS 65000 over Lo0. Originate each Lo0 and advertise R4 Lo10 198.51.100.4/32 exclusively in BGP.


