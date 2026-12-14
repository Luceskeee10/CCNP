# ENCOR 17 · Remote port analysis

[Cisco objectives](../../validation/SOURCES.md) · 4.3

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Mirror both directions of PC1 traffic to the PC2 analyzer port using RSPAN 90 and session 1. Disable the spare SW1 Gi0/1 trunk.

Requires RSPAN support. PC2 cannot forward normally as a destination. For local SPAN remove session 1 and mirror SW1 Gi0/3 to the disconnected spare Gi0/1 after isolating its far end.
