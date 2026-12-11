# ENCOR 29 — Automation tools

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
| 1 | R1 Gi0/0 | R2 Gi0/0 | 10.29.1.1 | 10.29.1.2 |
| 2 | R1 Gi0/1 | PC1 eth0 | 10.29.2.1 | 10.29.2.2 |

### Router- en loopbackadressen

| Device | Interface | IPv4-adres | Mask |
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

Voer per host `ip ADRES/PREFIX GATEWAY` en `save` uit.

## Evaluatie

Mock/automation tests herhaalbaar; alleen live Ansible na eigen SSH-managementconfig.

[Terug naar labcatalogus](../../LABCATALOGUS.md)
