#!/usr/bin/env python3
"""Build portable EVE-NG UNL labs, diagrams, CLI configurations and import ZIPs."""
import argparse, base64, copy, json, uuid, zipfile
from pathlib import Path
import xml.etree.ElementTree as E
ROOT=Path(__file__).resolve().parents[1]
NS=uuid.UUID("6b3dddec-9d7a-4b80-a283-6225b35a1fd1")
def uid(s): return str(uuid.uuid5(NS,s))
def iface(n,p):
    return "eth0" if n["role"]=="pc" else ("Gi"+str(p//4)+"/"+str(p%4))
def render(t,meta,out,variant,images):
    name=t["name"]+" - "+variant
    nodes={n["name"]:n for n in t["nodes"]}
    links=t["links"]
    assert sum(n["role"]!="pc" for n in nodes.values())<=7
    assert len({(l[k],l["port_"+k]) for l in links for k in ("a","b")})==2*len(links)
    lab=E.Element("lab",{"name":name,"id":uid(name),"version":"1","author":"CCNP Academy","description":meta["goal"]})
    top=E.SubElement(lab,"topology"); ne=E.SubElement(top,"nodes"); nets=E.SubElement(top,"networks")
    objects=E.SubElement(lab,"objects"); configs=E.SubElement(objects,"configs")
    ids={n:i for i,n in enumerate(nodes,1)}
    cfg={n:["hostname "+n,"no ip domain-lookup"] for n in nodes if nodes[n]["role"]!="pc"}
    pcs={}; rows=[]; ipmap={}; ports={n:[] for n in nodes}
    campus=t["profile"]=="campus"
    for i,l in enumerate(links,1):
        a,b=l["a"],l["b"]; pa,pb=l["port_a"],l["port_b"]
        E.SubElement(nets,"network",id=str(i),type="bridge",name=f"{a}-{b}-{i}",left="0",top="0",visibility="0",icon="lan.png")
        for n,p,peer in [(a,pa,b),(b,pb,a)]: ports[n].append((p,i,peer))
        subnet=f"10.{t['chapter']}.{i}"
        rows.append(f"| {a} {iface(nodes[a],pa)} | {b} {iface(nodes[b],pb)} | {subnet}.0/30 |" if not campus and all(nodes[n]["role"]!="switch" for n in (a,b)) else f"| {a} {iface(nodes[a],pa)} | {b} {iface(nodes[b],pb)} | VLAN / L2 |")
        if not campus and all(nodes[n]["role"]!="switch" for n in (a,b)):
            for n,p,host,peer in [(a,pa,1,b),(b,pb,2,a)]:
                ip=f"{subnet}.{host}"; ipmap[(n,peer)]=ip
                if nodes[n]["role"]=="pc": pcs[n]=f"ip {ip}/30 {subnet}.{3-host}\nsave\n"
                else: cfg[n]+=[f"interface {iface(nodes[n],p)}",f" ip address {ip} 255.255.255.252"," no shutdown"," exit"]
    for n,v in nodes.items():
        if v["role"]=="switch":
            cfg[n]+=["vtp mode transparent","vlan 10","vlan 20","vlan 30","vlan 40","exit"]
            for p,i,peer in ports[n]:
                cfg[n]+=[f"interface {iface(v,p)}"]
                if nodes[peer]["role"]=="pc":
                    vlan=10 if peer=="PC1" else 20
                    cfg[n]+=[" switchport mode access",f" switchport access vlan {vlan}"," spanning-tree portfast"]
                    pcs[peer]=f"ip 192.168.{vlan}.10/24 192.168.{vlan}.1\nsave\n"
                else:
                    cfg[n]+=[" switchport trunk encapsulation dot1q"," switchport mode trunk"]
                cfg[n]+=[" no shutdown"," exit"]
        if campus and v["role"]=="router":
            for p,i,peer in ports[n]:
                if nodes[peer]["role"]=="switch":
                    cfg[n]+=[f"interface {iface(v,p)}"," no shutdown"," exit"]
                    for vlan in (10,20):
                        cfg[n]+=[f"interface {iface(v,p)}.{vlan}",f" encapsulation dot1Q {vlan}",f" ip address 192.168.{vlan}.1 255.255.255.0"," exit"]
        if not campus and v["role"]=="router":
            cfg[n]+=["interface Loopback0",f" ip address 172.16.{t['chapter']}.{ids[n]} 255.255.255.255"," exit"]
    base=copy.deepcopy(cfg); sol=copy.deepcopy(cfg)
    ch=t["chapter"]; implemented=False; fault=[]; checks=[]
    routers=[n for n in nodes if nodes[n]["role"]=="router"]
    switches=[n for n in nodes if nodes[n]["role"]=="switch"]
    if ch in (2,3,4,5):
        implemented=True
        for n in switches:
            if ch==4: sol[n]+=["spanning-tree mode mst","spanning-tree mst configuration"," name CCNP"," revision 1"," instance 1 vlan 10,20"," instance 2 vlan 30,40"," exit"]
            else: sol[n]+=["spanning-tree mode rapid-pvst"]
        if ch==2:
            sol["SW1"]+=["spanning-tree vlan 10 priority 4096"];sol["SW2"]+=["spanning-tree vlan 20 priority 4096"]
            fault=[("SW3",["spanning-tree vlan 10 priority 0"])]
        if ch==3:
            sol["SW1"]+=["interface Gi0/2"," spanning-tree guard root"," exit"]
            sol["SW3"]+=["interface Gi0/2"," spanning-tree bpduguard enable"," exit"]
            fault=[("SW1",["interface Gi0/2"," shutdown"," exit"])]
        if ch==4:
            sol["SW1"]+=["spanning-tree mst 1 priority 4096"];sol["SW2"]+=["spanning-tree mst 2 priority 4096"]
            fault=[("SW3",["spanning-tree mst configuration"," revision 2"," exit"])]
        if ch==5:
            for n in ("SW1","SW2"): sol[n]+=["interface range Gi0/0 - 1"," channel-group 1 mode active"," exit","interface Port-channel1"," switchport mode trunk"," switchport trunk allowed vlan 10,20,30"," exit"]
            fault=[("SW2",["interface Port-channel1"," switchport trunk allowed vlan 10,30"," exit"])]
        checks=["show spanning-tree","show interfaces trunk","show etherchannel summary"]
    elif ch in (7,8,9,11,12):
        implemented=True
        for n in routers:
            if ch==7: sol[n]+=["router eigrp 100"," network 10.0.0.0"," network 172.16.0.0"," no auto-summary"," exit"]
            elif ch in (8,9):
                sol[n]+=["router ospf 1",f" router-id {ids[n]}.{ids[n]}.{ids[n]}.{ids[n]}"," exit"]
                for p,i,peer in ports[n]:
                    area=10 if ch==9 and i in (3,5) else 0
                    sol[n]+=[f"interface {iface(nodes[n],p)}",f" ip ospf 1 area {area}"," exit"]
                sol[n]+=["interface Loopback0",f" ip ospf 1 area {10 if ch==9 and n=='R3' else 0}"," exit"]
            else:
                asn=65000+ids[n]
                sol[n]+=[f"router bgp {asn}",f" network 172.16.{ch}.{ids[n]} mask 255.255.255.255"]
                for p,i,peer in ports[n]:
                    if peer in routers: sol[n]+=[f" neighbor {ipmap[(peer,n)]} remote-as {65000+ids[peer]}"]
                sol[n]+=[" exit"]
        n=routers[0]; p,i,peer=next(x for x in ports[n] if x[2] in routers)
        if ch==7: fault=[(n,["router eigrp 100",f" passive-interface {iface(nodes[n],p)}"," exit"])];checks=["show ip eigrp neighbors","show ip eigrp topology","show ip route eigrp"]
        elif ch in (8,9): fault=[(n,[f"interface {iface(nodes[n],p)}"," ip ospf hello-interval 30"," exit"])];checks=["show ip ospf neighbor","show ip ospf database","show ip route ospf"]
        else: fault=[(n,[f"router bgp {65000+ids[n]}",f" no neighbor {ipmap[(peer,n)]}",f" neighbor {ipmap[(peer,n)]} remote-as 64999"," exit"])];checks=["show ip bgp summary","show ip bgp","show ip route bgp"]
    elif ch in (30,31,32,33,34,35,36,37):
        implemented=True
        for n in routers:
            sol[n]+=["router ospf 1",f" router-id {ids[n]}.{ids[n]}.{ids[n]}.{ids[n]}"," network 10.0.0.0 0.255.255.255 area 0"," network 172.16.0.0 0.0.255.255 area 0"," exit"]
        checks=["show ip route","show ip ospf neighbor"]
        n=routers[0]; p,i,peer=next(x for x in ports[n] if x[2] in routers)
        if ch==30:
            sol[n]+=[f"interface {iface(nodes[n],p)}"," ip ospf cost 200"," exit"]
            fault=[(n,[f"interface {iface(nodes[n],p)}"," ip ospf dead-interval 120"," exit"])]
        elif ch==31:
            for n in routers:
                sol[n]+=["router eigrp 100"," network 10.0.0.0"," network 172.16.0.0"," exit"]
            sol[routers[0]]+=["router eigrp 100"," redistribute ospf 1 metric 10000 100 255 1 1500"," exit"]
            fault=[(routers[0],["router eigrp 100"," no redistribute ospf 1"," exit"])]
            checks+=["show ip eigrp neighbors","show ip protocols"]
        elif ch==32:
            for n in routers:
                sol[n]+=["router bgp 65000"]
                for peer in routers:
                    if n!=peer: sol[n]+=[f" neighbor 172.16.{ch}.{ids[peer]} remote-as 65000",f" neighbor 172.16.{ch}.{ids[peer]} update-source Loopback0"]
                sol[n]+=[" exit"]
            fault=[(routers[0],["router bgp 65000",f" no neighbor 172.16.{ch}.{ids[routers[1]]} update-source Loopback0"," exit"])]
            checks+=["show ip bgp summary"]
        elif ch==33:
            a,b=routers[0],routers[-1]
            for n,peer,host in ((a,b,1),(b,a,2)):
                sol[n]+=["interface Tunnel0",f" ip address 192.0.2.{host} 255.255.255.252"," tunnel source Loopback0",f" tunnel destination 172.16.{ch}.{ids[peer]}"," exit"]
            fault=[(a,["interface Tunnel0"," tunnel destination 192.0.2.99"," exit"])]
            checks+=["show interface Tunnel0"]
        elif ch==34:
            sol[n]+=["ip access-list extended LAB-FILTER"," permit ip any any"," exit",f"interface {iface(nodes[n],p)}"," ip access-group LAB-FILTER in"," exit"]
            fault=[(n,["ip access-list extended LAB-FILTER"," 5 deny ip any any"," exit"])]
            checks+=["show access-lists"]
        elif ch==35:
            sol[n]+=["ip sla 1",f" icmp-echo {ipmap[(peer,n)]}"," frequency 5"," exit","ip sla schedule 1 life forever start-time now","track 1 ip sla 1 reachability"]
            fault=[(n,["no ip sla schedule 1"])]
            checks+=["show ip sla statistics","show track"]
        elif ch==36:
            sol[n]+=["logging buffered 16384 informational","service timestamps log datetime msec"]
            fault=[(n,["no logging buffered"])]
            checks+=["show logging"]
        else:
            sol[n]+=["ip prefix-list LAB seq 10 permit 172.16.0.0/16 le 32","route-map LAB permit 10"," match ip address prefix-list LAB"," exit"]
            fault=[(n,["no ip prefix-list LAB seq 10","ip prefix-list LAB seq 10 deny 172.16.0.0/16 le 32"])]
            checks+=["show ip prefix-list","show route-map"]
    elif ch==1:
        implemented=True; fault=[("SW2",["interface Gi0/3"," switchport trunk allowed vlan 10"," exit"])]; checks=["show mac address-table","show ip arp","show ip cef"]
    if not checks: checks=["show ip interface brief","show ip route","show interfaces"]
    cfg=copy.deepcopy(base if variant=="Configuration" else sol)
    if variant=="Troubleshooting" and implemented:
        for n,c in fault: cfg[n]+=c
    if variant=="Challenge": # start from baseline, no solution revealed
        cfg=copy.deepcopy(base)
    for n,v in nodes.items():
        role=v["role"]; attrs={"id":str(ids[n]),"name":n,"type":"vpcs" if role=="pc" else "qemu","template":"vpcs" if role=="pc" else ("viosl2" if role=="switch" else "vios"),"left":str(v["x"]+750),"top":str(v["y"]+300),"icon":"Desktop.png" if role=="pc" else ("Switch.png" if role=="switch" else "Router.png"),"console":"telnet","delay":"0","config":"0" if role=="pc" else "1"}
        if role!="pc": attrs.update(image=images[role],cpu="1",ram="1024" if role=="switch" else "512",ethernet=str(max(4, max((p for p,_,_ in ports[n]),default=0)+1)),uuid=uid(name+n))
        el=E.SubElement(ne,"node",attrs)
        for p,i,_ in sorted(ports[n]): E.SubElement(el,"interface",id=str(p),name=iface(v,p),type="ethernet",network_id=str(i))
        if role!="pc": E.SubElement(configs,"config",id=str(ids[n])).text=base64.b64encode(("\n".join(cfg[n])+"\nend\n").encode()).decode()
    E.indent(lab); out.mkdir(parents=True,exist_ok=True)
    file=out/(variant+".unl"); E.ElementTree(lab).write(file,encoding="utf-8",xml_declaration=True)
    for n,c in cfg.items():
        d=out/"configs"/variant;d.mkdir(parents=True,exist_ok=True);(d/(n+".txt")).write_text("\n".join(c)+"\nend\n")
    for n,c in pcs.items():
        d=out/"configs"/"VPCS";d.mkdir(parents=True,exist_ok=True);(d/(n+".txt")).write_text(c)
    for n,c in sol.items():
        d=out/"configs"/"Solution";d.mkdir(parents=True,exist_ok=True);(d/(n+".txt")).write_text("\n".join(c)+"\nend\n")
    if variant=="Configuration":
        diagram=["flowchart LR"]+[f'  {n}["{n} · {v["role"]}"]' for n,v in nodes.items()]+[f'  {l["a"]} ---|"{iface(nodes[l["a"]],l["port_a"])} / {iface(nodes[l["b"]],l["port_b"])}"| {l["b"]}' for l in links]
        (out/"README.md").write_text(f"""# {t['chapter']:02d} — {t['name']}
**Focus:** {meta['focus']}  
**Goal:** {meta['goal']}  
**Level:** {'Preconfigured protocol and injected fault' if implemented else 'Guided exercise; protocol configuration is manual'}
## Topology
```mermaid
{chr(10).join(diagram)}
```
## Links
| A | B | Routed subnet (campus uses VLAN addressing instead) |
|---|---|---|
{chr(10).join(rows)}
## Exercises
1. **Configuration:** start the corresponding UNL; verify interfaces, then implement the goal. Set VPCS IPs using configs/VPCS.
2. **Troubleshooting:** {'start faulty UNL; diagnose before viewing fault solution.' if implemented else 'start baseline and introduce a fault yourself: '+meta['fault_family']}
3. **Challenge:** start baseline; implement the goal, shut a redundant link, predict and measure convergence, restore it, and document evidence.
## Verification
{chr(10).join('- `'+c+'`' for c in checks)}
## Finish criteria
- Document expected and actual paths, protocol state and failure/recovery evidence.
- Compare with configs/Solution (only a baseline for guided labs).
- Save configs, record progress, and stop nodes before opening the next lab.
""")
        if implemented: (out/"FAULT-SOLUTION.md").write_text("# Instructor — injected fault\n\n"+ "\n".join(f"On {n}: `{' ; '.join(c)}`" for n,c in fault)+"\n\nRestore the corresponding Solution config or reverse the change; verify protocol state and reachability.\n")
    return file
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--router-image",default="vios-router");ap.add_argument("--switch-image",default="viosl2-switch");a=ap.parse_args()
    images={"router":a.router_image,"switch":a.switch_image}
    assert images["router"].startswith("vios-") and images["switch"].startswith("viosl2-")
    meta={x["chapter"]:x for x in json.loads((ROOT/"data/chapters.json").read_text())}
    dest=ROOT/"eve-ng"; labs=[]
    for p in sorted((ROOT/"topologies").glob("Chapter-*.json")):
        t=json.loads(p.read_text());out=dest/"ENCOR"/p.stem
        for variant in ("Configuration","Troubleshooting","Challenge"): labs.append(render(t,meta[t["chapter"]],out,variant,images))
    with zipfile.ZipFile(dest/"CCNP-ENCOR-EVE.zip","w",zipfile.ZIP_DEFLATED) as z:
        for p in labs:z.write(p,p.relative_to(dest))
    advanced=[
        ("OSPF path selection and timer mismatch","OSPF costs and timers","Compare paths before and after cost adjustment; repair adjacency"),
        ("EIGRP redistribution fundamentals","EIGRP and OSPF redistribution","Inspect redistribution metric and route sources; repair missing redistribution"),
        ("iBGP loopback peering","iBGP and IGP reachability","Establish full mesh loopback sessions; repair update-source"),
        ("GRE tunnel troubleshooting","GRE and underlay routing","Ping across tunnel; diagnose invalid tunnel destination"),
        ("IPv4 ACL troubleshooting","ACL order and direction","Restore permitted traffic without removing the entire ACL"),
        ("IP SLA tracking","ICMP probe and tracking","Verify successful probe and track state; restore scheduling"),
        ("Logging and timestamps","Network assurance","Generate a link event and locate it in the buffered log"),
        ("Prefix list and route map","Policy building blocks","Correct prefix-list match and inspect route-map; policy application is a follow-up exercise"),
    ]
    more=[]
    for ch,(title,focus,goal) in enumerate(advanced,30):
        t=json.loads(next((ROOT/"topologies").glob("Chapter-08-*.json")).read_text());t.update(chapter=ch,name=title)
        out=dest/"ENARSI"/f"{ch-29:02d}-{title.replace(' ','-')}"
        for variant in ("Configuration","Troubleshooting","Challenge"): more.append(render(t,{"focus":focus,"goal":goal,"fault_family":goal},out,variant,images))
    with zipfile.ZipFile(dest/"CCNP-ENARSI-EVE.zip","w",zipfile.ZIP_DEFLATED) as z:
        for p in more:z.write(p,p.relative_to(dest))
    print(f"Built {len(labs)+len(more)} UNL files")
if __name__=="__main__":
    main()
    from eve_workbooks import main as workbooks
    workbooks()
