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
    index=['# CCNP Lab Catalog','', '| Track | Chapter | Configuration | Troubleshooting | Challenge |','|---|---|---|---|---|']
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
                return 'L2 / no IP'
            ports.append(f'| {k} | {a} {pa} | {b} {pb} | {val(a,pa)} | {val(b,pb)} |')
        ips=['| Device | Interface | IPv4 address | Mask |','|---|---|---|---|']
        for (n,p),(ip,mask) in addresses.items():ips.append(f'| {n} | {p} | {ip} | {mask} |')
        pc=['| Host | IP/prefix | Gateway |','|---|---|---|']+[f'| {n} | {ip} | {gw} |' for n,(ip,gw) in pclist.items()]
        tables='\n'.join(ports)+'\n\n### Router and loopback addresses\n\n'+'\n'.join(ips)+('\n\n### VPCS\n\n'+'\n'.join(pc)+'\n\nFor each host, enter `ip ADDRESS/PREFIX GATEWAY` and `save`.' if pclist else '\n\nNo VPCS in this topology.')
        if 17<=i<=21:
            tables+='\n\n**Manual wired setup:** configure SW1 Gi0/0 as a trunk; VLAN 10 access on Gi0/1 and VLAN 20 access on Gi0/2. On R1 Gi0/0 use no shutdown; configure subinterfaces .10 and .20 with encapsulation dot1Q VLAN-ID and the IP addresses above. This is the target configuration, not automatically preconfigured.'
        if i==15:tables+='\n\n**HSRP target IPs:** change R1 .1 to .2, R2 .3 on VLAN10/20; virtual .1. The table shows the original startup configuration.'
        if i==10:
            tables+='\n\n### IPv6 addressing plan\n\n| Link | A IPv6 | B IPv6 |\n|---|---|---|\n'
            for k,ends in nets.items():
                if not any(n.startswith('PC') for n,p in ends):
                    tables+=f'| {k} | {ends[0][0]} 2001:db8:10:{k}::1/64 | {ends[1][0]} 2001:db8:10:{k}::2/64 |\n'
            tables+='\nLoopback0 R1–R5: 2001:db8:10:100::1 through ::5 /128.'
        preset=(folder/'FAULT-SOLUTION.md').exists()
        track=folder.parent.name;number=i if i<=29 else i-29
        links=[]
        for j,(variant,task) in enumerate(zip(variants,[config,ts,challenge]),1):
            file=f'{j:02d}-{variant.lower()}.md';links.append(f'[{variant}]({file})')
            prep='Import the linked UNL below, start the nodes and verify the baseline configuration.'
            if variant=='Troubleshooting':
                prep+= ' This variant contains an injected fault. Do not open FAULT-SOLUTION.md until after diagnosis.' if preset else ' This variant is a guided exercise: complete the Configuration lab first and introduce the specified fault in a copy; have someone else inject the fault if possible.'
            if variant=='Challenge':prep+=' This variant starts from the baseline configuration; complete the Configuration requirements first unless the task specifies an alternative design.'
            checks='\n'.join(f'- [ ] `{x}`: record relevant output.' for x in commands.split(';'))
            text=f"""# {track} {number:02d}.{j} — {title} | {variant}

**Duration:** {45 if j==1 else 30 if j==2 else 60} minutes (suggested) · **Lab:** [{variant}.unl]({variant}.unl)

## Scenario and Task

You are managing an isolated enterprise practice network. {task}

## Preparation

1. {prep}
2. Verify the selected image and all required interfaces using `show ip interface brief` or `show interfaces status`.
3. If the startup configuration is missing, use [configs/{variant}](configs/{variant}) and save the configuration. For VPCS, use the addresses below.
4. Record the initial state, modify only the necessary devices and keep console access available.

## Network Diagram

![Network Topology](topology.svg)

## Interface and IP Addressing Plan

{tables}

## Execution

- [ ] Verify physical/logical links and local IP connectivity.
- [ ] Complete the requirements in **Scenario and Task** in order; save a copy of your working configuration before making changes.
- [ ] Record a prediction (route, port role, neighbor or policy result) and compare it with the actual outcome.
- [ ] Test normal and abnormal conditions; reverse every temporary fault.

## Verification and Acceptance

{checks}

**Pass criteria:** {success}

## Self-Assessment Deliverables

| Evidence | Completed |
|---|---|
| Image and version used | |
| Initial state / symptom | |
| Key configuration change | |
| Show command output or ping evidence before/after | |
| Root cause / design decision | |
| Self-score /10 | |

Scoring: 4 points for meeting requirements, 3 for verification evidence, 2 for analysis, 1 for recovery/documentation. Pass at 8/10.

## Solutions (review only after completion)

[Reference configuration](configs/Solution) — for guided topics, this is only the baseline configuration, not a complete solution. {'[Injected fault](FAULT-SOLUTION.md) — spoiler.' if preset else 'No injected fault; use the scenario requirements and acceptance criteria.'}

[Back to chapter](README.md)
"""
            (folder/file).write_text(text)
        overview=f"""# {track} {number:02d} — {title}

![Network Topology](topology.svg)

## Lab Tasks

| Lab | Task Workbook | Starting File |
|---|---|---|
"""+'\n'.join(f'| {j} | {l} | [{v}.unl]({v}.unl) |' for j,(l,v) in enumerate(zip(links,variants),1))+f'\n\n## IP and Interface Plan\n\n{tables}\n\n## Assessment\n\n{success}\n\n[Back to lab catalog](../../LAB-CATALOG.md)\n'
        (folder/'README.md').write_text(overview)
        rel=folder.relative_to(ROOT/'eve-ng').as_posix()
        index.append(f'| {track} | [{number:02d} {title}]({rel}/README.md) | [Start]({rel}/01-configuration.md) | [Start]({rel}/02-troubleshooting.md) | [Start]({rel}/03-challenge.md) |')
    (ROOT/'eve-ng/LAB-CATALOG.md').write_text('\n'.join(index)+'\n')
if __name__=='__main__':main()
