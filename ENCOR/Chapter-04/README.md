# ENCOR 04 · Campus aggregation

[Cisco objectives](../../validation/SOURCES.md) · 3.1.a–b

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Bundle both SW1–SW2 trunks as Po1 with both ends initiating LACP. Carry only VLANs 10 and 20 on this bundle.

Rebuild both ends using PAgP desirable/auto. Verify with show pagp neighbor. Explain why two auto endpoints fail.
