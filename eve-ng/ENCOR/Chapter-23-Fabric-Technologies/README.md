# ENCOR 23 — Fabric underlay (begeleid)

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
| 1 | UNDERLAY1 Gi0/0 | UNDERLAY2 Gi0/0 | 10.23.1.1 | 10.23.1.2 |
| 2 | UNDERLAY2 Gi0/1 | UNDERLAY3 Gi0/0 | 10.23.2.1 | 10.23.2.2 |
| 3 | UNDERLAY1 Gi0/1 | CLIENT1 eth0 | 10.23.3.1 | 10.23.3.2 |
| 4 | UNDERLAY3 Gi0/1 | CLIENT2 eth0 | 10.23.4.1 | 10.23.4.2 |

### Router- en loopbackadressen

| Device | Interface | IPv4-adres | Mask |
|---|---|---|---|
| UNDERLAY1 | Gi0/0 | 10.23.1.1 | 255.255.255.252 |
| UNDERLAY1 | Gi0/1 | 10.23.3.1 | 255.255.255.252 |
| UNDERLAY1 | Loopback0 | 172.16.23.1 | 255.255.255.255 |
| UNDERLAY2 | Gi0/0 | 10.23.1.2 | 255.255.255.252 |
| UNDERLAY2 | Gi0/1 | 10.23.2.1 | 255.255.255.252 |
| UNDERLAY2 | Loopback0 | 172.16.23.2 | 255.255.255.255 |
| UNDERLAY3 | Gi0/0 | 10.23.2.2 | 255.255.255.252 |
| UNDERLAY3 | Gi0/1 | 10.23.4.1 | 255.255.255.252 |
| UNDERLAY3 | Loopback0 | 172.16.23.3 | 255.255.255.255 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| CLIENT1 | 10.23.3.2/30 | 10.23.3.1 |
| CLIENT2 | 10.23.4.2/30 | 10.23.4.1 |

Voer per host `ip ADRES/PREFIX GATEWAY` en `save` uit.

## Evaluatie

Client reachability in gewone IP-underlay; geen echte SD-Access/SD-WAN emulatie.

[Terug naar labcatalogus](../../LABCATALOGUS.md)
