# ENCOR 05.3 — 802.1Q en LACP | Challenge

**Duur:** 60 minuten (richttijd) · **Lab:** [Challenge.unl](Challenge.unl)

## Scenario en opdracht

Je beheert een geïsoleerd enterprise-oefennetwerk. Test active/passive, daarna passive/passive: documenteer waarom de bundel niet vormt. Herstel active/passive en schakel één member uit; bewijs dat Po1 operationeel blijft.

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

## Uitvoering

- [ ] Controleer de fysieke/logische links en lokale IP-connectiviteit.
- [ ] Voer de eisen uit **Scenario en opdracht** in volgorde uit; maak vóór een wijziging een kopie van je werkende config.
- [ ] Leg een voorspelling vast (route, poortrol, neighbor of policy-resultaat) en vergelijk met de uitkomst.
- [ ] Test de normale en afwijkende situatie; herstel iedere tijdelijke fout.

## Verificatie en acceptatie

- [ ] `show etherchannel summary`: noteer relevante output.
- [ ] `show lacp neighbor`: noteer relevante output.
- [ ] `show interfaces trunk`: noteer relevante output.

**Geslaagd wanneer:** Po1 is Layer 2 in use, beide members gebundeld, VLAN 10/20/30 toegestaan; één member mag uitvallen.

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

[Referentieconfiguratie](configs/Solution) — bij begeleide onderwerpen is dit alleen de basisconfiguratie, niet een volledig antwoord. [Ingebouwde fout](FAULT-SOLUTION.md) — spoiler.

[Terug naar hoofdstuk](README.md)
