# ENCOR 10 · QoS at the WAN edge

[Cisco objectives](../../validation/SOURCES.md) · 1.4

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Classify PC1 ICMP on R1 ingress as PROBE. Mark AF31 and police to 128 kbps with an 8000-byte burst. Shape Gi0/0 output to 1 Mbps.

Feature dependent. Explain why a shaper buffers excess packets and a drop policer does not. Virtual throughput is not a hardware benchmark.
