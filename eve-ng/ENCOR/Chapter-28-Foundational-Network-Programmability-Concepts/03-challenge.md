# ENCOR 28.3 — REST en JSON | Challenge

**Duur:** 60 minuten (richttijd) · **Lab:** [Challenge.unl](Challenge.unl)

## Scenario en opdracht

Je beheert een geïsoleerd enterprise-oefennetwerk. Schrijf Python-functie die interfacevelden valideert en tel interfaces per status. Vergelijk RESTCONF, NETCONF en REST; echte IOS-XE API vereist aparte managementconfig.

## Voorbereiding

1. Importeer de hieronder gelinkte UNL, start de nodes en controleer de basisconfiguratie. Deze variant start vanaf basisconfiguratie; voltooi eerst de Configuration-eisen, tenzij de opdracht een alternatief ontwerp noemt.
2. Controleer de imagekeuze en alle benodigde interfaces met `show ip interface brief` of `show interfaces status`.
3. Indien startup-config ontbreekt: gebruik [configs/Challenge](configs/Challenge) en sla de configuratie op. Voor VPCS gebruik de onderstaande adressen.
4. Noteer uitgangssituatie, wijzig alleen de benodigde devices en houd consoletoegang open.

## Netwerktekening

![Netwerktopologie](topology.svg)

## Interface- en IP-plan

| Link | A | B | IP A | IP B |
|---:|---|---|---|---|
| 1 | R1 Gi0/0 | R2 Gi0/0 | 10.28.1.1 | 10.28.1.2 |
| 2 | R1 Gi0/1 | PC1 eth0 | 10.28.2.1 | 10.28.2.2 |

### Router- en loopbackadressen

| Device | Interface | IPv4-adres | Mask |
|---|---|---|---|
| R1 | Gi0/0 | 10.28.1.1 | 255.255.255.252 |
| R1 | Gi0/1 | 10.28.2.1 | 255.255.255.252 |
| R1 | Loopback0 | 172.16.28.1 | 255.255.255.255 |
| R2 | Gi0/0 | 10.28.1.2 | 255.255.255.252 |
| R2 | Loopback0 | 172.16.28.2 | 255.255.255.255 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 10.28.2.2/30 | 10.28.2.1 |

Voer per host `ip ADRES/PREFIX GATEWAY` en `save` uit.

## Uitvoering

- [ ] Controleer de fysieke/logische links en lokale IP-connectiviteit.
- [ ] Voer de eisen uit **Scenario en opdracht** in volgorde uit; maak vóór een wijziging een kopie van je werkende config.
- [ ] Leg een voorspelling vast (route, poortrol, neighbor of policy-resultaat) en vergelijk met de uitkomst.
- [ ] Test de normale en afwijkende situatie; herstel iedere tijdelijke fout.

## Verificatie en acceptatie

- [ ] `show ip interface brief`: noteer relevante output.

**Geslaagd wanneer:** Mock-API response gevalideerd en fout netjes afgehandeld; geen echte IOS API geclaimd.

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
