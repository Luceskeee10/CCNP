"""Generate student-facing lab workbooks from the EVE-NG topology and startup config."""
import json,re,html,math
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
variants=['Configuration','Troubleshooting','Challenge']
def diagram(folder,nodes,networks):
    positions={n.attrib['name']:(int(n.attrib['left']),int(n.attrib['top'])) for n in nodes}
    minx=min(x for x,y in positions.values())-110;miny=min(y for x,y in positions.values())-95
    maxx=max(x for x,y in positions.values())+110;maxy=max(y for x,y in positions.values())+100
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{minx} {miny} {maxx-minx} {maxy-miny}" font-family="Arial,sans-serif"><rect x="{minx}" y="{miny}" width="{maxx-minx}" height="{maxy-miny}" rx="15" fill="#f5f8fc"/>']
    pairs={}
    for endpoints in networks.values():
        (a,pa),(b,pb)=endpoints
        key=tuple(sorted((a,b)));pairs.setdefault(key,[]).append(endpoints)
    for group in pairs.values():
        for j,((a,pa),(b,pb)) in enumerate(group):
            x,y=positions[a]; X,Y=positions[b];dx=X-x;dy=Y-y;dist=math.hypot(dx,dy)
            off=(j-(len(group)-1)/2)*42; ox=-dy/dist*off;oy=dx/dist*off
            s.append(f'<path d="M{x+ox} {y+oy} L{X+ox} {Y+oy}" fill="none" stroke="#537493" stroke-width="3"/>')
            for pos,label in ((0.28,pa),(0.72,pb)):
                tx=x+dx*pos+ox;ty=y+dy*pos+oy-7
                s.append(f'<rect x="{tx-30}" y="{ty-12}" width="60" height="16" rx="3" fill="#f5f8fc"/><text x="{tx}" y="{ty}" text-anchor="middle" font-size="12" fill="#26384d">{html.escape(label)}</text>')
    for n in nodes:
        a=n.attrib; x,y=positions[a['name']]; color='#127b78' if a['template']=='viosl2' else '#1d548d' if a['type']=='qemu' else '#7255a1'
        role='SWITCH' if a['template']=='viosl2' else 'ROUTER' if a['type']=='qemu' else 'VPCS'
        s.append(f'<rect x="{x-50}" y="{y-24}" width="100" height="48" rx="8" fill="{color}"/><text x="{x}" y="{y-2}" text-anchor="middle" font-size="15" font-weight="bold" fill="white">{html.escape(a["name"])}</text><text x="{x}" y="{y+14}" text-anchor="middle" font-size="10" fill="white">{role}</text>')
    s.append('</svg>');(folder/'topology.svg').write_text(''.join(s))
def main():
    data=json.loads((ROOT/'data/eve-assignments.json').read_text())
    allfolders=sorted((ROOT/'eve-ng/ENCOR').iterdir())+sorted((ROOT/'eve-ng/ENARSI').iterdir())
    assert len(allfolders)==len(data)==37
    index=['# CCNP labcatalogus','', '| Track | Hoofdstuk | Configuration | Troubleshooting | Challenge |','|---|---|---|---|---|']
    for i,(folder,assignment) in enumerate(zip(allfolders,data),1):
        title,config,ts,challenge,commands,success=assignment
        xml=ET.parse(folder/'Configuration.unl');nodes=xml.findall('./topology/nodes/node')
        nets={n.attrib['id']:[] for n in xml.findall('./topology/networks/network')}
        for n in nodes:
            for port in n.findall('interface'):nets[port.attrib['network_id']].append((n.attrib['name'],port.attrib['name']))
        diagram(folder,nodes,nets)
        addresses={};pclist={}
        for f in sorted((folder/'configs/Configuration').glob('*.txt')):
            iface=None
            for line in f.read_text().splitlines():
                if line.startswith('interface '):iface=line.split(' ',1)[1]
                if line.startswith(' ip address '):
                    _,_,ip,mask=line.split();addresses[(f.stem,iface)]=(ip,mask)
        for f in sorted((folder/'configs/VPCS').glob('*.txt')):
            line=f.read_text().splitlines()[0];_,ip,gw=line.split();pclist[f.stem]=(ip,gw)
        # The wireless underlay wasn't included in the original configuration.
        if 17<=i<=21:
            addresses[('R1','Gi0/0.10')]=('192.168.10.1','255.255.255.0')
            addresses[('R1','Gi0/0.20')]=('192.168.20.1','255.255.255.0')
            pclist={'PC1':('192.168.10.10/24','192.168.10.1'),'PC2':('192.168.20.10/24','192.168.20.1')}
        ports=['| Link | A | B | IP A | IP B |','|---:|---|---|---|---|']
        for k,ends in nets.items():
            (a,pa),(b,pb)=ends
            def val(n,p):
                if (n,p) in addresses:return addresses[n,p][0]
                if n in pclist:return pclist[n][0].split('/')[0]
                return 'L2 / geen IP'
            ports.append(f'| {k} | {a} {pa} | {b} {pb} | {val(a,pa)} | {val(b,pb)} |')
        ips=['| Device | Interface | IPv4-adres | Mask |','|---|---|---|---|']
        for (n,p),(ip,mask) in addresses.items():ips.append(f'| {n} | {p} | {ip} | {mask} |')
        pc=['| Host | IP/prefix | Gateway |','|---|---|---|']+[f'| {n} | {ip} | {gw} |' for n,(ip,gw) in pclist.items()]
        tables='\n'.join(ports)+'\n\n### Router- en loopbackadressen\n\n'+'\n'.join(ips)+('\n\n### VPCS\n\n'+'\n'.join(pc)+'\n\nVoer per host `ip ADRES/PREFIX GATEWAY` en `save` uit.' if pclist else '\n\nGeen VPCS in deze topologie.')
        if 17<=i<=21:
            tables+='\n\n**Handmatige bekabelde voorbereiding:** op SW1 Gi0/0 trunk; VLAN 10 access op Gi0/1, VLAN 20 access op Gi0/2. Op R1 Gi0/0 no shutdown; subinterfaces .10 en .20 met encapsulation dot1Q VLAN-ID en bovenstaande IP’s. Dit is doelconfig, niet automatisch aanwezig.'
        if i==15:tables+='\n\n**HSRP doel-IP:** wijzig R1 .1 naar .2, R2 .3 op VLAN10/20; virtuele .1. De tabel toont de oorspronkelijke startconfig.'
        if i==10:
            tables+='\n\n### IPv6-doelplanning\n\n| Link | A IPv6 | B IPv6 |\n|---|---|---|\n'
            for k,ends in nets.items():
                if not any(n.startswith('PC') for n,p in ends):
                    tables+=f'| {k} | {ends[0][0]} 2001:db8:10:{k}::1/64 | {ends[1][0]} 2001:db8:10:{k}::2/64 |\n'
            tables+='\nLoopback0 R1–R5: 2001:db8:10:100::1 t/m ::5 /128.'
        preset=(folder/'FAULT-SOLUTION.md').exists()
        track=folder.parent.name;number=i if i<=29 else i-29
        links=[]
        for j,(variant,task) in enumerate(zip(variants,[config,ts,challenge]),1):
            file=f'{j:02d}-{variant.lower()}.md';links.append(f'[{variant}]({file})')
            prep='Importeer de hieronder gelinkte UNL, start de nodes en controleer de basisconfiguratie.'
            if variant=='Troubleshooting':
                prep+= ' Deze variant heeft een ingebouwde fout. Kijk pas na diagnose in FAULT-SOLUTION.md.' if preset else ' Deze variant is een begeleide oefening: bouw eerst de Configuration-opdracht en breng de genoemde fout aan in een kopie; laat indien mogelijk iemand anders de fout aanbrengen.'
            if variant=='Challenge':prep+=' Deze variant start vanaf basisconfiguratie; voltooi eerst de Configuration-eisen, tenzij de opdracht een alternatief ontwerp noemt.'
            checks='\n'.join(f'- [ ] `{x}`: noteer relevante output.' for x in commands.split(';'))
            text=f"""# {track} {number:02d}.{j} — {title} | {variant}

**Duur:** {45 if j==1 else 30 if j==2 else 60} minuten (richttijd) · **Lab:** [{variant}.unl]({variant}.unl)

## Scenario en opdracht

Je beheert een geïsoleerd enterprise-oefennetwerk. {task}

## Voorbereiding

1. {prep}
2. Controleer de imagekeuze en alle benodigde interfaces met `show ip interface brief` of `show interfaces status`.
3. Indien startup-config ontbreekt: gebruik [configs/{variant}](configs/{variant}) en sla de configuratie op. Voor VPCS gebruik de onderstaande adressen.
4. Noteer uitgangssituatie, wijzig alleen de benodigde devices en houd consoletoegang open.

## Netwerktekening

![Netwerktopologie](topology.svg)

## Interface- en IP-plan

{tables}

## Uitvoering

- [ ] Controleer de fysieke/logische links en lokale IP-connectiviteit.
- [ ] Voer de eisen uit **Scenario en opdracht** in volgorde uit; maak vóór een wijziging een kopie van je werkende config.
- [ ] Leg een voorspelling vast (route, poortrol, neighbor of policy-resultaat) en vergelijk met de uitkomst.
- [ ] Test de normale en afwijkende situatie; herstel iedere tijdelijke fout.

## Verificatie en acceptatie

{checks}

**Geslaagd wanneer:** {success}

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

[Referentieconfiguratie](configs/Solution) — bij begeleide onderwerpen is dit alleen de basisconfiguratie, niet een volledig antwoord. {'[Ingebouwde fout](FAULT-SOLUTION.md) — spoiler.' if preset else 'Geen ingebouwde fout; gebruik de scenario-eisen en acceptatiecriteria.'}

[Terug naar hoofdstuk](README.md)
"""
            (folder/file).write_text(text)
        overview=f"""# {track} {number:02d} — {title}

![Netwerktopologie](topology.svg)

## Opdrachten

| Lab | Opdrachtfiche | Startbestand |
|---|---|---|
"""+'\n'.join(f'| {j} | {l} | [{v}.unl]({v}.unl) |' for j,(l,v) in enumerate(zip(links,variants),1))+f'\n\n## IP- en interfaceplan\n\n{tables}\n\n## Evaluatie\n\n{success}\n\n[Terug naar labcatalogus](../../LABCATALOGUS.md)\n'
        (folder/'README.md').write_text(overview)
        rel=folder.relative_to(ROOT/'eve-ng').as_posix()
        index.append(f'| {track} | [{number:02d} {title}]({rel}/README.md) | [Start]({rel}/01-configuration.md) | [Start]({rel}/02-troubleshooting.md) | [Start]({rel}/03-challenge.md) |')
    (ROOT/'eve-ng/LABCATALOGUS.md').write_text('\n'.join(index)+'\n')
if __name__=='__main__':main()
