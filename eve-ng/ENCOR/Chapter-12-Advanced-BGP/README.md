# ENCOR 12 — BGP Policy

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
| 1 | R1 Gi0/0 | R2 Gi0/0 | 10.12.1.1 | 10.12.1.2 |
| 2 | R2 Gi0/1 | R3 Gi0/0 | 10.12.2.1 | 10.12.2.2 |
| 3 | R2 Gi0/2 | R4 Gi0/0 | 10.12.3.1 | 10.12.3.2 |
| 4 | R3 Gi0/1 | R5 Gi0/0 | 10.12.4.1 | 10.12.4.2 |
| 5 | R4 Gi0/1 | R5 Gi0/1 | 10.12.5.1 | 10.12.5.2 |

### Router and loopback addresses

| Device | Interface | IPv4 address | Mask |
|---|---|---|---|
| R1 | Gi0/0 | 10.12.1.1 | 255.255.255.252 |
| R1 | Loopback0 | 172.16.12.1 | 255.255.255.255 |
| R2 | Gi0/0 | 10.12.1.2 | 255.255.255.252 |
| R2 | Gi0/1 | 10.12.2.1 | 255.255.255.252 |
| R2 | Gi0/2 | 10.12.3.1 | 255.255.255.252 |
| R2 | Loopback0 | 172.16.12.2 | 255.255.255.255 |
| R3 | Gi0/0 | 10.12.2.2 | 255.255.255.252 |
| R3 | Gi0/1 | 10.12.4.1 | 255.255.255.252 |
| R3 | Loopback0 | 172.16.12.3 | 255.255.255.255 |
| R4 | Gi0/0 | 10.12.3.2 | 255.255.255.252 |
| R4 | Gi0/1 | 10.12.5.1 | 255.255.255.252 |
| R4 | Loopback0 | 172.16.12.4 | 255.255.255.255 |
| R5 | Gi0/0 | 10.12.4.2 | 255.255.255.252 |
| R5 | Gi0/1 | 10.12.5.2 | 255.255.255.252 |
| R5 | Loopback0 | 172.16.12.5 | 255.255.255.255 |

No VPCS in this topology.

## Assessment

R2 selects R3 as next hop toward R5 /32; the R5 test prefix is filtered; other routes remain available.

[Back to lab catalog](../../LAB-CATALOG.md)
