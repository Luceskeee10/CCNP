# ENCOR 10.2 — OSPFv3 | Troubleshooting

**Duur:** 30 minuten (richttijd) · **Lab:** [Troubleshooting.unl](Troubleshooting.unl)

## Scenario en opdracht

Je beheert een geïsoleerd enterprise-oefennetwerk. Bouw eerst Configuration; schakel OSPFv3 op R2 Gi0/0 uit. Onderzoek link-local adressen, router IDs en interfaceactivatie; herstel.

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
| 1 | R1 Gi0/0 | R2 Gi0/0 | 10.10.1.1 | 10.10.1.2 |
| 2 | R1 Gi0/1 | R4 Gi0/0 | 10.10.2.1 | 10.10.2.2 |
| 3 | R2 Gi0/1 | R3 Gi0/0 | 10.10.3.1 | 10.10.3.2 |
| 4 | R2 Gi0/2 | R4 Gi0/1 | 10.10.4.1 | 10.10.4.2 |
| 5 | R3 Gi0/1 | R5 Gi0/0 | 10.10.5.1 | 10.10.5.2 |
| 6 | R4 Gi0/2 | R5 Gi0/1 | 10.10.6.1 | 10.10.6.2 |
| 7 | R1 Gi0/2 | PC1 eth0 | 10.10.7.2 | 10.10.7.1 |

### Router- en loopbackadressen

| Device | Interface | IPv4-adres | Mask |
|---|---|---|---|
| R1 | Gi0/0 | 10.10.1.1 | 255.255.255.252 |
| R1 | Gi0/1 | 10.10.2.1 | 255.255.255.252 |
| R1 | Gi0/2 | 10.10.7.2 | 255.255.255.252 |
| R1 | Loopback0 | 172.16.10.1 | 255.255.255.255 |
| R2 | Gi0/0 | 10.10.1.2 | 255.255.255.252 |
| R2 | Gi0/1 | 10.10.3.1 | 255.255.255.252 |
| R2 | Gi0/2 | 10.10.4.1 | 255.255.255.252 |
| R2 | Loopback0 | 172.16.10.2 | 255.255.255.255 |
| R3 | Gi0/0 | 10.10.3.2 | 255.255.255.252 |
| R3 | Gi0/1 | 10.10.5.1 | 255.255.255.252 |
| R3 | Loopback0 | 172.16.10.3 | 255.255.255.255 |
| R4 | Gi0/0 | 10.10.2.2 | 255.255.255.252 |
| R4 | Gi0/1 | 10.10.4.2 | 255.255.255.252 |
| R4 | Gi0/2 | 10.10.6.1 | 255.255.255.252 |
| R4 | Loopback0 | 172.16.10.4 | 255.255.255.255 |
| R5 | Gi0/0 | 10.10.5.2 | 255.255.255.252 |
| R5 | Gi0/1 | 10.10.6.2 | 255.255.255.252 |
| R5 | Loopback0 | 172.16.10.5 | 255.255.255.255 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 10.10.7.1/30 | 10.10.7.2 |

Voer per host `ip ADRES/PREFIX GATEWAY` en `save` uit.

### IPv6-doelplanning

| Link | A IPv6 | B IPv6 |
|---|---|---|
| 1 | R1 2001:db8:10:1::1/64 | R2 2001:db8:10:1::2/64 |
| 2 | R1 2001:db8:10:2::1/64 | R4 2001:db8:10:2::2/64 |
| 3 | R2 2001:db8:10:3::1/64 | R3 2001:db8:10:3::2/64 |
| 4 | R2 2001:db8:10:4::1/64 | R4 2001:db8:10:4::2/64 |
| 5 | R3 2001:db8:10:5::1/64 | R5 2001:db8:10:5::2/64 |
| 6 | R4 2001:db8:10:6::1/64 | R5 2001:db8:10:6::2/64 |

Loopback0 R1–R5: 2001:db8:10:100::1 t/m ::5 /128.

## Uitvoering

- [ ] Controleer de fysieke/logische links en lokale IP-connectiviteit.
- [ ] Voer de eisen uit **Scenario en opdracht** in volgorde uit; maak vóór een wijziging een kopie van je werkende config.
- [ ] Leg een voorspelling vast (route, poortrol, neighbor of policy-resultaat) en vergelijk met de uitkomst.
- [ ] Test de normale en afwijkende situatie; herstel iedere tijdelijke fout.

## Verificatie en acceptatie

- [ ] `show ipv6 ospf neighbor`: noteer relevante output.
- [ ] `show ipv6 route ospf`: noteer relevante output.
- [ ] `show ipv6 interface brief`: noteer relevante output.

**Geslaagd wanneer:** IPv6 loopbacks zijn wederzijds bereikbaar; OSPFv3 adjacencies FULL.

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
