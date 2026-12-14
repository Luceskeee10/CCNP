# ENARSI 04 · Mutual redistribution

[Cisco objectives](../../validation/SOURCES.md) · 1.1–1.4

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Place R1–R2 in EIGRP 100 and R2–R4 in OSPF 1 area 0. Include loopbacks and PC network. At R2 export OSPF with seed 10000 100 255 1 1500 and tag 200. Export EIGRP with tag 100 and prevent reentry in both directions.

Draw the feedback path if a second redistribution point were added. This single border tests the policies without creating a live loop.
