# ENCOR 18 — WLC/AP Architecture (Guided)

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
| 1 | R1 Gi0/0 | SW1 Gi0/0 | L2 / no IP | L2 / no IP |
| 2 | SW1 Gi0/1 | PC1 eth0 | L2 / no IP | 192.168.10.10 |
| 3 | SW1 Gi0/2 | PC2 eth0 | L2 / no IP | 192.168.20.10 |

### Router and loopback addresses

| Device | Interface | IPv4 address | Mask |
|---|---|---|---|
| R1 | Loopback0 | 172.16.18.1 | 255.255.255.255 |
| R1 | Gi0/0.10 | 192.168.10.1 | 255.255.255.0 |
| R1 | Gi0/0.20 | 192.168.20.1 | 255.255.255.0 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 192.168.10.10/24 | 192.168.10.1 |
| PC2 | 192.168.20.10/24 | 192.168.20.1 |

For each host, enter `ip ADDRESS/PREFIX GATEWAY` and `save`.

**Manual wired setup:** configure SW1 Gi0/0 as a trunk; VLAN 10 access on Gi0/1 and VLAN 20 access on Gi0/2. On R1 Gi0/0 use no shutdown; configure subinterfaces .10 and .20 with encapsulation dot1Q VLAN-ID and the IP addresses above. This is the target configuration, not automatically preconfigured.

## Assessment

Management and client VLANs work over the wired underlay; WLC/CAPWAP remains a design exercise without additional appliances.

[Back to lab catalog](../../LAB-CATALOG.md)
