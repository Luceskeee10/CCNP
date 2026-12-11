# ENCOR 23.2 — Fabric underlay (begeleid) | Troubleshooting

**Duur:** 30 minuten (richttijd) · **Lab:** [Troubleshooting.unl](Troubleshooting.unl)

## Scenario en opdracht

Je beheert een geïsoleerd enterprise-oefennetwerk. Na baseline: shutdown UNDERLAY2 Gi0/1. Lokaliseer de onderlaybreuk met neighbors en route lookup, herstel; verklaar impact op overlay.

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

## Uitvoering

- [ ] Controleer de fysieke/logische links en lokale IP-connectiviteit.
- [ ] Voer de eisen uit **Scenario en opdracht** in volgorde uit; maak vóór een wijziging een kopie van je werkende config.
- [ ] Leg een voorspelling vast (route, poortrol, neighbor of policy-resultaat) en vergelijk met de uitkomst.
- [ ] Test de normale en afwijkende situatie; herstel iedere tijdelijke fout.

## Verificatie en acceptatie

- [ ] `show ip ospf neighbor`: noteer relevante output.
- [ ] `show ip route`: noteer relevante output.
- [ ] `traceroute`: noteer relevante output.

**Geslaagd wanneer:** Client reachability in gewone IP-underlay; geen echte SD-Access/SD-WAN emulatie.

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
