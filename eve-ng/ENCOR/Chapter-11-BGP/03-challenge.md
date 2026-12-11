# ENCOR 11.3 — eBGP | Challenge

**Duur:** 60 minuten (richttijd) · **Lab:** [Challenge.unl](Challenge.unl)

## Scenario en opdracht

Je beheert een geïsoleerd enterprise-oefennetwerk. Vergelijk de twee AS-paden R2–R3–R5 en R2–R4–R5; prepend AS 65004 aan de uitgaande advertentie van R5-lus via R4 (op R4 richting R2) en bewijs padkeuze.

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
| 1 | R1 Gi0/0 | R2 Gi0/0 | 10.11.1.1 | 10.11.1.2 |
| 2 | R2 Gi0/1 | R3 Gi0/0 | 10.11.2.1 | 10.11.2.2 |
| 3 | R2 Gi0/2 | R4 Gi0/0 | 10.11.3.1 | 10.11.3.2 |
| 4 | R3 Gi0/1 | R5 Gi0/0 | 10.11.4.1 | 10.11.4.2 |
| 5 | R4 Gi0/1 | R5 Gi0/1 | 10.11.5.1 | 10.11.5.2 |

### Router- en loopbackadressen

| Device | Interface | IPv4-adres | Mask |
|---|---|---|---|
| R1 | Gi0/0 | 10.11.1.1 | 255.255.255.252 |
| R1 | Loopback0 | 172.16.11.1 | 255.255.255.255 |
| R2 | Gi0/0 | 10.11.1.2 | 255.255.255.252 |
| R2 | Gi0/1 | 10.11.2.1 | 255.255.255.252 |
| R2 | Gi0/2 | 10.11.3.1 | 255.255.255.252 |
| R2 | Loopback0 | 172.16.11.2 | 255.255.255.255 |
| R3 | Gi0/0 | 10.11.2.2 | 255.255.255.252 |
| R3 | Gi0/1 | 10.11.4.1 | 255.255.255.252 |
| R3 | Loopback0 | 172.16.11.3 | 255.255.255.255 |
| R4 | Gi0/0 | 10.11.3.2 | 255.255.255.252 |
| R4 | Gi0/1 | 10.11.5.1 | 255.255.255.252 |
| R4 | Loopback0 | 172.16.11.4 | 255.255.255.255 |
| R5 | Gi0/0 | 10.11.4.2 | 255.255.255.252 |
| R5 | Gi0/1 | 10.11.5.2 | 255.255.255.252 |
| R5 | Loopback0 | 172.16.11.5 | 255.255.255.255 |

Geen VPCS in deze topologie.

## Uitvoering

- [ ] Controleer de fysieke/logische links en lokale IP-connectiviteit.
- [ ] Voer de eisen uit **Scenario en opdracht** in volgorde uit; maak vóór een wijziging een kopie van je werkende config.
- [ ] Leg een voorspelling vast (route, poortrol, neighbor of policy-resultaat) en vergelijk met de uitkomst.
- [ ] Test de normale en afwijkende situatie; herstel iedere tijdelijke fout.

## Verificatie en acceptatie

- [ ] `show ip bgp summary`: noteer relevante output.
- [ ] `show ip bgp`: noteer relevante output.
- [ ] `show ip route bgp`: noteer relevante output.

**Geslaagd wanneer:** Alle directe eBGP-sessies Established; alle /32 loopbacks bereikbaar.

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
