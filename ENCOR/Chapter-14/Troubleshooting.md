# ENCOR 14 · Device access controls

[Cisco objectives](../../validation/SOURCES.md) · 5.1 / 5.2.a

Open **ENCOR-14-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Restrict R1 VTY 0–4 to SSH from R2 Gi0/0. Use ACL 12 and a local AAA login list OPS with operator privilege 15 and lab password LabOnly901. Keep console access.

## Acceptance tests

Inspect show access-lists 12 and show running-config | section line vty. Only the R2 address should match. For live login generate RSA keys as described in setup and test from R2 and R3.

Lab only. Inspect additional VTY ranges before allowing any external access.
