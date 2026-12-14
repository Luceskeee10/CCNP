# ENARSI 03 · Route reflection and community policy

[Cisco objectives](../../validation/SOURCES.md) · 1.11.c–e

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Run area 0 underlay and iBGP AS 65000 over Lo0. R1 reflects for three clients. Advertise only R4 Lo10 198.51.100.4/32 in BGP. Mark it 65000:40 outbound. R1 accepts only this community from R4 and assigns local preference 180.

After policy changes refresh the affected direction with a soft clear. Explain why an established session can deliver zero accepted routes.
