# ENARSI 10 · Dual-domain branch outage

[Cisco objectives](../../validation/SOURCES.md) · 1.4 / 1.9 / 1.10 / 4.5

[Integrated challenge](Integrated-Challenge.md)

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Restore the branch in 40 minutes. Use EIGRP 100 R1–R2 including PC1, OSPF 1 area 0 R2–R4 and all Lo0s. At R2 export EIGRP with tag 100 and OSPF with tag 200 and seed 10000 100 255 1 1500. Block returning tags. Track R4 Lo0 from R1 every ten seconds with SLA 7.

Distinguish a missing return route from a false monitoring alarm. Submit a timeline with evidence for each dependency.
