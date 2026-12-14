# ENARSI 06 · Encrypted single-hub DMVPN

[Cisco objectives](../../validation/SOURCES.md) · 2.3.a–e

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Build area 0 underlay with R1 hub, R3/R4 spokes and R2 transit. Use Lo0 NBMA, Tunnel0 192.0.2.router-number/24, mGRE key 100 and NHRP 100. Protect tunnels using the isolated IKE profile with wildcard peer.

Requires mGRE, NHRP and IPsec. Keep wildcard authentication confined to the isolated topology.
