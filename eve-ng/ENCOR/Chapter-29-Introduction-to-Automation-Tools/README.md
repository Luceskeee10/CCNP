# ENCOR 29 — Automation Tools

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
| 1 | R1 Gi0/0 | R2 Gi0/0 | 10.29.1.1 | 10.29.1.2 |
| 2 | R1 Gi0/1 | PC1 eth0 | 10.29.2.1 | 10.29.2.2 |

### Router and loopback addresses

| Device | Interface | IPv4 address | Mask |
|---|---|---|---|
| R1 | Gi0/0 | 10.29.1.1 | 255.255.255.252 |
| R1 | Gi0/1 | 10.29.2.1 | 255.255.255.252 |
| R1 | Loopback0 | 172.16.29.1 | 255.255.255.255 |
| R2 | Gi0/0 | 10.29.1.2 | 255.255.255.252 |
| R2 | Loopback0 | 172.16.29.2 | 255.255.255.255 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 10.29.2.2/30 | 10.29.2.1 |

For each host, enter `ip ADDRESS/PREFIX GATEWAY` and `save`.

## Assessment

Mock/automation tests are reproducible; live Ansible requires your own SSH management configuration.

[Back to lab catalog](../../LAB-CATALOG.md)
