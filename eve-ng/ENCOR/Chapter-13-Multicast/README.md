# ENCOR 13 — Multicast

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
| 1 | R1 Gi0/0 | R2 Gi0/0 | 10.13.1.1 | 10.13.1.2 |
| 2 | R1 Gi0/1 | R4 Gi0/0 | 10.13.2.1 | 10.13.2.2 |
| 3 | R2 Gi0/1 | R3 Gi0/0 | 10.13.3.1 | 10.13.3.2 |
| 4 | R2 Gi0/2 | R4 Gi0/1 | 10.13.4.1 | 10.13.4.2 |
| 5 | R3 Gi0/1 | R5 Gi0/0 | 10.13.5.1 | 10.13.5.2 |
| 6 | R4 Gi0/2 | R5 Gi0/1 | 10.13.6.1 | 10.13.6.2 |
| 7 | R1 Gi0/2 | PC1 eth0 | 10.13.7.2 | 10.13.7.1 |

### Router and loopback addresses

| Device | Interface | IPv4 address | Mask |
|---|---|---|---|
| R1 | Gi0/0 | 10.13.1.1 | 255.255.255.252 |
| R1 | Gi0/1 | 10.13.2.1 | 255.255.255.252 |
| R1 | Gi0/2 | 10.13.7.2 | 255.255.255.252 |
| R1 | Loopback0 | 172.16.13.1 | 255.255.255.255 |
| R2 | Gi0/0 | 10.13.1.2 | 255.255.255.252 |
| R2 | Gi0/1 | 10.13.3.1 | 255.255.255.252 |
| R2 | Gi0/2 | 10.13.4.1 | 255.255.255.252 |
| R2 | Loopback0 | 172.16.13.2 | 255.255.255.255 |
| R3 | Gi0/0 | 10.13.3.2 | 255.255.255.252 |
| R3 | Gi0/1 | 10.13.5.1 | 255.255.255.252 |
| R3 | Loopback0 | 172.16.13.3 | 255.255.255.255 |
| R4 | Gi0/0 | 10.13.2.2 | 255.255.255.252 |
| R4 | Gi0/1 | 10.13.4.2 | 255.255.255.252 |
| R4 | Gi0/2 | 10.13.6.1 | 255.255.255.252 |
| R4 | Loopback0 | 172.16.13.4 | 255.255.255.255 |
| R5 | Gi0/0 | 10.13.5.2 | 255.255.255.252 |
| R5 | Gi0/1 | 10.13.6.2 | 255.255.255.252 |
| R5 | Loopback0 | 172.16.13.5 | 255.255.255.255 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 10.13.7.1/30 | 10.13.7.2 |

For each host, enter `ip ADDRESS/PREFIX GATEWAY` and `save`.

## Assessment

PIM neighbors and RP are reachable; multicast state is demonstrated where supported by the image.

[Back to lab catalog](../../LAB-CATALOG.md)
