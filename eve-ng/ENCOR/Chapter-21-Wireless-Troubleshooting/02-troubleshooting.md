# ENCOR 21.2 — WLAN-troubleshooting (begeleid) | Troubleshooting

**Duur:** 30 minuten (richttijd) · **Lab:** [Troubleshooting.unl](Troubleshooting.unl)

## Scenario en opdracht

Je beheert een geïsoleerd enterprise-oefennetwerk. Na baseline: configureer PC2 foutief met gateway 192.168.20.254. Diagnoseer met gatewayping en IP-config; herstel .1. Beschrijf welk WLAN-bewijs in echt netwerk nodig is.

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
| 1 | R1 Gi0/0 | SW1 Gi0/0 | L2 / geen IP | L2 / geen IP |
| 2 | SW1 Gi0/1 | PC1 eth0 | L2 / geen IP | 192.168.10.10 |
| 3 | SW1 Gi0/2 | PC2 eth0 | L2 / geen IP | 192.168.20.10 |

### Router- en loopbackadressen

| Device | Interface | IPv4-adres | Mask |
|---|---|---|---|
| R1 | Loopback0 | 172.16.21.1 | 255.255.255.255 |
| R1 | Gi0/0.10 | 192.168.10.1 | 255.255.255.0 |
| R1 | Gi0/0.20 | 192.168.20.1 | 255.255.255.0 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 192.168.10.10/24 | 192.168.10.1 |
| PC2 | 192.168.20.10/24 | 192.168.20.1 |

Voer per host `ip ADRES/PREFIX GATEWAY` en `save` uit.

**Handmatige bekabelde voorbereiding:** op SW1 Gi0/0 trunk; VLAN 10 access op Gi0/1, VLAN 20 access op Gi0/2. Op R1 Gi0/0 no shutdown; subinterfaces .10 en .20 met encapsulation dot1Q VLAN-ID en bovenstaande IP’s. Dit is doelconfig, niet automatisch aanwezig.

## Uitvoering

- [ ] Controleer de fysieke/logische links en lokale IP-connectiviteit.
- [ ] Voer de eisen uit **Scenario en opdracht** in volgorde uit; maak vóór een wijziging een kopie van je werkende config.
- [ ] Leg een voorspelling vast (route, poortrol, neighbor of policy-resultaat) en vergelijk met de uitkomst.
- [ ] Test de normale en afwijkende situatie; herstel iedere tijdelijke fout.

## Verificatie en acceptatie

- [ ] `show vlan brief`: noteer relevante output.
- [ ] `show interfaces trunk`: noteer relevante output.
- [ ] `show ip interface brief`: noteer relevante output.

**Geslaagd wanneer:** PC2 kan gateway bereiken; incidentrapport onderscheidt bekabelde tests van RF/WLC-data.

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
