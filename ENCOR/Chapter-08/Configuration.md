# ENCOR 08 · Two external paths

[Cisco objectives](../../validation/SOURCES.md) · 3.2.c

Open **ENCOR-08-Configuration**. Build from the interface baseline.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Use AS 65000 plus router number. Peer across every router link using interface addresses and advertise each Lo0 /32.

## Acceptance tests

R1 show ip bgp summary has two established peers. show ip bgp 172.16.8.4 displays two AS paths. Identify the selected path and explain the tie breaker.

For internal peering compare the [iBGP exercise](../../academy-v2/BGP/068-ibgp-configuration.md).
