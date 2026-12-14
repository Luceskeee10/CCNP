# ENARSI 12 · IPv6 routing incident

[Cisco objectives](../../validation/SOURCES.md) · 1.10.a–b

Open **ENARSI-12-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Enable IPv6 forwarding and OSPFv3 process 10 area 0 with repeated-digit router IDs. Use 2001:db8:112:100::N/128 for router N Lo0. Number router links in table order from 1 using 2001:db8:112:link::/64 with ::1 on left and ::2 on right.

## Acceptance tests

R4 show ipv6 ospf neighbor lists two FULL peers. Check show ipv6 route ospf for R1 Lo0. Ping 2001:db8:112:100::1 from R4 Lo0. Disable one R4 uplink at a time and verify continued delivery.



Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
