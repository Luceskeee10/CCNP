# ENCOR 20 · VRRP and routed failover

[Cisco objectives](../../validation/SOURCES.md) · 3.3.c

Open **ENCOR-20-Configuration**. Build from the interface baseline.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Deploy VRRP group 10 on VLAN 10 with virtual host .254, priorities 110/100 on R1/R2 and preemption. Route each remote Lo0 via the dedicated transit.

## Acceptance tests

show vrrp brief shows R1 master. PC2 ping 172.16.20.2 should recover after disabling R1 Gi0/0. Restore and verify preemption.


