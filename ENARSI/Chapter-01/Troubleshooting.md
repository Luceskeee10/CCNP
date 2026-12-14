# ENARSI 01 · Named EIGRP branch

[Cisco objectives](../../validation/SOURCES.md) · 1.5 / 1.9

Open **ENARSI-01-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Use ACADEMY IPv4 AS 100 across the diamond including loopbacks. Authenticate R1–R2 with WAN key 1 MD5 LabOnly112. Make R4 a connected/summary stub. Aggregate its Lo10 and Lo11 (192.0.2.1 and .129 /25) on both uplinks. Set R1 Gi0/1 delay 50 units and variance 2.

## Acceptance tests

On R1 show ip eigrp neighbors lists two peers. Inspect show ip eigrp topology all-links and show ip route 192.0.2.0. Expect /24 only. Calculate eligibility using RD < FD and metric within variance. Confirm stub flag on R2 with show ip eigrp neighbors detail.

Named mode required. Compare installed paths with variance 1 after convergence. Record values from your image.

Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
