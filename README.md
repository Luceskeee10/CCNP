# CCNP ENCOR & ENARSI — EVE-NG Learning Academy

Nederlandstalige leeromgeving met Engelstalige technische termen. EVE-NG is de enige ondersteunde labomgeving.

## Direct beginnen

1. Start EVE-NG en controleer IOSv en IOSvL2.
2. Download [ENCOR import ZIP](eve-ng/CCNP-ENCOR-EVE.zip) of [ENARSI import ZIP](eve-ng/CCNP-ENARSI-EVE.zip) via GitHub (Download raw file).
3. In EVE-NG kies **Import lab** en selecteer de ZIP. Pak deze niet eerst uit.
4. Open één lab, start de nodes, controleer **Startup-configs** en voer de VPCS-configuraties uit.
5. Open de [complete labcatalogus met alle 111 opdrachtfiches](eve-ng/LABCATALOGUS.md). Kies het hoofdstuk en de variant. Alle relevante IP-adressen, interfaces, doelstellingen, scenario’s en verificatiecriteria staan op de opdrachtpagina.

| Pakket | Onderwerpen | UNL-bestanden |
|---|---:|---:|
| ENCOR | 29 | 87 |
| ENARSI uitbreiding | 8 | 24 |
| Totaal | 37 | 111 |

Elke map bevat een vooraf gemaakte topologie, SVG-netwerktekening, poortmapping, configuratiebestanden en drie oefenvarianten. Configuration en Challenge starten met een basisconfiguratie; Troubleshooting bevat voor de ondersteunde scenario's een geïnjecteerde fout. Overige scenario's zijn expliciet begeleide opdrachten, geen werkende fout-snapshot. Dit is geen garantie op volledige examendekking.

## Imageprofiel

| Rol | EVE mapnaam | Template |
|---|---|---|
| Router | vios-router | vios |
| Switch | viosl2-switch | viosl2 |
| Host | ingebouwde VPCS | vpcs |
| IOS-XE verdieping (optioneel) | c8000v-17.06.03 | c8000v |
| IOS-XE alternatief (optioneel) | csr1000vng-universalk9.17.03.05 | csr1000vng |

De ZIPs gebruiken de lichte IOSv/IOSvL2-images, zodat ze passen op een 32 GB laptop en binnen zeven netwerkapparaten per lab. Gebruik rechtmatig verkregen images. CSR en Catalyst zijn optionele handmatige vervangers voor afzonderlijke IOS-XE-opdrachten; hun interfacebenamingen verschillen. Geen vendor-images inbegrepen.

- [Installatie en import](eve-ng/INSTALLATIE.md)
- [Studievoortgang ENCOR](tracking/progress.csv)
- [Studievoortgang ENARSI](eve-ng/ENARSI-progress.csv)
- [Complete labcatalogus](eve-ng/LABCATALOGUS.md)
- [Eindopdracht](FINAL-CAPSTONE.md)

## Status en beperkingen

XML, links, configuratie-encoding en ZIP-structuur zijn offline gevalideerd. De labs zijn niet live gestart op een EVE-NG server; controleer startup-configs en image-specifieke CLI-ondersteuning. VPCS IPs worden handmatig ingesteld. Wireless RF/roaming, echte SD-Access/SD-WAN en bepaalde security- en automationfeatures vragen aanvullende appliances of sandboxes. De ENARSI-uitbreiding is een basisset, geen volledige ENARSI-cursus.
