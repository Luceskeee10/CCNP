# ENARSI 02 · NSSA translation

[Cisco objectives](../../validation/SOURCES.md) · 1.10.b–d

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Use OSPF 1 area 0 through R3 and NSSA 10 on R3–R4 including R4 Lo0. Export R4 static discard host 198.51.100.4.

Withdraw the export and convert both sides to stub. Check default injection and explain why the ASBR must stop originating externals.
