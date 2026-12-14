# ENCOR 16 · Redundant campus gateway

[Cisco objectives](../../validation/SOURCES.md) · 1.1 / 3.3.c

Open **ENCOR-16-Integrated-Challenge**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Deploy HSRP group 10 on VLAN 10 with virtual host .254, priorities 110/100 on R1/R2 and preemption. Route each remote Lo0 via the dedicated transit. Restore every physical transit and prove service through a second maintenance event.

## Acceptance tests

show standby brief identifies R1 active and R2 standby. From PC1 ping 172.16.16.2 before and after shutting R1 Gi0/0. Restore it and time recovery.

Draw the collapsed core and identify the remaining single switch failure. Contrast gateway failover with SSO. Repeat using VRRP group 10 and show vrrp brief.
