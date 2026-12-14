# ENARSI 02 · NSSA translation

[Cisco objectives](../../validation/SOURCES.md) · 1.10.b–d

Open **ENARSI-02-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Use OSPF 1 area 0 through R3 and NSSA 10 on R3–R4 including R4 Lo0. Export R4 static discard host 198.51.100.4.

## Acceptance tests

R3 show ip ospf neighbor has two FULL peers. Compare show ip ospf database nssa-external on R4 with show ip ospf database external on R1. Expect type 7 translated to type 5 and O E2 on R1.

Withdraw the export and convert both sides to stub. Check default injection and explain why the ASBR must stop originating externals.

Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
