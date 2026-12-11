# ENCOR 16.2 — GRE | Troubleshooting

**Duur:** 30 minuten (richttijd) · **Lab:** [Troubleshooting.unl](Troubleshooting.unl)

## Scenario en opdracht

Je beheert een geïsoleerd enterprise-oefennetwerk. Bouw eerst GRE; verander de destination op EDGE1 naar 192.0.2.99. Controleer underlay, recursive lookup en tunnelstatus; herstel.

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
| 1 | EDGE1 Gi0/0 | ISP Gi0/0 | 10.16.1.1 | 10.16.1.2 |
| 2 | ISP Gi0/1 | EDGE2 Gi0/0 | 10.16.2.1 | 10.16.2.2 |
| 3 | EDGE1 Gi0/1 | PC1 eth0 | 10.16.3.1 | 10.16.3.2 |
| 4 | EDGE2 Gi0/1 | PC2 eth0 | 10.16.4.1 | 10.16.4.2 |

### Router- en loopbackadressen

| Device | Interface | IPv4-adres | Mask |
|---|---|---|---|
| EDGE1 | Gi0/0 | 10.16.1.1 | 255.255.255.252 |
| EDGE1 | Gi0/1 | 10.16.3.1 | 255.255.255.252 |
| EDGE1 | Loopback0 | 172.16.16.1 | 255.255.255.255 |
| EDGE2 | Gi0/0 | 10.16.2.2 | 255.255.255.252 |
| EDGE2 | Gi0/1 | 10.16.4.1 | 255.255.255.252 |
| EDGE2 | Loopback0 | 172.16.16.3 | 255.255.255.255 |
| ISP | Gi0/0 | 10.16.1.2 | 255.255.255.252 |
| ISP | Gi0/1 | 10.16.2.1 | 255.255.255.252 |
| ISP | Loopback0 | 172.16.16.2 | 255.255.255.255 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 10.16.3.2/30 | 10.16.3.1 |
| PC2 | 10.16.4.2/30 | 10.16.4.1 |

Voer per host `ip ADRES/PREFIX GATEWAY` en `save` uit.

## Uitvoering

- [ ] Controleer de fysieke/logische links en lokale IP-connectiviteit.
- [ ] Voer de eisen uit **Scenario en opdracht** in volgorde uit; maak vóór een wijziging een kopie van je werkende config.
- [ ] Leg een voorspelling vast (route, poortrol, neighbor of policy-resultaat) en vergelijk met de uitkomst.
- [ ] Test de normale en afwijkende situatie; herstel iedere tijdelijke fout.

## Verificatie en acceptatie

- [ ] `show interface Tunnel0`: noteer relevante output.
- [ ] `show ip route`: noteer relevante output.
- [ ] `show ip ospf neighbor`: noteer relevante output.
- [ ] `traceroute`: noteer relevante output.

**Geslaagd wanneer:** Tunnel up/up en beide PC's bereikbaar via tunnel; verkeer naar tunnel destination gebruikt ISP.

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
