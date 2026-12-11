# ENCOR 16 — GRE

![Netwerktopologie](topology.svg)

## Opdrachten

| Lab | Opdrachtfiche | Startbestand |
|---|---|---|
| 1 | [Configuration](01-configuration.md) | [Configuration.unl](Configuration.unl) |
| 2 | [Troubleshooting](02-troubleshooting.md) | [Troubleshooting.unl](Troubleshooting.unl) |
| 3 | [Challenge](03-challenge.md) | [Challenge.unl](Challenge.unl) |

## IP- en interfaceplan

| Link | A | B | IP A | IP B |
|---:|---|---|---|---|
| 1 | EDGE1 Gi0/0 | ISP Gi0/0 | 10.16.1.1 | 10.16.1.2 |
| 2 | ISP Gi0/1 | EDGE2 Gi0/0 | 10.16.2.1 | 10.16.2.2 |
| 3 | EDGE1 Gi0/1 | PC1 eth0 | 10.16.3.1 | 10.16.3.2 |
| 4 | EDGE2 Gi0/1 | PC2 eth0 | 10.16.4.1 | 10.16.4.2 |

### Router- en loopbackadressen

| Device | Interface | IPv4-adres | Mask |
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

Voer per host `ip ADRES/PREFIX GATEWAY` en `save` uit.

## Evaluatie

Tunnel up/up en beide PC's bereikbaar via tunnel; verkeer naar tunnel destination gebruikt ISP.

[Terug naar labcatalogus](../../LABCATALOGUS.md)
