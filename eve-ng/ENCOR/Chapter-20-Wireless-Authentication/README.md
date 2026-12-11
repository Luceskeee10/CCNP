# ENCOR 20 — WLAN-authenticatie (begeleid)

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
| 1 | R1 Gi0/0 | SW1 Gi0/0 | L2 / geen IP | L2 / geen IP |
| 2 | SW1 Gi0/1 | PC1 eth0 | L2 / geen IP | 192.168.10.10 |
| 3 | SW1 Gi0/2 | PC2 eth0 | L2 / geen IP | 192.168.20.10 |

### Router- en loopbackadressen

| Device | Interface | IPv4-adres | Mask |
|---|---|---|---|
| R1 | Loopback0 | 172.16.20.1 | 255.255.255.255 |
| R1 | Gi0/0.10 | 192.168.10.1 | 255.255.255.0 |
| R1 | Gi0/0.20 | 192.168.20.1 | 255.255.255.0 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 192.168.10.10/24 | 192.168.10.1 |
| PC2 | 192.168.20.10/24 | 192.168.20.1 |

Voer per host `ip ADRES/PREFIX GATEWAY` en `save` uit.

**Handmatige bekabelde voorbereiding:** op SW1 Gi0/0 trunk; VLAN 10 access op Gi0/1, VLAN 20 access op Gi0/2. Op R1 Gi0/0 no shutdown; subinterfaces .10 en .20 met encapsulation dot1Q VLAN-ID en bovenstaande IP’s. Dit is doelconfig, niet automatisch aanwezig.

## Evaluatie

Bekabelde onderlaag bereikbaar; authenticatieflow en foutanalyse gedocumenteerd. Zonder RADIUS/AP geen live EAP.

[Terug naar labcatalogus](../../LABCATALOGUS.md)
