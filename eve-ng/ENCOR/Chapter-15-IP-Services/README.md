# ENCOR 15 — IP Services

![Network Topology](topology.svg)

## Lab Tasks

| Lab | Task Workbook | Starting File |
|---|---|---|
| 1 | [Configuration](01-configuration.md) | [Configuration.unl](Configuration.unl) |
| 2 | [Troubleshooting](02-troubleshooting.md) | [Troubleshooting.unl](Troubleshooting.unl) |
| 3 | [Challenge](03-challenge.md) | [Challenge.unl](Challenge.unl) |

## IP and Interface Plan

| Link | A | B | IP A | IP B |
|---:|---|---|---|---|
| 1 | SW1 Gi0/0 | SW2 Gi0/0 | L2 / no IP | L2 / no IP |
| 2 | SW1 Gi0/1 | SW2 Gi0/1 | L2 / no IP | L2 / no IP |
| 3 | SW1 Gi0/2 | SW3 Gi0/0 | L2 / no IP | L2 / no IP |
| 4 | SW2 Gi0/2 | SW4 Gi0/0 | L2 / no IP | L2 / no IP |
| 5 | SW3 Gi0/1 | SW4 Gi0/1 | L2 / no IP | L2 / no IP |
| 6 | SW3 Gi0/2 | PC1 eth0 | L2 / no IP | 192.168.10.10 |
| 7 | SW4 Gi0/2 | PC2 eth0 | L2 / no IP | 192.168.20.10 |
| 8 | SW2 Gi0/3 | R1 Gi0/0 | L2 / no IP | L2 / no IP |

### Router and loopback addresses

| Device | Interface | IPv4 address | Mask |
|---|---|---|---|
| R1 | Gi0/0.10 | 192.168.10.1 | 255.255.255.0 |
| R1 | Gi0/0.20 | 192.168.20.1 | 255.255.255.0 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 192.168.10.10/24 | 192.168.10.1 |
| PC2 | 192.168.20.10/24 | 192.168.20.1 |

For each host, enter `ip ADDRESS/PREFIX GATEWAY` and `save`.

**HSRP target IPs:** change R1 .1 to .2, R2 .3 on VLAN10/20; virtual .1. The table shows the original startup configuration.

## Assessment

One Active and one Standby per VLAN; after R1 fails, R2 takes over the gateway. Requires an extra node, six network devices total.

[Back to lab catalog](../../LAB-CATALOG.md)
