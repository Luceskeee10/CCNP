# ENARSI 06 · Encrypted single-hub DMVPN

[Cisco objectives](../../validation/SOURCES.md) · 2.3.a–e

Open **ENARSI-06-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Build area 0 underlay with R1 hub, R3/R4 spokes and R2 transit. Use Lo0 NBMA, Tunnel0 192.0.2.router-number/24, mGRE key 100 and NHRP 100. Protect tunnels using the isolated IKE profile with wildcard peer.

## Acceptance tests

Verify loopback pings first. R1 show dmvpn must show two dynamic peers. Ping 192.0.2.4 from R3 Tunnel0 repeatedly. Check show ip nhrp for direct mapping and show crypto ipsec sa for increasing counters on the spoke pair.

Requires mGRE, NHRP and IPsec. Keep wildcard authentication confined to the isolated topology.

Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
