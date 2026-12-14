# ENARSI 01 · Named EIGRP branch

[Cisco objectives](../../validation/SOURCES.md) · 1.5 / 1.9

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Use ACADEMY IPv4 AS 100 across the diamond including loopbacks. Authenticate R1–R2 with WAN key 1 MD5 LabOnly112. Make R4 a connected/summary stub. Aggregate its Lo10 and Lo11 (192.0.2.1 and .129 /25) on both uplinks. Set R1 Gi0/1 delay 50 units and variance 2.

Named mode required. Compare installed paths with variance 1 after convergence. Record values from your image.
