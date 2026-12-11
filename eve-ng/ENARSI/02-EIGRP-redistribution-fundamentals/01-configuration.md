# ENARSI 02.1 — Redistribution | Configuration

**Duur:** 45 minuten (richttijd) · **Lab:** [Configuration.unl](Configuration.unl)

## Scenario en opdracht

Je beheert een geïsoleerd enterprise-oefennetwerk. Maak R1 OSPF+EIGRP border. Voor basis: OSPF over alle routers en EIGRP AS100 op dezelfde links. Voeg op R2 Loopback10 198.51.100.2/32 uitsluitend toe aan OSPF met ip ospf 1 area 0 onder Loopback10 (geen EIGRP network statement). Redistribute OSPF naar EIGRP op R1 met seed metric 10000 100 255 1 1500. Bekijk EIGRP topology voor testprefix.

## Voorbereiding

1. Importeer de hieronder gelinkte UNL, start de nodes en controleer de basisconfiguratie.
2. Controleer de imagekeuze en alle benodigde interfaces met `show ip interface brief` of `show interfaces status`.
3. Indien startup-config ontbreekt: gebruik [configs/Configuration](configs/Configuration) en sla de configuratie op. Voor VPCS gebruik de onderstaande adressen.
4. Noteer uitgangssituatie, wijzig alleen de benodigde devices en houd consoletoegang open.

## Netwerktekening

![Netwerktopologie](topology.svg)

## Interface- en IP-plan

| Link | A | B | IP A | IP B |
|---:|---|---|---|---|
| 1 | R1 Gi0/0 | R2 Gi0/0 | 10.31.1.1 | 10.31.1.2 |
| 2 | R1 Gi0/1 | R4 Gi0/0 | 10.31.2.1 | 10.31.2.2 |
| 3 | R2 Gi0/1 | R3 Gi0/0 | 10.31.3.1 | 10.31.3.2 |
| 4 | R2 Gi0/2 | R4 Gi0/1 | 10.31.4.1 | 10.31.4.2 |
| 5 | R3 Gi0/1 | R5 Gi0/0 | 10.31.5.1 | 10.31.5.2 |
| 6 | R4 Gi0/2 | R5 Gi0/1 | 10.31.6.1 | 10.31.6.2 |
| 7 | R1 Gi0/2 | PC1 eth0 | 10.31.7.2 | 10.31.7.1 |

### Router- en loopbackadressen

| Device | Interface | IPv4-adres | Mask |
|---|---|---|---|
| R1 | Gi0/0 | 10.31.1.1 | 255.255.255.252 |
| R1 | Gi0/1 | 10.31.2.1 | 255.255.255.252 |
| R1 | Gi0/2 | 10.31.7.2 | 255.255.255.252 |
| R1 | Loopback0 | 172.16.31.1 | 255.255.255.255 |
| R2 | Gi0/0 | 10.31.1.2 | 255.255.255.252 |
| R2 | Gi0/1 | 10.31.3.1 | 255.255.255.252 |
| R2 | Gi0/2 | 10.31.4.1 | 255.255.255.252 |
| R2 | Loopback0 | 172.16.31.2 | 255.255.255.255 |
| R3 | Gi0/0 | 10.31.3.2 | 255.255.255.252 |
| R3 | Gi0/1 | 10.31.5.1 | 255.255.255.252 |
| R3 | Loopback0 | 172.16.31.3 | 255.255.255.255 |
| R4 | Gi0/0 | 10.31.2.2 | 255.255.255.252 |
| R4 | Gi0/1 | 10.31.4.2 | 255.255.255.252 |
| R4 | Gi0/2 | 10.31.6.1 | 255.255.255.252 |
| R4 | Loopback0 | 172.16.31.4 | 255.255.255.255 |
| R5 | Gi0/0 | 10.31.5.2 | 255.255.255.252 |
| R5 | Gi0/1 | 10.31.6.2 | 255.255.255.252 |
| R5 | Loopback0 | 172.16.31.5 | 255.255.255.255 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 10.31.7.1/30 | 10.31.7.2 |

Voer per host `ip ADRES/PREFIX GATEWAY` en `save` uit.

## Uitvoering

- [ ] Controleer de fysieke/logische links en lokale IP-connectiviteit.
- [ ] Voer de eisen uit **Scenario en opdracht** in volgorde uit; maak vóór een wijziging een kopie van je werkende config.
- [ ] Leg een voorspelling vast (route, poortrol, neighbor of policy-resultaat) en vergelijk met de uitkomst.
- [ ] Test de normale en afwijkende situatie; herstel iedere tijdelijke fout.

## Verificatie en acceptatie

- [ ] `show ip protocols`: noteer relevante output.
- [ ] `show ip eigrp topology`: noteer relevante output.
- [ ] `show ip route`: noteer relevante output.

**Geslaagd wanneer:** Testprefix zichtbaar in EIGRP topology na herstel; RIB kan OSPF prefereren.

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
