# ENCOR 10 · QoS at the WAN edge

[Cisco objectives](../../validation/SOURCES.md) · 1.4

Open **ENCOR-10-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Classify PC1 ICMP on R1 ingress as PROBE. Mark AF31 and police to 128 kbps with an 8000-byte burst. Shape Gi0/0 output to 1 Mbps.

## Acceptance tests

Ping 10.10.1.2 from PC1 after adding a return route on R2 or use 10.10.1.1 as target for ingress only. show policy-map interface Gi0/2 shows matching packets. Check Gi0/0 for the shaping rate.

Feature dependent. Explain why a shaper buffers excess packets and a drop policer does not. Virtual throughput is not a hardware benchmark.
