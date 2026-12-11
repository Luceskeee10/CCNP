# ENCOR 25 — AAA en access control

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
| 1 | SW1 Gi0/0 | SW2 Gi0/0 | L2 / geen IP | L2 / geen IP |
| 2 | SW1 Gi0/1 | SW2 Gi0/1 | L2 / geen IP | L2 / geen IP |
| 3 | SW1 Gi0/2 | SW3 Gi0/0 | L2 / geen IP | L2 / geen IP |
| 4 | SW2 Gi0/2 | SW4 Gi0/0 | L2 / geen IP | L2 / geen IP |
| 5 | SW3 Gi0/1 | SW4 Gi0/1 | L2 / geen IP | L2 / geen IP |
| 6 | SW3 Gi0/2 | PC1 eth0 | L2 / geen IP | 192.168.10.10 |
| 7 | SW4 Gi0/2 | PC2 eth0 | L2 / geen IP | 192.168.20.10 |
| 8 | SW2 Gi0/3 | R1 Gi0/0 | L2 / geen IP | L2 / geen IP |

### Router- en loopbackadressen

| Device | Interface | IPv4-adres | Mask |
|---|---|---|---|
| R1 | Gi0/0.10 | 192.168.10.1 | 255.255.255.0 |
| R1 | Gi0/0.20 | 192.168.20.1 | 255.255.255.0 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 192.168.10.10/24 | 192.168.10.1 |
| PC2 | 192.168.20.10/24 | 192.168.20.1 |

Voer per host `ip ADRES/PREFIX GATEWAY` en `save` uit.

## Evaluatie

Lokale login werkt en console recovery blijft mogelijk; RADIUS/802.1X alleen live met extra apparatuur.

[Terug naar labcatalogus](../../LABCATALOGUS.md)
