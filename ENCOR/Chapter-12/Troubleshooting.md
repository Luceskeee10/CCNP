# ENCOR 12 · Protected GRE

[Cisco objectives](../../validation/SOURCES.md) · 2.2.b

Open **ENCOR-12-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Build area 0 underlay and Tunnel0 between R1 and R4 loopbacks with 192.0.2.1 and .2/30. Use the isolated legacy IKEv1 profile in the setup guide.

## Acceptance tests

Ping 192.0.2.2 from R1. Check show interface Tunnel0, show crypto isakmp sa and show crypto ipsec sa. Expect bidirectional encapsulation and decapsulation increments.

Requires crypto support. Use only on disconnected lab segments.
