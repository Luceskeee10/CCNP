#!/usr/bin/env python3
"""Generate Academy 2.0 labs using deterministic, isolated topologies and CLI overlays.
Offline validation only; runtime feature availability depends on the exact licensed image.
"""
from pathlib import Path
import base64, copy, csv, hashlib, ipaddress, json, re, uuid, zipfile
import xml.etree.ElementTree as X
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'academy-v2'
NS=uuid.UUID('aa37207f-c7bd-4e18-97c2-3556ed044970')
def uid(s): return str(uuid.uuid5(NS,s))
def stmt(*x):return list(x)
def sub(iface,*cmd): return ['interface '+iface,*[' '+x for x in cmd],'exit']
def mode(name,*cmd):return [name,*[' '+x for x in cmd],'exit']
def devif(n,p): return 'eth0' if n.startswith('PC') else (f'GigabitEthernet{p+1}' if n.startswith('XE') else f'GigabitEthernet{p//4}/{p%4}')
def graph(kind):
    if kind=='switch':
        return ['SW1','SW2','SW3','PC1','PC2'],[('SW1',0,'SW2',0),('SW1',1,'SW2',1),('SW1',2,'SW3',0),('SW2',2,'SW3',1),('SW1',3,'PC1',0),('SW3',2,'PC2',0)]
    if kind=='lan':
        return ['R1','R2','SW1','PC1','PC2'],[('R1',0,'SW1',0),('R2',0,'SW1',1),('SW1',2,'PC1',0),('SW1',3,'PC2',0),('R1',1,'R2',1)]
    if kind=='xe':
        return ['XE1','XE2'],[('XE1',0,'XE2',0)]
    if kind=='hub':
        return ['R1','R2','R3','R4'],[('R1',0,'R2',0),('R2',1,'R3',0),('R2',2,'R4',0)]
    if kind=='line':
        return ['R1','R2','R3','R4','PC1'],[('R1',0,'R2',0),('R2',1,'R3',0),('R3',1,'R4',0),('R1',1,'PC1',0)]
    return ['R1','R2','R3','R4','PC1'],[('R1',0,'R2',0),('R1',1,'R3',0),('R2',1,'R4',0),('R3',1,'R4',1),('R1',2,'PC1',0)]
def baseline(kind,octet):
    nodes,links=graph(kind);cfg={n:['hostname '+n,'no ip domain-lookup'] for n in nodes if not n.startswith('PC')};ips={};pc={};rows=[]
    for k,(a,p,b,q) in enumerate(links,1):
        if kind=='switch' or kind=='lan' and k<5:
            for n,port,peer in [(a,p,b),(b,q,a)]:
                if n.startswith('SW'):
                    cfg[n]+=sub(devif(n,port),*(['switchport mode access','switchport access vlan 10','spanning-tree portfast'] if peer.startswith('PC') or kind=='lan' else ['switchport trunk encapsulation dot1q','switchport mode trunk']),'no shutdown')
                elif n.startswith('PC'):
                    address=f'192.168.{octet}.{10+int(n[-1])}';pc[n]=(address,'24',f'192.168.{octet}.254' if kind=='lan' else '')
                    ips[n,port]=address+'/24'
                else:
                    address=f'192.168.{octet}.{int(n[-1])}';cfg[n]+=sub(devif(n,port),f'ip address {address} 255.255.255.0','no shutdown');ips[n,port]=address+'/24'
        else:
            for n,port,host,peerhost in [(a,p,1,2),(b,q,2,1)]:
                addr=f'10.{octet}.{k}.{host}';ips[n,port]=addr+'/30'
                if n.startswith('PC'):pc[n]=(addr,'30',f'10.{octet}.{k}.{peerhost}')
                else:cfg[n]+=sub(devif(n,port),f'ip address {addr} 255.255.255.252','no shutdown')
        rows.append((a,p,b,q))
    for n in cfg:
        if n.startswith('SW'):cfg[n]=cfg[n][:2]+['vtp mode transparent','vlan 10','vlan 20','vlan 30','exit']+cfg[n][2:]
        else:cfg[n]+=sub('Loopback0',f'ip address 172.16.{octet}.{int(n[-1])} 255.255.255.255')
    return nodes,links,cfg,ips,pc
def add(cfg,n,*lines):cfg[n]+=list(lines)
def ospf(cfg,o,area=0):
    for n in cfg:
        if not n.startswith('SW'): add(cfg,n,*mode('router ospf 1',f'router-id {int(n[-1])}.{int(n[-1])}.{int(n[-1])}.{int(n[-1])}',f'network 10.{o}.0.0 0.0.255.255 area {area}',f'network 172.16.{o}.0 0.0.0.255 area {area}', 'passive-interface Loopback0'))
def eigrp(cfg,o):
    for n in cfg:
        if n.startswith('R'):add(cfg,n,*mode('router eigrp 100',f'network 10.{o}.0.0 0.0.255.255',f'network 172.16.{o}.0 0.0.0.255','passive-interface Loopback0','no auto-summary'))
def bgp(cfg,links,ips,o,ibgp=False):
    for n in cfg:
        if not n.startswith('R'):continue
        asn=65000 if ibgp else 65000+int(n[-1])
        commands=[f'network 172.16.{o}.{n[-1]} mask 255.255.255.255']
        if ibgp:
            for peer in cfg:
                if peer!=n and peer.startswith('R'):commands.extend([f'neighbor 172.16.{o}.{peer[-1]} remote-as 65000',f'neighbor 172.16.{o}.{peer[-1]} update-source Loopback0'])
        else:
            for a,p,b,q in links:
                if a==n and b.startswith('R'):commands.append(f'neighbor {ips[b,q].split("/")[0]} remote-as {65000+int(b[-1])}')
                if b==n and a.startswith('R'):commands.append(f'neighbor {ips[a,p].split("/")[0]} remote-as {65000+int(a[-1])}')
        add(cfg,n,*mode(f'router bgp {asn}',*commands))
# Scenario constructor: solution overlays and fault overlays are intentionally distinct.
# All commands are original lab examples. Empty fault means a guided interpretation task.
def scenario(module,slug,blueprint,kind,task,check,build,fault=None,feature=''):
    return dict(module=module,slug=slug,blueprint=blueprint,kind=kind,task=task,check=check,build=build,fault=fault,feature=feature)
S=[]
def put(*args,**kw):S.append(scenario(*args,**kw))
def overlay(n,*lines):return lambda c,o,l,i:add(c,n,*lines)
def swall(c,o,l,i):
    for n in c:add(c,n,'spanning-tree mode rapid-pvst')
def stp(c,o,l,i):swall(c,o,l,i);add(c,'SW1','spanning-tree vlan 10 priority 4096');add(c,'SW2','spanning-tree vlan 20 priority 4096')
def lacp(c,o,l,i):
    stp(c,o,l,i)
    for n in ['SW1','SW2']:add(c,n,*sub('range Gi0/0 - 1','channel-group 1 mode active'),*sub('Port-channel1','switchport mode trunk','switchport trunk allowed vlan 10,20,30'))
def f(n,*lines):return overlay(n,*lines)
def proto(p,extra=None):
    def go(c,o,l,i):
        p(c,o) if p in (ospf,eigrp) else p(c,o,l,i)
        if extra:extra(c,o,l,i)
    return go
def eb(c,o,l,i):bgp(c,l,i,o)
def ib(c,o,l,i):
    ospf(c,o);bgp(c,l,i,o,True)
    add(c,'R4',*sub('Loopback10','ip address 198.51.100.4 255.255.255.255'),*mode('router bgp 65000','network 198.51.100.4 mask 255.255.255.255'))
def ospextra(n,*commands):return proto(ospf,overlay(n,*commands))
def eigextra(n,*commands):return proto(eigrp,overlay(n,*commands))
def bgextra(n,*commands):return proto(eb,overlay(n,*commands))
# Switching: 10 separate topics, two modes per topic.
put('Layer2','rstp-root','ENCOR 3.1.c','switch','Make SW1 root for VLAN 10 and SW2 root for VLAN 20. Verify alternate ports.','show spanning-tree root;show spanning-tree vlan 10',stp,f('SW3','spanning-tree vlan 10 priority 0'))
put('Layer2','portfast-bpduguard','ENCOR 3.1.c','switch','Protect SW1 Gi0/3 and SW3 Gi0/2 host ports with PortFast and BPDU Guard. Keep trunk ports unprotected.','show spanning-tree interface Gi0/3 detail;show running-config interface Gi0/3',lambda c,o,l,i:(stp(c,o,l,i),add(c,'SW1',*sub('Gi0/3','spanning-tree portfast','spanning-tree bpduguard enable')),add(c,'SW3',*sub('Gi0/2','spanning-tree portfast','spanning-tree bpduguard enable'))),f('SW1',*sub('Gi0/3','spanning-tree bpduguard disable')))
put('Layer2','root-guard','ENCOR 3.1.c','switch','Make SW1 the VLAN 10 root and apply root guard on its downstream Gi0/2. Verify the guard setting.','show spanning-tree inconsistentports;show running-config interface Gi0/2',lambda c,o,l,i:(stp(c,o,l,i),add(c,'SW1',*sub('Gi0/2','spanning-tree guard root'))),f('SW1',*sub('Gi0/2','spanning-tree guard none')))
def mst(c,o,l,i):
    for n in c:add(c,n,'spanning-tree mode mst',*mode('spanning-tree mst configuration','name ACADEMY','revision 1','instance 1 vlan 10,20','instance 2 vlan 30'))
    add(c,'SW1','spanning-tree mst 1 priority 4096');add(c,'SW2','spanning-tree mst 2 priority 4096')
put('Layer2','mst-region','ENCOR 3.1.c','switch','Create region ACADEMY revision 1. Map VLAN 10/20 to MSTI 1 and VLAN 30 to MSTI 2. SW1 and SW2 are roots respectively.','show spanning-tree mst configuration;show spanning-tree mst',mst,f('SW3',*mode('spanning-tree mst configuration','revision 2')))
put('Layer2','lacp-active','ENCOR 3.1.b','switch','Bundle both SW1–SW2 links in LACP Po1. Permit VLANs 10,20,30.','show etherchannel summary;show lacp neighbor;show interfaces trunk',lacp,f('SW2',*sub('Port-channel1','switchport trunk allowed vlan 20,30')))
def channel(c,o,l,i,protocol):
    stp(c,o,l,i)
    for n in ['SW1','SW2']:add(c,n,*sub('range Gi0/0 - 1',f'channel-group 1 mode {protocol}'),*sub('Port-channel1','switchport mode trunk'))
put('Layer2','pagp','ENCOR 3.1.b','switch','Configure PAgP desirable on SW1 and SW2 to form Po1; verify both member links.','show etherchannel summary;show pagp neighbor',lambda c,o,l,i:channel(c,o,l,i,'desirable'),f('SW2',*sub('Gi0/1','shutdown')))
put('Layer2','static-channel','ENCOR 3.1.b','switch','Build a static EtherChannel on both SW1 and SW2. Verify both links are bundled and shut one member temporarily.','show etherchannel summary;show interfaces port-channel 1',lambda c,o,l,i:channel(c,o,l,i,'on'),f('SW1',*sub('Gi0/0','shutdown')))
put('Layer2','trunk-allowed','ENCOR 3.1.a','switch','Ensure all inter-switch trunks permit VLANs 10,20,30; PC1 and PC2 must reach each other in VLAN10.','show interfaces trunk;show vlan brief',lambda c,o,l,i:(stp(c,o,l,i),*[add(c,n,*sub(devif(n,p),'switchport trunk allowed vlan 10,20,30')) for n,p,b,q in l if n.startswith('SW') and b.startswith('SW')],*[add(c,b,*sub(devif(b,q),'switchport trunk allowed vlan 10,20,30')) for n,p,b,q in l if n.startswith('SW') and b.startswith('SW')]),f('SW3',*sub('range Gi0/0 - 1','switchport trunk allowed vlan 20,30')))
put('Layer2','native-vlan','ENCOR 3.1.a','switch','Set native VLAN 30 consistently on SW1 Gi0/2 and SW3 Gi0/0; leave other trunks unchanged.','show interfaces trunk;show interfaces Gi0/2 switchport',lambda c,o,l,i:(stp(c,o,l,i),add(c,'SW1',*sub('Gi0/2','switchport trunk native vlan 30')),add(c,'SW3',*sub('Gi0/0','switchport trunk native vlan 30'))),f('SW3',*sub('Gi0/0','switchport trunk native vlan 20')))
put('Layer2','dtp','ENCOR 3.1.a','switch','Use dynamic desirable on SW1 Gi0/2 and dynamic auto on SW3 Gi0/0. Verify operational trunking.','show interfaces Gi0/2 switchport;show interfaces trunk',lambda c,o,l,i:(stp(c,o,l,i),add(c,'SW1',*sub('Gi0/2','switchport mode dynamic desirable')),add(c,'SW3',*sub('Gi0/0','switchport mode dynamic auto'))),f('SW1',*sub('Gi0/2','switchport mode dynamic auto')))
# OSPF: fundamental and failure patterns on diamond / line.
put('OSPF','single-area','ENCOR 3.2.b; ENARSI 1.10','diamond','Configure process 1, unique router IDs, area 0; all loopbacks reachable.','show ip ospf neighbor;show ip route ospf',proto(ospf),f('R2',*sub('Gi0/0','ip ospf hello-interval 30')))
put('OSPF','passive-interface','ENCOR 3.2.b','diamond','Make R1 PC-facing Gi0/2 passive while transit links form neighbors.','show ip protocols;show ip ospf neighbor',osp_extra:=ospextra('R1',*mode('router ospf 1','passive-interface Gi0/2')),f('R1',*mode('router ospf 1','passive-interface Gi0/0')))
put('OSPF','cost','ENCOR 3.2.b; ENARSI 1.10.d','diamond','Set R1 Gi0/0 cost 5 and Gi0/1 cost 200. Prefer R2 to R4 loopback.','show ip ospf interface;show ip route ospf',ospextra('R1',*sub('Gi0/0','ip ospf cost 5'),*sub('Gi0/1','ip ospf cost 200')),f('R1',*sub('Gi0/0','ip ospf cost 300')))
def p2p(c,o,l,i):
    ospf(c,o)
    for n in ('R1','R2'):add(c,n,*sub('Gi0/0','ip ospf network point-to-point'))
put('OSPF','point-to-point','ENCOR 3.2.b; ENARSI 1.10.c','diamond','Configure both ends of R1–R2 as point-to-point and verify no DR/BDR election on that link.','show ip ospf interface Gi0/0;show ip ospf neighbor',p2p,f('R2',*sub('Gi0/0','ip ospf network broadcast')))
def multi(c,o,l,i,stub=False,nssa=False):
    ospf(c,o)
    for n,p in [('R3',1),('R4',0)]:add(c,n,*sub(devif(n,p),'ip ospf 1 area 10'))
    add(c,'R4',*sub('Loopback0','ip ospf 1 area 10'))
    if stub or nssa:
        for n in ('R3','R4'):add(c,n,*mode('router ospf 1','area 10 '+('nssa' if nssa else 'stub')))
put('OSPF','multi-area','ENCOR 3.2.b; ENARSI 1.10.c','line','Area 10 must contain R3–R4 and R4 loopback. R3 is the ABR; remaining links are area 0.','show ip ospf;show ip route ospf;show ip ospf database',multi,f('R4',*sub('Gi0/0','ip ospf 1 area 20')))
put('OSPF','stub-area','ENARSI 1.10.c','line','Build area 10 as a stub area on R3 and R4; verify inter-area routes and default route.','show ip ospf;show ip route ospf',lambda c,o,l,i:multi(c,o,l,i,True),f('R4',*mode('router ospf 1','no area 10 stub')))
put('OSPF','nssa','ENARSI 1.10.c','line','Build area 10 as NSSA on R3/R4. On R4 create static Null0 route 198.51.100.4/32 and redistribute static subnets; inspect Type 7 and Type 5 LSAs.','show ip ospf database nssa-external;show ip ospf database external',lambda c,o,l,i:(multi(c,o,l,i,nssa=True),add(c,'R4','ip route 198.51.100.4 255.255.255.255 Null0',*mode('router ospf 1','redistribute static subnets'))),f('R4',*mode('router ospf 1','no redistribute static subnets')))
def ospauth(c,o,l,i):
    ospf(c,o)
    for n in ['R1','R2']:add(c,n,*sub('Gi0/0','ip ospf authentication message-digest','ip ospf message-digest-key 1 md5 LAB-ONLY'))
put('OSPF','authentication','ENARSI 1.10.b','diamond','Configure matching OSPF MD5 key ID 1, lab-only key LAB-ONLY on R1–R2.','show ip ospf neighbor;show ip ospf interface Gi0/0',ospauth,f('R2',*sub('Gi0/0','ip ospf message-digest-key 1 md5 WRONG-LAB')))
put('OSPF','mtu','ENARSI 1.10.b','diamond','Ensure matching IP MTU on R1–R2 and adjacency FULL.','show ip ospf neighbor;show ip interface Gi0/0',lambda c,o,l,i:(ospf(c,o),add(c,'R1',*sub('Gi0/0','ip mtu 1400')),add(c,'R2',*sub('Gi0/0','ip mtu 1400'))),f('R2',*sub('Gi0/0','ip mtu 1300')),feature='Set matching MTU on both ends if the image negotiates physical MTU differently.')
def osp6(c,o,l,i):
    for n in c:
        add(c,n,'ipv6 unicast-routing',*mode('ipv6 router ospf 10',f'router-id {n[-1]}.{n[-1]}.{n[-1]}.{n[-1]}'),*sub('Loopback0',f'ipv6 address 2001:db8:{o}:100::{n[-1]}/128','ipv6 ospf 10 area 0'))
    for k,(a,p,b,q) in enumerate(l,1):
        if b.startswith('PC'):continue
        for n,j,h in [(a,p,1),(b,q,2)]:add(c,n,*sub(devif(n,j),f'ipv6 address 2001:db8:{o}:{k}::{h}/64','ipv6 ospf 10 area 0'))
put('OSPF','ospfv3','ENCOR 3.2.b; ENARSI 1.10.a','diamond','Configure OSPFv3 area 0, IPv6 loopbacks and transit prefixes using the solution address plan. Verify IPv6 reachability.','show ipv6 ospf neighbor;show ipv6 route ospf',osp6,f('R2',*sub('Gi0/0','no ipv6 ospf 10 area 0')))
put('OSPF','summarization','ENCOR 3.2.b; ENARSI 1.5','line','Create area 10 on R3–R4, add two area-10 loopbacks on R4 in 198.51.100.0/25 and .128/25, summarize /24 at R3.','show ip route ospf;show ip ospf database summary',lambda c,o,l,i:(multi(c,o,l,i),add(c,'R4',*sub('Loopback10','ip address 198.51.100.1 255.255.255.128','ip ospf 1 area 10','ip ospf network point-to-point'),*sub('Loopback11','ip address 198.51.100.129 255.255.255.128','ip ospf 1 area 10','ip ospf network point-to-point')),add(c,'R3',*mode('router ospf 1','area 10 range 198.51.100.0 255.255.255.0'))),f('R3',*mode('router ospf 1','no area 10 range 198.51.100.0 255.255.255.0')))
put('OSPF','router-id','ENCOR 3.2.b; ENARSI 1.10.b','diamond','Ensure distinct OSPF router IDs 1.1.1.1 through 4.4.4.4; verify LSDB and adjacency.','show ip ospf;show ip ospf neighbor',proto(ospf),f('R2',*mode('router ospf 1','router-id 1.1.1.1')))
# EIGRP
put('EIGRP','classic-neighbors','ENCOR 3.2.a; ENARSI 1.9','diamond','Configure EIGRP AS 100 and advertise all point-to-point links and loopbacks.','show ip eigrp neighbors;show ip route eigrp',proto(eigrp),f('R2',*mode('router eigrp 100','passive-interface Gi0/0')))
put('EIGRP','stub','ENARSI 1.9.d','line','Configure R4 as an EIGRP stub advertising connected and summary routes.','show ip eigrp neighbors detail;show ip protocols',eigextra('R4',*mode('router eigrp 100','eigrp stub connected summary')),f('R4',*mode('router eigrp 100','no eigrp stub')))
put('EIGRP','metrics','ENARSI 1.9.f','diamond','Change R1 Gi0/0 delay to 1000 and compare feasible distances and successor.','show ip eigrp topology;show interfaces Gi0/0',eigextra('R1',*sub('Gi0/0','delay 1000')),f('R1',*sub('Gi0/0','delay 100')))
put('EIGRP','variance','ENARSI 1.9.e','diamond','Set variance 2 and maximum-paths 4 on R1. Explain feasibility condition before claiming unequal-cost load sharing.','show ip protocols;show ip eigrp topology;show ip route',eigextra('R1',*mode('router eigrp 100','variance 2','maximum-paths 4')),f('R1',*mode('router eigrp 100','variance 1')))
put('EIGRP','k-values','ENARSI 1.9.b','diamond','Keep default matching K-values on all routers and stable adjacencies.','show ip protocols;show ip eigrp neighbors',proto(eigrp),f('R2',*mode('router eigrp 100','metric weights 0 1 1 1 0 0')))
def eauth(c,o,l,i):
    eigrp(c,o)
    for n in ['R1','R2']:add(c,n,'key chain LAB',' key 1','  key-string LAB-ONLY',' exit','exit',*sub('Gi0/0','ip authentication mode eigrp 100 md5','ip authentication key-chain eigrp 100 LAB'))
put('EIGRP','authentication','ENARSI 1.9.b','diamond','Enable EIGRP MD5 authentication on R1–R2 using key chain LAB, key ID 1 and lab-only key LAB-ONLY.','show key chain;show ip eigrp neighbors',eauth,f('R2','key chain LAB',' key 1','  key-string WRONG-LAB',' exit','exit'))
def enamed(c,o,l,i):
    for n in c:add(c,n,'router eigrp ACADEMY',' address-family ipv4 unicast autonomous-system 100',f'  network 10.{o}.0.0 0.0.255.255',f'  network 172.16.{o}.0 0.0.0.255',' exit-address-family','exit')
put('EIGRP','named-mode','ENARSI 1.9','diamond','Deploy named EIGRP instance ACADEMY, IPv4 AS100, all transit links and loopbacks.','show eigrp address-family ipv4 neighbors;show ip route eigrp',enamed,f('R2','router eigrp ACADEMY',' address-family ipv4 unicast autonomous-system 100','  af-interface Gi0/0','   passive-interface','  exit-af-interface',' exit-address-family','exit'),feature='Named mode syntax varies by IOS release; use IOS-XE if necessary.')
def esummary(c,o,l,i):
    eigrp(c,o);add(c,'R4',*sub('Loopback10','ip address 198.51.100.1 255.255.255.128'),*sub('Loopback11','ip address 198.51.100.129 255.255.255.128'),*mode('router eigrp 100','network 198.51.100.0 0.0.0.255'),*sub('Gi0/0','ip summary-address eigrp 100 198.51.100.0 255.255.255.0'))
put('EIGRP','summary','ENARSI 1.5; 1.9','line','Advertise two R4 /25 loopbacks and summarize as 198.51.100.0/24 toward R3.','show ip route eigrp;show ip eigrp topology',esummary,f('R4',*sub('Gi0/0','no ip summary-address eigrp 100 198.51.100.0 255.255.255.0')))
def e6(c,o,l,i):
    for n in c:add(c,n,'ipv6 unicast-routing',*mode('ipv6 router eigrp 100',f'eigrp router-id {n[-1]}.{n[-1]}.{n[-1]}.{n[-1]}','no shutdown'),*sub('Loopback0',f'ipv6 address 2001:db8:{o}:100::{n[-1]}/128','ipv6 eigrp 100'))
    for k,(a,p,b,q) in enumerate(l,1):
        if b.startswith('PC'):continue
        for n,j,h in [(a,p,1),(b,q,2)]:add(c,n,*sub(devif(n,j),f'ipv6 address 2001:db8:{o}:{k}::{h}/64','ipv6 eigrp 100'))
put('EIGRP','ipv6','ENARSI 1.9.a','diamond','Enable EIGRP for IPv6 AS100 on all router links and loopbacks.','show ipv6 eigrp neighbors;show ipv6 route eigrp',e6,f('R2',*sub('Gi0/0','no ipv6 eigrp 100')))
put('EIGRP','successor-failover','ENARSI 1.9.c','diamond','Identify successor and any feasible successor for R4 loopback; shut R1 Gi0/0 and measure convergence. Restore link.','show ip eigrp topology;show ip route eigrp',proto(eigrp),f('R1',*sub('Gi0/0','shutdown')))
# eBGP / iBGP policy cases
def bgneighbor(c,o,l,i,n='R1',peer='R2',*cmd):
    ip=next(i[b,q].split('/')[0] for a,p,b,q in l if a==n and b==peer)
    add(c,n,*mode(f'router bgp {65000+int(n[-1])}',*[x.format(ip=ip) for x in cmd]))
put('BGP','ebgp','ENCOR 3.2.c; ENARSI 1.11','diamond','Establish eBGP on each router link (AS65001–65004); advertise local /32s. Verify sourced loopback pings.','show ip bgp summary;show ip bgp',eb,lambda c,o,l,i:bgneighbor(c,o,l,i,'R1','R2','no neighbor {ip}','neighbor {ip} remote-as 64999'))
put('BGP','ibgp','ENARSI 1.11.b','diamond','Use OSPF for underlay plus full-mesh iBGP AS65000 sourced from Loopback0. Advertise R4 Loopback10 198.51.100.4/32 exclusively in BGP.','show ip bgp summary;show ip route',ib,lambda c,o,l,i:add(c,'R1',*mode('router bgp 65000',f'no neighbor 172.16.{o}.2 update-source Loopback0')))
def rr(c,o,l,i):
    ospf(c,o)
    for n in c:
        cmd=[]
        peers=[p for p in c if p!=n and (p=='R1' or n=='R1')]
        for p in peers:
            ip=f'172.16.{o}.{p[-1]}';cmd +=[f'neighbor {ip} remote-as 65000',f'neighbor {ip} update-source Loopback0']
            if n=='R1':cmd.append(f'neighbor {ip} route-reflector-client')
        if n=='R4':add(c,n,*sub('Loopback10','ip address 198.51.100.4 255.255.255.255'));cmd.append('network 198.51.100.4 mask 255.255.255.255')
        add(c,n,*mode('router bgp 65000',*cmd))
put('BGP','route-reflector','ENARSI 1.11.d','diamond','Make R1 route reflector, R2–R4 clients. Advertise R4 Loopback10 198.51.100.4/32 only through BGP.','show ip bgp summary;show ip bgp 198.51.100.4',rr,lambda c,o,l,i:[add(c,'R1',*mode('router bgp 65000',f'no neighbor 172.16.{o}.{n} route-reflector-client')) for n in (2,3,4)])
def policy(c,o,l,i,kind):
    eb(c,o,l,i);ip=i['R2',0].split('/')[0]
    commands={'localpref':['set local-preference 200'],'weight':['set weight 500'],'med':['set metric 50'],'prepend':['set as-path prepend 65001 65001'],'community':['set community 65001:10 additive'],'filter':['match ip address prefix-list LAB']}[kind]
    if kind=='filter':add(c,'R1',f'ip prefix-list LAB seq 5 permit 172.16.{o}.4/32');add(c,'R1',*mode('route-map POLICY permit 10',*commands))
    else:add(c,'R1',*mode('route-map POLICY permit 10',*commands))
    direction='out' if kind in ('med','prepend','community') else 'in'
    add(c,'R1',*mode('router bgp 65001',f'neighbor {ip} route-map POLICY {direction}',*([f'neighbor {ip} send-community'] if kind=='community' else [])))
def policyfault(c,o,l,i,kind):
    ip=i['R2',0].split('/')[0];direction='out' if kind in ('med','prepend','community') else 'in'
    add(c,'R1',*mode('router bgp 65001',f'no neighbor {ip} route-map POLICY {direction}'))
for k,task in [('localpref','Set inbound local preference 200 from R2 on R1; verify preference over R3.'),('weight','Set weight 500 inbound from R2; verify local path preference.'),('med','Set outbound MED 50 from R1 toward R2; inspect received attribute (different neighboring AS paths are not generally compared by MED).'),('prepend','Prepend AS65001 twice outbound from R1 toward R2; inspect AS_PATH.'),('community','Attach community 65001:10 to advertisements toward R2 and send communities.'),('filter','Allow only R4 loopback /32 inbound from R2; inspect filtered prefixes.')]:
    put('BGP',k,'ENARSI 1.11.c/e','diamond',task,'show ip bgp;show route-map;show ip bgp summary',lambda c,o,l,i,k=k:policy(c,o,l,i,k),lambda c,o,l,i,k=k:policyfault(c,o,l,i,k))
def bauth(c,o,l,i):
    eb(c,o,l,i)
    for n,peer,p in [('R1','R2',0),('R2','R1',0)]:add(c,n,*mode(f'router bgp {65000+int(n[-1])}',f'neighbor {i[peer,p].split("/")[0]} password LAB-ONLY'))
put('BGP','authentication','ENARSI 1.11.b','diamond','Configure matching lab-only BGP password on R1–R2.','show ip bgp summary;show ip bgp neighbors',bauth,lambda c,o,l,i:add(c,'R1',*mode('router bgp 65001',f'neighbor {i["R2",0].split("/")[0]} password WRONG-LAB')))
def multihop(c,o,l,i):
    ospf(c,o)
    for n,peer in [('R1','R4'),('R4','R1')]:
        ip=f'172.16.{o}.{peer[-1]}';add(c,n,*mode(f'router bgp {65000+int(n[-1])}',f'neighbor {ip} remote-as {65000+int(peer[-1])}',f'neighbor {ip} update-source Loopback0',f'neighbor {ip} ebgp-multihop 4'))
put('BGP','ebgp-multihop','ENARSI 1.11.b','diamond','Establish multihop eBGP between R1 and R4 loopbacks over the OSPF underlay.','show ip bgp summary;show ip bgp neighbors',multihop,lambda c,o,l,i:add(c,'R1',*mode('router bgp 65001',f'no neighbor 172.16.{o}.4 ebgp-multihop')))
put('BGP','timers','ENARSI 1.11.b','diamond','Configure BGP keepalive 10 and hold 30 on R1/R2 neighbor; inspect negotiated timers.','show ip bgp neighbors;show ip bgp summary',lambda c,o,l,i:(eb(c,o,l,i),bgneighbor(c,o,l,i,'R1','R2','neighbor {ip} timers 10 30')),lambda c,o,l,i:bgneighbor(c,o,l,i,'R1','R2','neighbor {ip} shutdown'))
# Redistribution and path control: distinct domains for line R1-R2-R3-R4.
def redistribute(c,o,l,i,direction='both',tag=False):
    for n in ('R1','R2'):add(c,n,*mode('router eigrp 100',f'network 10.{o}.1.0 0.0.0.3',f'network 172.16.{o}.{n[-1]} 0.0.0.0','no auto-summary',*([f'network 10.{o}.4.0 0.0.0.3'] if n=='R1' else [])))
    for n in ('R2','R3','R4'):
        add(c,n,*mode('router ospf 1',f'router-id {n[-1]}.{n[-1]}.{n[-1]}.{n[-1]}',f'network 10.{o}.2.0 0.0.0.3',f'network 10.{o}.3.0 0.0.0.3',f'network 172.16.{o}.{n[-1]} 0.0.0.0'))
    if tag:
        add(c,'R2',*mode('route-map O2E deny 10','match tag 100'),*mode('route-map O2E permit 20','set tag 200'),*mode('route-map E2O deny 10','match tag 200'),*mode('route-map E2O permit 20','set tag 100'))
    if direction in ('both','o2e'):add(c,'R2',*mode('router eigrp 100','redistribute ospf 1 metric 10000 100 255 1 1500'+(' route-map O2E' if tag else '')))
    if direction in ('both','e2o'):add(c,'R2',*mode('router ospf 1','redistribute eigrp 100 subnets'+(' route-map E2O' if tag else '')))
put('Redistribution','mutual','ENARSI 1.4','line','Use EIGRP on R1–R2 and OSPF on R2–R3–R4. R2 redistributes both directions. Verify external route codes and sourced loopback pings.','show ip route;show ip protocols;show ip eigrp topology',redistribute,f('R2',*mode('router eigrp 100','no redistribute ospf 1')))
put('Redistribution','tags','ENARSI 1.2/1.3/1.4','line','Use distinct EIGRP and OSPF domains with R2 as border. Tag redistributed routes 100/200 and deny returning tags. Explain why a second border would require consistent tagging.','show route-map;show ip route;show ip protocols',lambda c,o,l,i:redistribute(c,o,l,i,tag=True),f('R2',*mode('route-map O2E permit 20','set tag 100')))
put('Redistribution','seed-metric','ENARSI 1.4','line','Redistribute OSPF to EIGRP on R2 with explicit seed metric; verify EIGRP external routes on R1.','show ip eigrp topology;show ip protocols',lambda c,o,l,i:redistribute(c,o,l,i,'o2e'),f('R2',*mode('router eigrp 100','no redistribute ospf 1','redistribute ospf 1')))
def staticred(c,o,l,i):
    ospf(c,o);add(c,'R4','ip route 198.51.100.4 255.255.255.255 Null0',*mode('router ospf 1','redistribute static subnets'))
put('Redistribution','static-ospf','ENARSI 1.4','line','Redistribute R4 static Null0 /32 into OSPF. Verify Type 5 external LSA, not destination ping to Null0.','show ip ospf database external;show ip route ospf',staticred,f('R4',*mode('router ospf 1','no redistribute static subnets')))
def floating(c,o,l,i):
    ospf(c,o);target=f'172.16.{o}.4';add(c,'R1',f'ip route {target} 255.255.255.255 {i["R2",0].split("/")[0]} 200')
put('Redistribution','administrative-distance','ENARSI 1.1','diamond','Configure floating static route to R4 loopback with AD200, retain OSPF AD110. Inspect route source.','show ip route;show ip protocols',floating,lambda c,o,l,i:add(c,'R1',f'no ip route 172.16.{o}.4 255.255.255.255 {i["R2",0].split("/")[0]} 200',f'ip route 172.16.{o}.4 255.255.255.255 {i["R2",0].split("/")[0]} 1'))
def pbr(c,o,l,i):
    ospf(c,o);add(c,'R1',f'access-list 10 permit 10.{o}.5.0 0.0.0.3',*mode('route-map PBR permit 10','match ip address 10',f'set ip next-hop {i["R3",0].split("/")[0]}'),*sub('Gi0/2','ip policy route-map PBR'))
put('Redistribution','pbr','ENCOR 3.2.d; ENARSI 1.6','diamond','Route PC1 traffic through R3 with PBR on R1 Gi0/2; retain normal routing for other traffic.','show ip policy;show route-map;show access-lists',pbr,f('R1',*sub('Gi0/2','no ip policy route-map PBR')))
def prefix(c,o,l,i):
    redistribute(c,o,l,i);add(c,'R2',f'ip prefix-list EXPORT seq 10 permit 172.16.{o}.1/32',*mode('route-map ONLY-R1 permit 10','match ip address prefix-list EXPORT'),*mode('router ospf 1','redistribute eigrp 100 subnets route-map ONLY-R1'))
put('Redistribution','filter','ENARSI 1.2/1.4','line','Filter EIGRP-to-OSPF redistribution: only R1 loopback should be exported; check external LSA.','show ip prefix-list;show route-map;show ip ospf database external',prefix,f('R2','no ip prefix-list EXPORT seq 10','ip prefix-list EXPORT seq 10 deny 0.0.0.0/0 le 32'))
# VPN
def gre(c,o,l,i):
    ospf(c,o)
    for n,peer,h in [('R1','R4',1),('R4','R1',2)]:add(c,n,*sub('Tunnel0',f'ip address 192.0.2.{h} 255.255.255.252','tunnel source Loopback0',f'tunnel destination 172.16.{o}.{peer[-1]}'))
put('VPN','gre','ENCOR 2.2.b; ENARSI 2.3.a','diamond','Build GRE R1–R4 with tunnel IPs 192.0.2.1/30 and .2/30 over loopback underlay.','show interface Tunnel0;show ip route',gre,f('R1',*sub('Tunnel0','tunnel destination 192.0.2.99')))
def grepath(c,o,l,i):
    gre(c,o,l,i)
    for n,h,peer in [('R1',1,2),('R4',4,1)]:add(c,n,*sub('Loopback10',f'ip address 198.51.100.{h} 255.255.255.255'),f'ip route 198.51.100.{4 if h==1 else 1} 255.255.255.255 192.0.2.{peer}')
put('VPN','gre-overlay','ENCOR 2.2.b','diamond','Route R1/R4 Loopback10 (198.51.100.1/.4) through GRE; keep tunnel destination underlay routes out of tunnel.','show ip route;show interface Tunnel0',grepath,f('R1','no ip route 198.51.100.4 255.255.255.255 192.0.2.2'))
def vrf(c,o,l,i):
    for n in ('R1','R2'):
        add(c,n,*mode('ip vrf BLUE','rd 65000:10'),*mode('ip vrf RED','rd 65000:20'),*sub('Loopback10','ip vrf forwarding BLUE','ip address 192.0.2.1 255.255.255.255'),*sub('Loopback20','ip vrf forwarding RED','ip address 192.0.2.1 255.255.255.255'),*sub('Gi0/0','ip vrf forwarding BLUE',f'ip address 10.{o}.1.{n[-1]} 255.255.255.252','no shutdown'))
put('VPN','vrf-lite','ENCOR 2.2.a; ENARSI 1.7','line','Create BLUE and RED routing tables with overlapping /32s; move R1–R2 link to BLUE on both ends. Verify VRF ping and isolation.','show ip vrf;show ip route vrf BLUE;show ip route vrf RED',vrf,lambda c,o,l,i:add(c,'R2',*sub('Gi0/0','no ip vrf forwarding BLUE',f'ip address 10.{o}.1.2 255.255.255.252')))
def dmvpn(c,o,l,i):
    ospf(c,o)
    add(c,'R1',*sub('Tunnel0','ip address 192.0.2.1 255.255.255.0','ip nhrp network-id 100','ip nhrp map multicast dynamic','tunnel source Loopback0','tunnel mode gre multipoint','tunnel key 100'))
    for n in ('R3','R4'):add(c,n,*sub('Tunnel0',f'ip address 192.0.2.{n[-1]} 255.255.255.0','ip nhrp network-id 100',f'ip nhrp map 192.0.2.1 172.16.{o}.1',f'ip nhrp map multicast 172.16.{o}.1','ip nhrp nhs 192.0.2.1','tunnel source Loopback0','tunnel mode gre multipoint','tunnel key 100'))
put('VPN','dmvpn-registration','ENARSI 2.3.a/b/d','hub','Configure single hub R1 and spokes R3/R4 using mGRE/NHRP; verify dynamic spoke registration and hub reachability.','show dmvpn;show ip nhrp;show interface Tunnel0',dmvpn,f('R3',*sub('Tunnel0','tunnel key 200')),feature='Requires mGRE/NHRP support in your image.')
put('VPN','dmvpn-spoke','ENARSI 2.3.e','hub','Build DMVPN Phase 2 with mGRE on all nodes; after registration ping spoke tunnel IPs and inspect dynamic NHRP mapping.','show ip nhrp;show dmvpn',dmvpn,f('R4',*sub('Tunnel0','no ip nhrp nhs 192.0.2.1')),feature='Spoke-to-spoke behavior must be verified on the actual image.')
def crypto(c,o,l,i):
    gre(c,o,l,i)
    for n,peer in [('R1','R4'),('R4','R1')]:
        add(c,n,*mode('crypto isakmp policy 10','encr aes','hash sha','authentication pre-share','group 14'),f'crypto isakmp key LAB-ONLY-PSK address 172.16.{o}.{peer[-1]}','crypto ipsec transform-set LAB-SET esp-aes esp-sha-hmac',' mode transport','exit',*mode('crypto ipsec profile LAB-IPSEC','set transform-set LAB-SET'),*sub('Tunnel0','tunnel protection ipsec profile LAB-IPSEC'))
put('VPN','gre-ipsec','ENCOR 2.2.b; ENARSI 2.3.c','diamond','Protect the GRE tunnel with matching lab-only IKEv1 policy and IPsec profile. Verify security associations after tunnel traffic.','show crypto isakmp sa;show crypto ipsec sa;show interface Tunnel0',crypto,f('R4',*sub('Tunnel0','no tunnel protection ipsec profile LAB-IPSEC')),feature='Legacy IKEv1/SHA1 example for isolated certification practice only; use modern approved cryptography in production.')
def mpls(c,o,l,i):
    ospf(c,o)
    for n in c:add(c,n,'mpls label protocol ldp',f'mpls ldp router-id Loopback0 force')
    for a,p,b,q in l:
        if a.startswith('R') and b.startswith('R'):
            for n,j in [(a,p),(b,q)]:add(c,n,*sub(devif(n,j),'mpls ip'))
put('VPN','mpls-ldp','ENARSI 2.1','line','Build MPLS-enabled OSPF core with LDP router IDs sourced from loopbacks. Inspect labels and LDP neighbors; explain PHP.','show mpls ldp neighbor;show mpls forwarding-table',mpls,f('R3',*sub('Gi0/0','no mpls ip')),feature='MPLS is a practical extension of a describe-level exam objective.')
put('VPN','mpls-label-path','ENARSI 2.1','diamond','Inspect label forwarding toward R4 loopback; explain label push, swap and pop. Switch off one transit link and compare the alternate LSP.','show mpls forwarding-table;show mpls ldp neighbor',mpls,f('R1',*sub('Gi0/0','shutdown')))
put('VPN','mpls-vpn-design','ENARSI 2.2','line','Identify R1/R4 as CE and R2/R3 as PE. Design separate VRFs, RDs, RT import/export and VPNv4 control plane on paper. Compare customer and provider forwarding.','show ip route;show ip vrf',lambda c,o,l,i:None,feature='Guided design exercise; actual MPLS L3VPN control/data plane is not preconfigured.')
put('VPN','vxlan-lisp-design','ENCOR 2.3; 1.3','line','Map traditional routed underlay to VXLAN VTEPs, VNI and LISP endpoint identities; distinguish locator from endpoint ID.','show ip route',proto(ospf),feature='Guided design exercise; no real fabric controllers or VTEPs.')
# Services
def nat(c,o,l,i,pat=False):
    ospf(c,o);add(c,'R1',*sub('Gi0/2','ip nat inside'),*sub('Gi0/0','ip nat outside'))
    if pat:add(c,'R1',f'access-list 1 permit 10.{o}.5.0 0.0.0.3','ip nat inside source list 1 interface Gi0/0 overload')
    else:add(c,'R1',f'ip nat inside source static {i["PC1",0].split("/")[0]} 198.51.100.10',*mode('router ospf 1','redistribute static subnets'))
    if not pat:
        # R2 routes translated address back to R1; other routers can receive it via OSPF if needed.
        add(c,'R2',f'ip route 198.51.100.10 255.255.255.255 {i["R1",0].split("/")[0]}')
put('IP-Services','static-nat','ENCOR 3.3.b','diamond','Translate PC1 to 198.51.100.10 on R1; ping R2 directly connected address from PC1 and inspect translations.','show ip nat translations;show ip nat statistics',nat,f('R1',*sub('Gi0/0','no ip nat outside')))
put('IP-Services','pat','ENCOR 3.3.b','diamond','Overload PC1 subnet onto R1 Gi0/0; ping R2 directly connected address and inspect translations.','show ip nat translations;show ip nat statistics',lambda c,o,l,i:nat(c,o,l,i,True),f('R1','no ip nat inside source list 1 interface Gi0/0 overload'))
def fhrp(c,o,l,i,kind):
    for n in ('R1','R2'):
        cmds=[f'{kind} 10 ip 192.168.{o}.254',f'{kind} 10 priority {110 if n=="R1" else 100}',f'{kind} 10 preempt']
        add(c,n,*sub('Gi0/0',*cmds))
    # Remote loopbacks via direct transit link; default gateway tests use virtual address.
    add(c,'R1',f'ip route 172.16.{o}.2 255.255.255.255 {i["R2",1].split("/")[0]}')
    add(c,'R2',f'ip route 172.16.{o}.1 255.255.255.255 {i["R1",1].split("/")[0]}')
for proto_name,cl in [('standby','HSRP'),('vrrp','VRRP')]:
    put('IP-Services',cl.lower(),'ENCOR 3.3.c','lan',f'Configure {cl} group 10 on shared LAN, virtual .254, R1 priority 110/preempt and R2 priority 100. Ping gateway and test R1 shutdown.',f'show {proto_name} brief;show ip interface brief',lambda c,o,l,i,k=proto_name:fhrp(c,o,l,i,k),lambda c,o,l,i,k=proto_name:add(c,'R1',*sub('Gi0/0',f'{k} 10 priority 90')),feature='Verify FHRP support on exact image; IOSvL2 and IOS-XE are possible alternatives.')
def dhcp(c,o,l,i):
    add(c,'R1',f'ip dhcp excluded-address 192.168.{o}.1 192.168.{o}.20',*mode('ip dhcp pool LAB',f'network 192.168.{o}.0 255.255.255.0',f'default-router 192.168.{o}.1','dns-server 192.0.2.53'))
put('IP-Services','dhcp-server','ENARSI 4.4','lan','Use PC1 ip dhcp (instead of static IP); R1 supplies LAN subnet, router .1 and DNS 192.0.2.53. Verify lease.','show ip dhcp binding;show ip dhcp pool',dhcp,f('R1','no service dhcp'))
def relay(c,o,l,i):
    ospf(c,o);add(c,'R4',*mode('ip dhcp pool REMOTE',f'network 10.{o}.5.0 255.255.255.252',f'default-router 10.{o}.5.1'),f'ip dhcp excluded-address 10.{o}.5.1')
    add(c,'R1',*sub('Gi0/2',f'ip helper-address 172.16.{o}.4'))
put('IP-Services','dhcp-relay','ENARSI 4.4','diamond','Use R4 as DHCP server and R1 Gi0/2 as relay; PC1 uses DHCP. Verify the lease and relay path.','show ip dhcp binding;show ip interface Gi0/2',relay,lambda c,o,l,i:add(c,'R1',*sub('Gi0/2',f'no ip helper-address 172.16.{o}.4')))
def ntp(c,o,l,i):
    ospf(c,o);add(c,'R4','ntp master 3');add(c,'R1',f'ntp server 172.16.{o}.4')
put('IP-Services','ntp','ENCOR 3.3.a','diamond','R4 is lab NTP master stratum 3; R1 uses R4 loopback. Wait for synchronization; compare NTP vs PTP precision and architecture.','show ntp associations;show ntp status',ntp,lambda c,o,l,i:add(c,'R1',f'no ntp server 172.16.{o}.4','ntp server 192.0.2.99'))
# Security
def acl(c,o,l,i,extended=True):
    ospf(c,o)
    if extended:add(c,'R1',*mode('ip access-list extended LAB',f'deny icmp any host 172.16.{o}.4','permit ip any any'),*sub('Gi0/2','ip access-group LAB in'))
    else:add(c,'R1',*mode('ip access-list standard LAB',f'permit 10.{o}.5.0 0.0.0.3'),*sub('Gi0/2','ip access-group LAB in'))
put('Security','extended-acl','ENCOR 5.2.a; ENARSI 3.2.a','diamond','Block PC1 ICMP to R4 loopback only; permit other IP traffic. Verify counters and positive/negative tests.','show access-lists;show ip interface Gi0/2',acl,f('R1',*mode('ip access-list extended LAB','5 deny ip any any')))
put('Security','standard-acl','ENARSI 3.2.a','diamond','Allow only the directly attached PC1 subnet inbound on R1 Gi0/2. Verify counters.','show access-lists;show ip interface Gi0/2',lambda c,o,l,i:acl(c,o,l,i,False),f('R1',*mode('ip access-list standard LAB','5 deny any')))
def ssh(c,o,l,i):
    ospf(c,o);add(c,'R1','ip domain-name academy.test','username labadmin privilege 15 secret LAB-ONLY-PASS','ip ssh version 2',*mode('line vty 0 4','login local','transport input ssh'))
put('Security','ssh-local','ENCOR 5.1.a; ENARSI 4.1','diamond','Configure local user and SSHv2; generate RSA keys manually using crypto key generate rsa modulus 2048. Test from another router.','show ip ssh;show running-config | section line vty',ssh,f('R1',*mode('line vty 0 4','transport input telnet')),feature='RSA keys are generated interactively, not embedded; use lab-only password or replace it.')
def aaa(c,o,l,i):
    ssh(c,o,l,i);add(c,'R1','aaa new-model','aaa authentication login LAB local','aaa authorization exec LAB local',*mode('line vty 0 4','login authentication LAB','authorization exec LAB'))
put('Security','aaa-local','ENCOR 5.1.b; ENARSI 3.1','diamond','Use named local AAA authentication and exec authorization on VTY; keep console recovery. Generate RSA keys as needed.','show running-config | section aaa;show running-config | section line vty',aaa,f('R1',*mode('line vty 0 4','no login authentication LAB')),feature='Do not remove console access. Generate RSA keys manually.')
def urpf(c,o,l,i):
    ospf(c,o);add(c,'R1',*sub('Gi0/2','ip verify unicast source reachable-via rx'))
put('Security','urpf','ENARSI 3.2.c','diamond','Enable strict uRPF on PC-facing R1 Gi0/2; verify legitimate PC1 traffic and explain how spoofed source fails reverse path check.','show ip interface Gi0/2;show ip route',urpf,f('R1',*sub('Gi0/2','no ip verify unicast source reachable-via rx')),feature='Requires uRPF support; do not send spoofed traffic outside isolated lab.')
def ipv6acl(c,o,l,i):
    osp6(c,o,l,i);add(c,'R1',*mode('ipv6 access-list LAB6',f'deny icmp any host 2001:db8:{o}:100::1 echo-request','permit ipv6 any any'),*sub('Gi0/0','ipv6 traffic-filter LAB6 in'))
put('Security','ipv6-acl','ENARSI 3.2.b','diamond','Block ICMPv6 echo-request to R1 loopback from R2 link, permit other IPv6 traffic; keep OSPFv3 healthy.','show ipv6 access-list;show ipv6 interface Gi0/0',ipv6acl,f('R1',*sub('Gi0/0','no ipv6 traffic-filter LAB6 in')))
def copp(c,o,l,i):
    ospf(c,o);add(c,'R1','ip access-list extended CONTROL-SSH',' permit tcp any any eq 22','exit',*mode('class-map match-all SSH-CONTROL','match access-group name CONTROL-SSH'),'policy-map CP-POLICY',' class SSH-CONTROL','  police 64000 conform-action transmit exceed-action drop',' exit','exit','control-plane',' service-policy input CP-POLICY','exit')
put('Security','copp','ENCOR 5.2.b; ENARSI 3.3','diamond','Classify SSH control-plane traffic and apply a small policer; verify policy counters and routing adjacency.','show policy-map control-plane;show ip ospf neighbor',copp,f('R1','control-plane',' no service-policy input CP-POLICY','exit'),feature='CoPP support/syntax varies; move this lab to IOS-XE if required.')
put('Security','radius-tacacs','ENCOR 5.1.b; ENARSI 3.1','diamond','Design server-based AAA with local fallback; use a lab-only RADIUS/TACACS+ server if available. Separate authentication, authorization and accounting; compare timeout vs explicit reject.','show running-config | section aaa',aaa,feature='Guided external-server task; server not included.')
put('Security','ipv6-first-hop','ENARSI 3.4','switch','On paper map RA guard, DHCPv6 guard, ND inspection and source guard to trusted uplinks and host ports. Verify traditional VLAN isolation; real hardware may be needed.','show vlan brief;show interfaces trunk',stp,feature='Guided feature-interpretation exercise.')
put('Security','trustsec-macsec','ENCOR 5.3/5.4','switch','Explain TrustSec SGT policy, MACsec link encryption, secure REST authentication and roles of endpoint/NGFW controls; map security boundaries on diagram.','show interfaces trunk',stp,feature='Theory/design: no MACsec/TrustSec dataplane is claimed.')
# Assurance
def sla(c,o,l,i):
    ospf(c,o);add(c,'R1','ip sla 1',f' icmp-echo 172.16.{o}.4',' frequency 5','exit','ip sla schedule 1 life forever start-time now','track 1 ip sla 1 reachability')
put('Assurance','ip-sla','ENCOR 4.4; ENARSI 4.5','diamond','Configure R1 IP SLA ICMP probe to R4 loopback every 5s, track 1; verify success and tracking.','show ip sla statistics;show track',sla,f('R1','no ip sla schedule 1'))
def log(c,o,l,i):ospf(c,o);add(c,'R1','service timestamps log datetime msec','logging buffered 16384 informational')
put('Assurance','logging','ENCOR 4.1; ENARSI 4.3','diamond','Configure logging buffer and timestamps; generate a controlled link down/up event and correlate OSPF changes.','show logging;show ip ospf neighbor',log,f('R1','no logging buffered'))
def snmp(c,o,l,i):
    ospf(c,o);add(c,'R1','snmp-server group LAB v3 priv','snmp-server view LABVIEW iso included','snmp-server group LAB v3 priv read LABVIEW')
put('Assurance','snmpv3','ENCOR 4.1; ENARSI 4.2','diamond','Create SNMPv3 group and read view; create lab-only v3 authPriv user manually, then poll using a local Linux snmpwalk client if available. Explain v2c vs v3.','show snmp group;show snmp user',snmp,f('R1','no snmp-server group LAB v3 priv'),feature='User/collector are not embedded; live polling requires Linux client and management reachability.')
def flow(c,o,l,i):
    ospf(c,o);add(c,'R1','flow record LAB-REC',' match ipv4 source address',' match ipv4 destination address',' collect counter bytes long',' collect counter packets long','exit','flow monitor LAB-MON',' record LAB-REC',' cache timeout active 60','exit',*sub('Gi0/2','ip flow monitor LAB-MON input'))
put('Assurance','flexible-netflow','ENCOR 4.2; ENARSI 4.6','diamond','Configure record and monitor on R1 PC-facing ingress; generate traffic and inspect cache. Add a flow exporter only if a collector is available.','show flow monitor LAB-MON cache;show flow interface',flow,f('R1',*sub('Gi0/2','no ip flow monitor LAB-MON input')),feature='Support varies by image; IOS-XE is preferred for FNF.')
put('Assurance','conditional-debug','ENCOR 4.1; ENARSI 4.3','diamond','Use ping/traceroute and scoped debug ip ospf adj; shut one lab link, read output, then undebug all. Compare with logging.','show debugging;show logging;show ip ospf neighbor',log,f('R2',*sub('Gi0/0','shutdown')))
put('Assurance','span-rspan-erspan','ENCOR 4.3','switch','Design local SPAN source Gi0/3 and unused destination port; compare RSPAN VLAN and ERSPAN tunnel. Explain why a destination port is dedicated. Use supported hardware or sandbox for real capture.','show interfaces status',stp,feature='IOSvL2 does not support SPAN; no live mirroring is claimed.')
put('Assurance','catalyst-center','ENCOR 4.5; ENARSI 4.7','diamond','Use Cisco DevNet Catalyst Center sandbox to interpret device health and assurance workflows; classify issue scope and relate to this lab underlay.','show ip route;show ip ospf neighbor',proto(ospf),feature='Guided external sandbox; no controller included.')
# automation: IOS-XE nodes for actual management; local CLI/API setup
def xe_rest(c,o,l,i):
    add(c,'XE1','ip domain-name academy.test','username labadmin privilege 15 secret LAB-ONLY-PASS','ip http secure-server','ip http authentication local','restconf','netconf-yang',*mode('line vty 0 4','login local','transport input ssh'))
put('Automation','restconf','ENCOR 4.6; 6.5','xe','Enable RESTCONF on XE1; generate RSA key and configure management reachability from your laptop or authorized Linux host. GET ietf-interfaces:interfaces with HTTPS and inspect status/JSON.','show running-config | include restconf;show ip http server status',xe_rest,f('XE1','no restconf'),feature='Requires separate isolated management connection, HTTPS certificate trust and manual keys; no external LAN forwarding.')
put('Automation','netconf','ENCOR 4.6; 6.3','xe','Enable NETCONF-YANG on XE1; generate RSA keys and establish isolated management reachability. Use SSH subsystem on port 830 and inspect capabilities/get-config.','show netconf-yang sessions;show running-config | include netconf',xe_rest,f('XE1','no netconf-yang'),feature='IOS-XE feature/licensing varies; manual management connection and keys required.')
put('Automation','json','ENCOR 6.2','diamond','Create valid JSON inventory with device, interface, address and status fields; validate using python -m json.tool; introduce a trailing comma and diagnose parser error.','show ip interface brief',lambda c,o,l,i:None,feature='Local Python exercise.')
put('Automation','python','ENCOR 6.1','diamond','Using automation/api_client.py as reference, write a function that counts interfaces by status and rejects missing keys. Provide test inputs for empty and malformed payloads.','show ip interface brief',lambda c,o,l,i:None,feature='Local Python exercise.')
def eem(c,o,l,i):log(c,o,l,i);add(c,'R1','event manager applet LAB-CHECK',' event none',' action 1.0 syslog msg "LAB-CHECK completed"','exit')
put('Automation','eem','ENCOR 6.6','diamond','Build manual EEM applet LAB-CHECK, generate syslog message and verify event registration; run event manager run LAB-CHECK.','show event manager policy registered;show logging',eem,f('R1','no event manager applet LAB-CHECK'))
put('Automation','ansible','ENCOR 6.7','diamond','Create isolated inventory for your lab; use Ansible backup playbook in automation/ and compare two runs. Explain agent versus agentless orchestration. Do not commit passwords.','show running-config',ssh,feature='Local Ansible and management reachability required.')
put('Automation','controller-api','ENCOR 6.4/6.5; 5.3','diamond','Use Cisco DevNet Catalyst Center/SD-WAN Manager sandbox: interpret authentication and GET response codes, JSON payload, TLS and token expiry. Compare 401/403/404/429/500.','show ip interface brief',lambda c,o,l,i:None,feature='Guided API analysis; external sandbox availability varies.')
# Single-purpose additions for odd-count modules.
put('OSPF','dr-bdr','ENCOR 3.2.b; ENARSI 1.10.c','lan','On shared LAN configure OSPF 1 on R1 and R2; R1 priority 100, R2 priority 50. Clear OSPF only in this lab to re-elect; distinguish DR/BDR from point-to-point.','show ip ospf interface Gi0/0;show ip ospf neighbor',lambda c,o,l,i:[add(c,n,*mode('router ospf 1',f'router-id {n[-1]}.{n[-1]}.{n[-1]}.{n[-1]}',f'network 192.168.{o}.0 0.0.0.255 area 0'),*sub('Gi0/0',f'ip ospf priority {100 if n=="R1" else 50}')) for n in ('R1','R2')])
put('BGP','next-hop-self','ENARSI 1.11.b','line','Build eBGP R1–R2 with R2–R3–R4 iBGP AS65002; use IGP for internal loopbacks. Advertise R1 loopback from AS65001 and ensure R2 sets next-hop-self toward internal peers.','show ip bgp;show ip bgp summary',lambda c,o,l,i:(ospf(c,o),add(c,'R1',*mode('router bgp 65001',f'neighbor {i["R2",0].split("/")[0]} remote-as 65002',f'network 172.16.{o}.1 mask 255.255.255.255')),add(c,'R2',*mode('router bgp 65002',f'neighbor {i["R1",0].split("/")[0]} remote-as 65001',*[x for peer in (3,4) for x in (f'neighbor 172.16.{o}.{peer} remote-as 65002',f'neighbor 172.16.{o}.{peer} update-source Loopback0',f'neighbor 172.16.{o}.{peer} next-hop-self')])),*[add(c,n,*mode('router bgp 65002',*[x for peer in (2,3,4) if str(peer)!=n[-1] for x in (f'neighbor 172.16.{o}.{peer} remote-as 65002',f'neighbor 172.16.{o}.{peer} update-source Loopback0')])) for n in ('R3','R4')]))
put('Redistribution','route-source-analysis','ENARSI 1.1/1.3','line','Explain external AD and redistribution direction using distinct EIGRP/OSPF domains; compare EIGRP internal 90, external 170 and OSPF 110. Verify route codes and tags.','show ip route;show ip protocols',redistribute)
put('IP-Services','ptp-interpretation','ENCOR 3.3.a','diamond','Interpret NTP stratum, reachability and synchronization. Contrast NTP with PTP grandmaster, boundary clock and transparent clock; no hardware timing claims.','show ntp associations;show ntp status',ntp,feature='PTP is a guided interpretation task.')
put('Assurance','sla-jitter-design','ENARSI 4.5','diamond','Compare ICMP reachability and UDP jitter probes; describe responder, delay, jitter and loss. Run the existing ICMP probe and interpret statistics.','show ip sla statistics;show track',sla,feature='UDP jitter responder behavior requires support in the actual image.')
put('Automation','yang-model','ENCOR 6.3','xe','Compare YANG configuration and operational data; inspect ietf-interfaces model paths and distinguish datastore, subtree filter and REST resource. Use NETCONF capabilities if reachable.','show running-config | include netconf',xe_rest,feature='Requires manual management connectivity for live model queries.')
# Correct target and fault edge cases.
for s in S:
    if s['slug']=='mtu':s['task']='Set IP MTU 1400 on both sides of R1–R2 and verify adjacency FULL.'
    if s['slug']=='ospfv3':s['task']='Create OSPFv3 area 0. For transit link L use 2001:db8:<lab-octet>:L::1/64 and ::2/64 on A/B; each router loopback 2001:db8:<lab-octet>:100::N/128 (N is router number).'
    if s['slug']=='next-hop-self':s['feature']='Because the baseline IGP also advertises R1 Loopback0, inspect the BGP next-hop attribute instead of inferring best-path from the RIB. For a pure BGP test, stop advertising R1 Loopback0 in OSPF.'
    if s['slug']=='vrrp':s['check']='show vrrp brief;show ip interface brief'
    if s['slug']=='dr-bdr':s['feature']='Shared LAN; host IPs use router .1 rather than the FHRP virtual address, which is not configured in this exercise.'
    if s['slug'] in ('dhcp-server','dhcp-relay'):s['feature']='Use ip dhcp on PC1 instead of the listed static IP; the static plan is the baseline only.'
# exam scenarios select real fault variants, not answer-revealing tasks.
exam_candidates=[s for s in S if s['fault'] and s['module'] in ('Layer2','OSPF','EIGRP','BGP','Redistribution','VPN','IP-Services','Security','Assurance','Automation')]
exam=[]
quota={'Layer2':5,'OSPF':5,'EIGRP':3,'BGP':4,'Redistribution':3,'VPN':3,'IP-Services':2,'Security':2,'Assurance':2,'Automation':1}
for mod,n in quota.items():exam += [s for s in exam_candidates if s['module']==mod][:n]
assert len(exam)==30
# Integrated tasks use compatible overlays, with two independent changes on the same network.
def combo(first,second):
    def go(c,o,l,i):first(c,o,l,i);second(c,o,l,i)
    return go
caps=[
('campus-root-trunks','Layer2','switch',lacp,f('SW3','spanning-tree vlan 10 priority 0',*sub('range Gi0/0 - 1','switchport trunk allowed vlan 20,30')),'Restore SW1 as VLAN10 root, Po1 LACP and VLAN10 reachability between PCs.','show spanning-tree root;show etherchannel summary;show interfaces trunk','ENCOR 3.1'),
('campus-mst-guard','Layer2','switch',combo(mst,overlay('SW1',*sub('Gi0/3','spanning-tree portfast','spanning-tree bpduguard enable'))),f('SW3',*mode('spanning-tree mst configuration','revision 2')),'Restore region ACADEMY revision 1 and protect access ports.','show spanning-tree mst configuration;show spanning-tree interface Gi0/3 detail','ENCOR 3.1.c'),
('ospf-cost-sla','OSPF','diamond',combo(sla,overlay('R1',*sub('Gi0/0','ip ospf cost 5'),*sub('Gi0/1','ip ospf cost 200'))),f('R1','no ip sla schedule 1',*sub('Gi0/0','ip ospf hello-interval 30')),'Restore all OSPF adjacencies, preferred R2 path and track 1 up.','show ip ospf neighbor;show track;show ip sla statistics','ENCOR 3.2.b/4.4'),
('routing-policy','Redistribution','diamond',pbr,f('R1',*sub('Gi0/2','no ip policy route-map PBR'),*sub('Gi0/0','ip ospf hello-interval 30')),'Restore OSPF and source-based PC1 traffic policy through R3.','show ip policy;show ip ospf neighbor','ENARSI 1.6/1.10'),
('eigrp-auth-metrics','EIGRP','diamond',combo(eauth,overlay('R1',*sub('Gi0/0','delay 1000'))),f('R2','key chain LAB',' key 1','  key-string WRONG-LAB',' exit','exit'), 'Restore EIGRP authentication and verify successor selection.','show ip eigrp neighbors;show ip eigrp topology','ENARSI 1.9'),
('bgp-policy-auth','BGP','diamond',combo(bauth,overlay('R1',*mode('route-map LOCAL permit 10','set local-preference 200'))),lambda c,o,l,i:add(c,'R1',*mode('router bgp 65001',f'neighbor {i["R2",0].split("/")[0]} password WRONG-LAB')),'Restore BGP peer authentication; inspect route-map LOCAL and attach inbound toward R2 if appropriate.','show ip bgp summary;show route-map','ENARSI 1.11'),
('redistribution-tags','Redistribution','line',lambda c,o,l,i:redistribute(c,o,l,i,tag=True),f('R2',*mode('router eigrp 100','no redistribute ospf 1')),'Restore mutual redistribution and verify route tags and external prefixes.','show ip route;show route-map;show ip protocols','ENARSI 1.2/1.3/1.4'),
('gre-underlay','VPN','diamond',grepath,f('R1',*sub('Tunnel0','tunnel destination 192.0.2.99'),*sub('Gi0/0','ip ospf hello-interval 30')),'Restore GRE destination and underlay; verify the remote overlay /32.','show interface Tunnel0;show ip route;show ip ospf neighbor','ENCOR 2.2.b; ENARSI 1.10'),
('nat-routing','IP-Services','diamond',lambda c,o,l,i:nat(c,o,l,i,True),f('R1','no ip nat inside source list 1 interface Gi0/0 overload',*sub('Gi0/0','ip ospf hello-interval 30')),'Restore PAT and OSPF. Verify PC1 traffic to R2 and translation state.','show ip nat translations;show ip ospf neighbor','ENCOR 3.3.b/3.2.b'),
('assurance-security','Security','diamond',combo(sla,overlay('R1',*mode('ip access-list extended LAB','permit ip any any'),*sub('Gi0/2','ip access-group LAB in'))),f('R1','no ip sla schedule 1',*mode('ip access-list extended LAB','5 deny ip any any')),'Restore IP SLA tracking and PC1 reachability without removing the ACL.','show track;show access-lists;show ip sla statistics','ENCOR 4.4/5.2.a')]
# Build files and documentation
def cli(lines):return '\n'.join(lines)+'\nend\n'
def diagram(nodes,links):
    return '~~~mermaid\nflowchart LR\n'+ '\n'.join(f'  {n}["{n}"]' for n in nodes)+'\n'+'\n'.join(f'  {a} ---|"{devif(a,p).replace("GigabitEthernet","Gi")} / {devif(b,q).replace("GigabitEthernet","Gi")}"| {b}' for a,p,b,q in links)+'\n~~~'
def plan(nodes,links,ips,pc,cfg):
    rows=['| A / interface | A address | B / interface | B address |','|---|---|---|---|']
    for a,p,b,q in links:rows.append(f'| {a} {devif(a,p)} | {ips.get((a,p),"L2")} | {b} {devif(b,q)} | {ips.get((b,q),"L2")} |')
    rows+=['','**Loopbacks (baseline):** '+', '.join(n+' '+next((x.strip().split()[2]+'/32' for x in ls[ls.index('interface Loopback0')+1:ls.index('interface Loopback0')+2] if x.strip().startswith('ip address ')),'none') for n,ls in cfg.items() if 'interface Loopback0' in ls)]
    if pc:
        rows+=['','**VPCS setup (baseline; follow task if DHCP or different gateway is required):**']
        for n,(a,p,g) in pc.items():rows.append(f'- {n}: `ip {a}/{p} {g}` then `save`.'.replace('/24 `','/24`'))
    return '\n'.join(rows)
def unl(path,name,nodes,links,cfg,router,switch,xe):
    lab=X.Element('lab',name=name,id=uid(name),version='1',author='CCNP Academy 2.0',description=name)
    top=X.SubElement(lab,'topology');ne=X.SubElement(top,'nodes');net=X.SubElement(top,'networks');objs=X.SubElement(lab,'objects');cs=X.SubElement(objs,'configs')
    ports={n:[] for n in nodes}
    for k,(a,p,b,q) in enumerate(links,1):
        X.SubElement(net,'network',id=str(k),type='bridge',name=f'{a}-{b}-{k}',visibility='0',left='0',top='0',icon='lan.png')
        ports[a].append((p,k));ports[b].append((q,k))
    positions={'R1':(180,100),'R2':(430,100),'R3':(180,330),'R4':(430,330),'SW1':(180,100),'SW2':(430,100),'SW3':(310,330),'PC1':(70,240),'PC2':(550,330),'XE1':(180,150),'XE2':(430,150)}
    if 'SW1' in nodes and 'R1' in nodes: positions.update(SW1=(305,225),PC1=(170,360),PC2=(440,360))
    for idx,n in enumerate(nodes,1):
        pc=n.startswith('PC');sw=n.startswith('SW');xen=n.startswith('XE');x,y=positions[n]
        a=dict(id=str(idx),name=n,type='vpcs' if pc else 'qemu',template='vpcs' if pc else 'viosl2' if sw else 'c8000v' if xen else 'vios',left=str(x),top=str(y),icon='Desktop.png' if pc else 'Switch.png' if sw else 'Router.png',console='telnet',delay='0',config='0' if pc else '1')
        if not pc:a.update(image=switch if sw else xe if xen else router,cpu='2' if xen else '1',ram='4096' if xen else '1024' if sw else '512',ethernet=str(max(4,max(p for p,k in ports[n])+1)),uuid=uid(name+n))
        e=X.SubElement(ne,'node',a)
        for p,k in sorted(ports[n]):X.SubElement(e,'interface',id=str(p),name=devif(n,p).replace('GigabitEthernet','Gi'),type='ethernet',network_id=str(k))
        if not pc:X.SubElement(cs,'config',id=str(idx)).text=base64.b64encode(cli(cfg[n]).encode()).decode()
    X.indent(lab);X.ElementTree(lab).write(path,encoding='utf-8',xml_declaration=True)
def run():
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--router-image',default='vios-router');parser.add_argument('--switch-image',default='viosl2-switch');parser.add_argument('--xe-image',default='c8000v-17.06.03');args=parser.parse_args()
    schedule=[]
    limits={'Layer2':20,'OSPF':25,'EIGRP':20,'BGP':25,'Redistribution':15,'VPN':20,'IP-Services':15,'Security':20,'Assurance':15,'Automation':15}
    for mod,limit in limits.items():
        group=[s for s in S if s['module']==mod]
        for s in group:
            schedule.append((mod,s,'Configuration'))
            if s['fault']:schedule.append((mod,s,'Troubleshooting'))
            elif len([x for x in schedule if x[0]==mod])<limit and s!=group[-1]:schedule.append((mod,s,'Guided Analysis'))
        # For theory topics where there is no real fault: separate design/analysis task.
        while len([x for x in schedule if x[0]==mod])<limit:
            candidates=[s for s in group if not any(x[1] is s and x[2]=='Guided Analysis' for x in schedule)]
            if not candidates:raise RuntimeError(mod)
            schedule.append((mod,candidates[0],'Guided Analysis'))
        actual=len([x for x in schedule if x[0]==mod])
        if actual>limit:raise RuntimeError((mod,actual,limit))
    schedule += [('Exam-Simulation',s,'Exam') for s in exam]
    for slug,mod,kind,build,fault,task,check,bp in caps:schedule.append(('Capstone',scenario(mod,slug,bp,kind,task,check,build,fault),'Capstone'))
    assert len(schedule)==230,len(schedule)
    OUT.mkdir(exist_ok=True)
    index=['# Academy 2.0 — Lab Catalog','','Study the ENCOR and ENARSI blueprint objectives, then practice configuration, blind troubleshooting and timed exam simulations. Use only one lab at a time.','', '| ID | Module | Task | Mode | Blueprint | Status |','|---|---|---|---|---|---|']
    manifest=[];packs={};sols={}
    for idx,(mod,s,v) in enumerate(schedule,1):
        o=idx # unique IPv4 lab octet
        nodes,links,base,ips,pc=baseline(s['kind'],o)
        if s['kind']=='lan' and s['slug'] not in ('hsrp','vrrp'):
            pc={n:(a,p,f'192.168.{o}.1') for n,(a,p,g) in pc.items()}
        sol=copy.deepcopy(base);s['build'](sol,o,links,ips)
        faulty=copy.deepcopy(sol)
        if s['fault']:s['fault'](faulty,o,links,ips)
        blind=v in ('Troubleshooting','Exam','Capstone')
        start=faulty if blind else base if v=='Configuration' else sol
        if blind:assert faulty!=sol,(mod,s['slug'])
        slug=f'{idx:03d}-{s["slug"]}-{v.lower().replace(" ","-")}'
        d=OUT/mod;d.mkdir(exist_ok=True)
        file=d/(slug+'.unl');unl(file,slug,nodes,links,start,args.router_image,args.switch_image,args.xe_image)
        task=s['task'].replace('<lab-octet>',str(o))
        mode_text='Restore the required end state. The cause is not disclosed; inspect operational state and change only what is necessary.' if blind else 'Implement the required end state.' if v=='Configuration' else 'Analyze the supplied topology and reference state. Document the expected behavior and failure modes; identify evidence needed to distinguish them.'
        duration='5–7 minutes' if v=='Exam' else '45–60 minutes' if v=='Capstone' else '15–30 minutes'
        status='Injected fault' if blind else 'Guided / external dependency' if s['feature'] else 'Configuration / analysis'
        if s['feature']:status+=' (feature-dependent)'
        checks='\n'.join(f'- `{x}` — record the relevant output and compare it with the stated end state.' for x in s['check'].split(';'))
        target_extra=[]
        for n,lines in sol.items():
            current=None
            for line in lines:
                if line.startswith('interface '):current=line.split(' ',1)[1]
                if line.strip().startswith(('ip address ','ipv6 address ')) and line not in base[n]:target_extra.append(f'- {n} {current}: `{line.strip()}`')
        text=f"""# {idx:03d} — {s['slug'].replace('-',' ').title()}

**Mode:** {v} · **Time target:** {duration} · **Blueprint:** {s['blueprint']}  
**Start:** [{file.name}]({file.name}) · **Status:** {status}

## Task and requirements

{mode_text}

{task}

## Guidelines

- Do not change addressing, unrelated protocols, interface mapping or existing device names unless the task explicitly requires it.
- Keep the lab isolated and preserve console access. Record pre-change state and save working configuration after successful verification.
- Use CLI help if a feature is unavailable; record the image version. No live boot test is claimed.

{s['feature']}

## Topology

{diagram(nodes,links)}

## Addressing and interfaces

Lab octet: **{o}**.

{plan(nodes,links,ips,pc,base)}

{'**Additional target addresses / changes:**'+chr(10)+chr(10).join(target_extra) if target_extra else ''}

## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
{checks}
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-{idx:03d}) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
"""
        (d/(slug+'.md')).write_text(text)
        soltext=f'\n## Lab {idx:03d}\n\n**{s["slug"]} — {v}**\n\n'
        if blind:
            soltext+='Injected changes (diagnostic spoilers):\n'
            for n in sol:
                if faulty[n]!=sol[n]:soltext+=f'\n**{n}:**\n~~~cisco\n'+'\n'.join(faulty[n][len(sol[n]):])+'\n~~~\n'
            soltext+='\nRestore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.\n'
        for n,l in sol.items():soltext+=f'\n### {n}\n\n~~~cisco\n{cli(l)}~~~\n'
        sols.setdefault(mod,[]).append(soltext)
        index.append(f'| {idx:03d} | {mod} | [{s["slug"].replace("-"," ")}]({mod}/{slug}.md) | {v} | {s["blueprint"]} | {status} |')
        manifest.append(dict(id=idx,module=mod,title=s['slug'],mode=v,blueprint=s['blueprint'],status=status,path=str(file.relative_to(OUT)),devices=len(nodes),network_devices=sum(not n.startswith('PC') for n in nodes)))
        packs.setdefault(mod,[]).append(file)
    for mod,files in packs.items():
        (OUT/mod/'SOLUTIONS.md').write_text('# Instructor references — '+mod+'\n\nThese are offline-generated intended configurations; feature-dependent commands require live verification.\n'+''.join(sols[mod]))
        with zipfile.ZipFile(OUT/(mod+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
            for file in files:z.write(file,file.relative_to(OUT))
    (OUT/'LAB-CATALOG.md').write_text('\n'.join(index)+'\n')
    (OUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    with (OUT/'progress.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['ID','Module','Mode','Status','Date','Score','Notes']);w.writerows((x['id'],x['module'],x['mode'],'NOT STARTED','','','') for x in manifest)
    print('Generated',len(manifest),'labs;',sum(x['mode'] in ('Troubleshooting','Exam','Capstone') for x in manifest),'injected-fault variants')
if __name__=='__main__':run()
