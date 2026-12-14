# ENARSI 09 · Branch infrastructure services

[Cisco objectives](../../validation/SOURCES.md) · 4.2–4.5

![Port pairs](Topology.svg)

[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)

Build area 0. Relay PC1 leases to R4 Lo0. Reserve gateway .1. On R1 allow SNMPv2c LabRead RO only from R2 Lo0, buffer 16 KiB informational logs and track R4 Lo0 every five seconds as SLA and track 1.

Polling requires an SNMP client. Use disposable lab credentials only.
