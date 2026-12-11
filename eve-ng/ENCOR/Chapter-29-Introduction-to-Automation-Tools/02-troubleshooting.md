# ENCOR 29.2 — Automation tools | Troubleshooting

**Duur:** 30 minuten (richttijd) · **Lab:** [Troubleshooting.unl](Troubleshooting.unl)

## Scenario en opdracht

Je beheert een geïsoleerd enterprise-oefennetwerk. Maak een kopie van inventory met een ongeldig hostadres; analyseer connection failure en herstel. Test EEM appletnaam/trigger afzonderlijk.

## Voorbereiding

1. Importeer de hieronder gelinkte UNL, start de nodes en controleer de basisconfiguratie. Deze variant is een begeleide oefening: bouw eerst de Configuration-opdracht en breng de genoemde fout aan in een kopie; laat indien mogelijk iemand anders de fout aanbrengen.
2. Controleer de imagekeuze en alle benodigde interfaces met `show ip interface brief` of `show interfaces status`.
3. Indien startup-config ontbreekt: gebruik [configs/Troubleshooting](configs/Troubleshooting) en sla de configuratie op. Voor VPCS gebruik de onderstaande adressen.
4. Noteer uitgangssituatie, wijzig alleen de benodigde devices en houd consoletoegang open.

## Netwerktekening

![Netwerktopologie](topology.svg)

## Interface- en IP-plan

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

## Uitvoering

- [ ] Controleer de fysieke/logische links en lokale IP-connectiviteit.
- [ ] Voer de eisen uit **Scenario en opdracht** in volgorde uit; maak vóór een wijziging een kopie van je werkende config.
- [ ] Leg een voorspelling vast (route, poortrol, neighbor of policy-resultaat) en vergelijk met de uitkomst.
- [ ] Test de normale en afwijkende situatie; herstel iedere tijdelijke fout.

## Verificatie en acceptatie

- [ ] `show event manager policy registered`: noteer relevante output.
- [ ] `show logging`: noteer relevante output.
- [ ] `show running-config`: noteer relevante output.

**Geslaagd wanneer:** Mock/automation tests herhaalbaar; alleen live Ansible na eigen SSH-managementconfig.

## In te leveren bij jezelf

| Bewijs | Ingevuld |
|---|---|
| Gebruikte image en versie | |
| Begintoestand / symptoom | |
| Belangrijkste configuratiewijziging | |
| Show-output of pingbewijs vóór/na | |
| Root cause / ontwerpkeuze | |
| Zelfscore /10 | |

Score: 4 punten correcte eisen, 3 verificatiebewijs, 2 analyse, 1 herstel/documentatie. Bij 8/10 geslaagd.

## Oplossingen (pas achteraf)

[Referentieconfiguratie](configs/Solution) — bij begeleide onderwerpen is dit alleen de basisconfiguratie, niet een volledig antwoord. Geen ingebouwde fout; gebruik de scenario-eisen en acceptatiecriteria.

[Terug naar hoofdstuk](README.md)
