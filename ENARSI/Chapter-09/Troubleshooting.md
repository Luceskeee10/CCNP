# ENARSI 09 · Branch infrastructure services

[Cisco objectives](../../validation/SOURCES.md) · 4.2–4.5

Open **ENARSI-09-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Build area 0. Relay PC1 leases to R4 Lo0. Reserve gateway .1. On R1 allow SNMPv2c LabRead RO only from R2 Lo0, buffer 16 KiB informational logs and track R4 Lo0 every five seconds as SLA and track 1.

## Acceptance tests

Use ip dhcp on PC1 instead of static setup. R4 show ip dhcp binding lists 10.109.5.2. Check R1 show track 1 for Up, show logging for buffer level and show access-lists 15 for the authorized source.

Polling requires an SNMP client. Use disposable lab credentials only.

Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
