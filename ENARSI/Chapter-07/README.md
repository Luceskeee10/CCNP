# ENARSI 07 · MPLS L3VPN

[Cisco objectives](../../validation/SOURCES.md) · 2.1–2.2 · configuration extension

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Use R2/R3 as adjacent PEs with OSPF 1 area 0 on the core and PE loopbacks only. Run LDP and VPNv4 AS 65000 between PEs. Use BLUE RD 65000:PE-number and RT 65000:10. Exchange static CE Lo0 host routes and configure reciprocal CE statics.

MPLS-capable image required. Adjacent PEs can use implicit null for transport. Explain why a capture may show only the VPN label.
