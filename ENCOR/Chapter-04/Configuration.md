# ENCOR 04 · Campus aggregation

[Cisco objectives](../../validation/SOURCES.md) · 3.1.a–b

Open **ENCOR-04-Configuration**. Build from the interface baseline.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Bundle both SW1–SW2 trunks as Po1 with both ends initiating LACP. Carry only VLANs 10 and 20 on this bundle.

## Acceptance tests

show etherchannel summary shows Po1(SU) with two P members. Check show interfaces trunk and show lacp neighbor.

Rebuild both ends using PAgP desirable/auto. Verify with show pagp neighbor. Explain why two auto endpoints fail.
