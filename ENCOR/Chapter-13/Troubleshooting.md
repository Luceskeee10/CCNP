# ENCOR 13 · Flow visibility and probes

[Cisco objectives](../../validation/SOURCES.md) · 4.1–4.2 / 4.4

Open **ENCOR-13-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Run OSPF area 0. Record IPv4 source, destination, packets and bytes on R1 PC ingress with Flexible NetFlow. Buffer informational messages with milliseconds. Probe R4 Lo0 every five seconds as operation 1.

## Acceptance tests

PC1 pings 172.16.13.4. R1 show flow monitor LAB-MON cache lists this pair. show ip sla statistics reports OK. Check show logging after a controlled interface flap.

Use a Flexible NetFlow capable release. No external collector is needed.
