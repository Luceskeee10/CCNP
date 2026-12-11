# ENCOR 16 — GRE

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
| 1 | EDGE1 Gi0/0 | ISP Gi0/0 | 10.16.1.1 | 10.16.1.2 |
| 2 | ISP Gi0/1 | EDGE2 Gi0/0 | 10.16.2.1 | 10.16.2.2 |
| 3 | EDGE1 Gi0/1 | PC1 eth0 | 10.16.3.1 | 10.16.3.2 |
| 4 | EDGE2 Gi0/1 | PC2 eth0 | 10.16.4.1 | 10.16.4.2 |

### Router and loopback addresses

| Device | Interface | IPv4 address | Mask |
|---|---|---|---|
| EDGE1 | Gi0/0 | 10.16.1.1 | 255.255.255.252 |
| EDGE1 | Gi0/1 | 10.16.3.1 | 255.255.255.252 |
| EDGE1 | Loopback0 | 172.16.16.1 | 255.255.255.255 |
| EDGE2 | Gi0/0 | 10.16.2.2 | 255.255.255.252 |
| EDGE2 | Gi0/1 | 10.16.4.1 | 255.255.255.252 |
| EDGE2 | Loopback0 | 172.16.16.3 | 255.255.255.255 |
| ISP | Gi0/0 | 10.16.1.2 | 255.255.255.252 |
| ISP | Gi0/1 | 10.16.2.1 | 255.255.255.252 |
| ISP | Loopback0 | 172.16.16.2 | 255.255.255.255 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 10.16.3.2/30 | 10.16.3.1 |
| PC2 | 10.16.4.2/30 | 10.16.4.1 |

For each host, enter `ip ADDRESS/PREFIX GATEWAY` and `save`.

## Assessment

Tunnel is up/up and both PCs are reachable through it; traffic to the tunnel destination uses ISP.

[Back to lab catalog](../../LAB-CATALOG.md)
