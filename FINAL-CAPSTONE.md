# Final ENCOR Capstone — multi-domain troubleshooting

**Tijd:** 120 minuten. Werk in twee afzonderlijke EVE-NG-labs om de zeven-nodegrens te respecteren.

## Deel A — campus (60 min)

Gebruik [Chapter 05](eve-ng/ENCOR/Chapter-05-VLAN-Trunks-and-EtherChannel-Bundles/README.md) en de IP-planning daar. Bouw RSTP root SW1 VLAN10, SW2 VLAN20 en LACP Po1. Laat je partner twee fouten introduceren (VLAN allowed-list, andere STP-root of één shutdown). Herstel de campus en documenteer welke poorten blokkeren en waarom.

## Deel B — routed core (60 min)

Gebruik [Chapter 09](eve-ng/ENCOR/Chapter-09-Advanced-OSPF/README.md) en de IP-planning daar. Bouw area 0/10, ABRs, inter-area routes, logging buffered en een IP SLA probe. Laat je partner een timer mismatch en een ontbrekende SLA schedule aanbrengen. Herstel alle routes en verificatie.

## Acceptatie

Beide delen hebben aantoonbaar werkende reachability, gedocumenteerde root causes, minimale fixes, bewijs vóór/na en rollback. Score per deel: 25 eisen, 15 verificatie, 10 analyse; totaal minimaal 80/100.
