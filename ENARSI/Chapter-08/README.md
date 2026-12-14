# ENARSI 08 · Edge and control-plane protection

[Cisco objectives](../../validation/SOURCES.md) · 3.1–3.3

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Use area 0. On R1 apply strict uRPF and allow only PC1 IPv4 source on Gi0/2. Use 2001:db8:108::1/64 there with inbound IPv6 Telnet denied and other IPv6 allowed. Police SSH to CPU at 64 kbps. Use local VTY AAA with ops / LabOnly901 and SSH only.

CoPP depends on platform. For IPv6 TCP testing replace PC1 with an IPv6-capable client. Use console throughout.
