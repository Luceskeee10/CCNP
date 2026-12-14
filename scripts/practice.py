"""Build the standalone chapter track from the repository root."""

import difflib
import sys
from io import BytesIO

sys.path.insert(0, "tools")
import xml.etree.ElementTree as ET
import zipfile
from copy import deepcopy
from pathlib import Path

import academy_v2 as a


def begin(t):
    global track, index, z
    track = t
    index = []
    z = zipfile.ZipFile("eve-ng/CCNP-" + t + "-EVE.zip", "w", zipfile.ZIP_DEFLATED)


def finish():
    z.close()
    Path(track, "README.md").write_text(
        "# "
        + track
        + " practice\n\n[Package](../eve-ng/CCNP-"
        + track
        + "-EVE.zip) · [Setup and sources](../validation/SOURCES.md)\n\n"
        + "\n".join(index)
        + "\n"
    )


def start(name, ref, k="diamond"):
    global title, refs, kind, o, nodes, links, base, ips, pc, c, F
    title, refs, kind = name, ref, k
    o = len(index) + 1 + (100 if track == "ENARSI" else 0)
    nodes, links, base, ips, pc = a.baseline(k, o)
    c = deepcopy(base)
    F = []


def N(i):
    return ("SW" if kind == "switch" else "XE" if kind == "xe" else "R") + str(i)


def put(i, *cmd):
    c[N(i)].extend(cmd)


def M(i, m, *cmd):
    put(i, *a.mode(m, *cmd))


def I(i, p, *cmd):
    M(i, "interface " + ("Gi0/" + str(p) if type(p) == int else p), *cmd)


def f(i, x, y):
    F.append((N(i), x, y))


def L(i):
    return f"172.16.{o}.{i}"


def A(j, i):
    return f"10.{o}.{j}.{i}"


def O():
    a.ospf(c, o)


def run(fn):
    fn(c, o, links, ips)


def emit(task, tests, more="", cap=False):
    num = len(index) + 1
    d = Path(track) / f"Chapter-{num:02}"
    d.mkdir(parents=True, exist_ok=True)
    index.append(f"{num}. [{title}]({d.name}/README.md) · {refs}")
    header = f"# {track} {num:02} · {title}\n\n[Cisco objectives](../../validation/SOURCES.md) · {refs}\n\n"
    bad = deepcopy(c)
    for n, x, y in F:
        s = "\n".join(bad[n])
        assert s.count(x) == 1, (title, n, x, s)
        bad[n] = s.replace(x, y).splitlines()
    assert bad != c != base and (track == "ENCOR" or len(F) >= 2)

    def write(file, s):
        (d / file).write_text(s + "\n")

    rows = links
    svg = '<svg xmlns="http://www.w3.org/2000/svg" width="760" height="420"><rect width="100%" height="100%" fill="#102339"/>'
    for j, (u, p, v, q) in enumerate(rows):
        y = 43 + 64 * j
        svg += f'<path d="M170 {y}H590" stroke="#52dbbc" stroke-width="3"/>'
        for x, t in [
            (110, u),
            (650, v),
            (253, a.devif(u, p).replace("GigabitEthernet", "Gi")),
            (507, a.devif(v, q).replace("GigabitEthernet", "Gi")),
        ]:
            svg += f'<rect x="{x - 55}" y="{y - 20}" width="110" height="40" rx="8" fill="#204866"/><text x="{x}" y="{y + 6}" fill="white" text-anchor="middle" font-family="sans-serif" font-size="17">{t}</text>'
    write("Topology.svg", svg + "</svg>")
    write("IP-Addressing.md", header + "\n".join(a.plan(nodes, links, ips, pc, base)))
    write(
        "README.md",
        header
        + ("[Integrated challenge](Integrated-Challenge.md)\n\n" if cap else "")
        + "![Port pairs](Topology.svg)\n\n[Interfaces](IP-Addressing.md) · [Build](Configuration.md) · [Incident](Troubleshooting.md) · [Answer key](Solutions.md)\n\n"
        + task
        + "\n\n"
        + more,
    )
    variants = [("Configuration", base), ("Troubleshooting", bad)]
    if cap:
        outage = deepcopy(bad)
        outage["R2"] += a.sub("Gi0/1", "shutdown")
        variants.append(("Integrated-Challenge", outage))
        why = "Additional challenge repair on R2 — restore Gi0/1 with no shutdown. Verify bidirectional reachability before retesting monitoring or failover."
    else:
        why = ""
    for mode, cfg in variants:
        name = f"{track}-{num:02}-{mode}"
        intro = (
            "Build from the interface baseline."
            if cfg is base
            else "The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services."
        )
        write(
            mode + ".md",
            header
            + f"Open **{name}**. "
            + intro
            + "\n\n[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)\n\n## Service order\n\n"
            + task
            + (
                " Restore every physical transit and prove service through a second maintenance event."
                if mode == "Integrated-Challenge"
                else ""
            )
            + "\n\n## Acceptance tests\n\n"
            + tests
            + "\n\n"
            + more
            + (
                "\n\nRecord control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test."
                if track == "ENARSI"
                else ""
            ),
        )
        with BytesIO() as path:
            a.unl(
                path,
                name,
                nodes,
                links,
                cfg,
                "vios-router",
                "viosl2-switch",
                "c8000v-17.06.03",
            )
            root = ET.fromstring(path.getvalue())
            root.set("author", "CCNP Practice")
            root.set("description", title)
            # A fixed ZIP timestamp makes identical builds byte-stable.
            entry = zipfile.ZipInfo(f"Practice-{track}/{name}.unl")
            entry.create_system = 3
            z.writestr(
                entry,
                ET.tostring(root, encoding="utf-8", xml_declaration=True),
                compress_type=zipfile.ZIP_DEFLATED,
            )
    diff = "".join(
        "".join(
            difflib.unified_diff(
                a.cli(bad[n]).splitlines(True),
                a.cli(c[n]).splitlines(True),
                n + " incident",
                n + " target",
            )
        )
        for n in c
    )
    write(
        "Solutions.md",
        header
        + why
        + "\n\n## Repair guide\n\nRemove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.\n\n~~~diff\n"
        + diff
        + "~~~\n\n## Clean build from Configuration\n\nEnter global configuration mode on each listed node.\n\n"
        + "".join(
            f"### {n}\n\n~~~ios\n" + a.cli(c[n][len(base[n]) :]) + "~~~\n\n"
            for n in c
            if c[n] != base[n]
        )
        + "## Expected evidence\n\n"
        + tests,
    )


begin("ENCOR")
start("Packet forwarding", "3.2.a / 4.1 · CEF extension")
O()
put(
    1,
    f"ip route 172.16.{o}.0 255.255.255.0 Null0",
    f"ip route {L(4)} 255.255.255.255 {A(1, 2)}",
)
f(1, A(1, 2), "Null0")
emit(
    f"Install OSPF 1 area 0 across the diamond including loopbacks. Discard unused 172.16.{o}.0/24 destinations while pinning R4 Lo0 via R2 on R1.",
    f"On R1 compare show ip route {L(4)} and show ip cef {L(4)} detail. Expect the static /32 via R2. Ping {L(4)} source Lo0 succeeds. Repeat for {L(99)} and explain the drop using longest prefix match.",
)
start("Root election and convergence", "3.1.c", "switch")
for i in range(1, 4):
    put(
        i, "spanning-tree mode rapid-pvst", f"spanning-tree vlan 10 priority {i * 4096}"
    )
f(1, "priority 4096", "priority 32768")
emit(
    "Deploy rapid PVST+. Give SW1, SW2 and SW3 successive VLAN 10 priorities starting at 4096 in steps of 4096.",
    "show spanning-tree vlan 10 identifies SW1 as root and one alternate parallel port on SW2. Ping PC2 from PC1 while disabling the active parallel link. Restore it and record port roles.",
    "Repeat in MST region HQ revision 1 with VLAN 10 in instance 1 on all three switches. Use show spanning-tree mst configuration to compare mappings.",
)
start("Edge and root protection", "3.1.c", "switch")
put(1, "spanning-tree vlan 10 priority 0")
I(1, 3, "spanning-tree portfast", "spanning-tree bpduguard enable")
I(1, 2, "spanning-tree guard root")
I(2, 1, "spanning-tree guard loop")
f(1, "guard root", "guard none")
emit(
    "Keep SW1 root for VLAN 10. Protect its PC edge against incoming BPDUs and its SW3 link against superior roots. Protect SW2 Gi0/1 against lost BPDUs.",
    "show spanning-tree interface gi0/2 detail on SW1 shows root guard. Inspect SW1 Gi0/3 with the same command for PortFast and BPDU Guard. Confirm loop guard on SW2 Gi0/1. No inconsistent ports in steady state.",
)
start("Campus aggregation", "3.1.a–b", "switch")
for i in (1, 2):
    for p in (0, 1):
        I(i, p, "switchport trunk allowed vlan 10,20", "channel-group 1 mode active")
f(
    2,
    "channel-group 1 mode active\nexit\ninterface Gi0/1",
    "channel-group 1 mode passive\nexit\ninterface Gi0/1",
)
f(
    1,
    "channel-group 1 mode active\nexit\ninterface Gi0/1",
    "channel-group 1 mode passive\nexit\ninterface Gi0/1",
)
emit(
    "Bundle both SW1–SW2 trunks as Po1 with both ends initiating LACP. Carry only VLANs 10 and 20 on this bundle.",
    "show etherchannel summary shows Po1(SU) with two P members. Check show interfaces trunk and show lacp neighbor.",
    "Rebuild both ends using PAgP desirable/auto. Verify with show pagp neighbor. Explain why two auto endpoints fail.",
)
start("VRF-Lite static forwarding", "2.2.a", "line")
for i in (1, 2):
    put(i, "ip vrf BLUE", " rd 65000:10", "exit")
    I(i, 0, "ip vrf forwarding BLUE", f"ip address {A(1, i)} 255.255.255.252")
    I(i, "Lo10", "ip vrf forwarding BLUE", f"ip address 192.0.2.{i} 255.255.255.255")
    put(i, f"ip route vrf BLUE 192.0.2.{3 - i} 255.255.255.255 {A(1, 3 - i)}")
f(1, "ip route vrf BLUE", "ip route")
emit(
    "Move R1–R2 Gi0/0 into BLUE RD 65000:10. Preserve link IPs. Create BLUE Lo10 addresses 192.0.2.1 and .2 /32 respectively and reciprocal static routes.",
    "show ip route vrf BLUE lists the remote host. On R1 ping vrf BLUE 192.0.2.2 source Lo10 works. Global lookup must fail.",
)
start("EIGRP feasibility", "3.2.a")
a.eigrp(c, o)
I(1, 1, "delay 50")
f(2, "router eigrp 100", "router eigrp 101")
emit(
    "Run classic EIGRP AS 100 over every routed link and loopback. Set R1 Gi0/1 delay to 500 microseconds.",
    f"R1 show ip eigrp neighbors shows two peers. Compare show ip eigrp topology all-links with show ip route {L(4)}. R2 wins. Test whether R3 reported distance is strictly below feasible distance before removing the primary link.",
)
start("Area boundary", "3.2.b", "line")
run(a.multi)
M(3, "router ospf 1", f"area 10 range 172.16.{o}.0 255.255.255.0")
for i in (1, 2):
    I(i, 0, "ip ospf network point-to-point")
f(
    4,
    "ip ospf 1 area 10\nexit\ninterface Loopback0",
    "ip ospf 1 area 20\nexit\ninterface Loopback0",
)
emit(
    f"Run OSPF 1 with R3–R4 and R4 Lo0 in area 10. Use backbone elsewhere. Summarize area 10 loopbacks to 172.16.{o}.0/24 at R3. Use point-to-point on R1–R2 only.",
    "show ip ospf neighbor shows FULL without DR on R1. R3–R4 elect DR/BDR. On R1 inspect show ip route ospf for an O IA aggregate alongside specific backbone routes.",
)
start("Two external paths", "3.2.c")
a.bgp(c, links, ips, o)
f(1, "remote-as 65002", "remote-as 65102")
emit(
    "Use AS 65000 plus router number. Peer across every router link using interface addresses and advertise each Lo0 /32.",
    f"R1 show ip bgp summary has two established peers. show ip bgp {L(4)} displays two AS paths. Identify the selected path and explain the tie breaker.",
    "For internal peering compare the [iBGP exercise](../../academy-v2/BGP/068-ibgp-configuration.md).",
)
start("Multicast distribution", "3.3.d", "line")
O()
for i in range(1, 5):
    put(i, "ip multicast-routing", "ip pim rp-address " + L(2))
    for p in ([0, 1] if i in (2, 3) else [0]) + ["Loopback0"]:
        I(i, p, "ip pim sparse-mode")
I(4, "Loopback0", "ip igmp join-group 239.10.10.10")
f(3, "interface Gi0/1\n ip pim sparse-mode", "interface Gi0/1\n no ip pim sparse-mode")
emit(
    "Run area 0 on all routers. Deploy sparse mode on transit links and loopbacks with R2 Lo0 as static RP. Make R4 Lo0 join 239.10.10.10.",
    f"R3 show ip pim neighbor lists two peers. On R4 show ip igmp groups includes the join and show ip rpf {L(1)} points to R3. Send repeated multicast pings from R1 Lo0 and inspect show ip mroute for source state.",
    "Requires multicast support. Compare ASM with an SSM receiver specifying its source via IGMPv3.",
)
start("QoS at the WAN edge", "1.4")
put(1, "access-list 110 permit icmp any any")
M(1, "class-map match-all PROBE", "match access-group 110")
put(
    1,
    "policy-map MARK",
    " class PROBE",
    "  set dscp af31",
    "  police 128000 8000 conform-action transmit exceed-action drop",
    " exit",
    "exit",
)
I(1, 2, "service-policy input MARK")
put(
    1,
    "policy-map WAN",
    " class class-default",
    "  shape average 1000000",
    " exit",
    "exit",
)
I(1, 0, "service-policy output WAN")
f(1, "permit icmp", "permit tcp")
emit(
    "Classify PC1 ICMP on R1 ingress as PROBE. Mark AF31 and police to 128 kbps with an 8000-byte burst. Shape Gi0/0 output to 1 Mbps.",
    f"Ping {A(1, 2)} from PC1 after adding a return route on R2 or use {A(1, 1)} as target for ingress only. show policy-map interface Gi0/2 shows matching packets. Check Gi0/0 for the shaping rate.",
    "Feature dependent. Explain why a shaper buffers excess packets and a drop policer does not. Virtual throughput is not a hardware benchmark.",
)
start("PAT and time service", "3.3.a–b")
a.nat(c, o, links, ips, True)
put(2, "ntp master 5")
put(1, "ntp server " + A(1, 2))
f(1, "ip nat outside", "ip nat inside")
emit(
    "Run OSPF area 0. Overload the PC1 subnet on R1 toward R2 using ACL 1. Synchronize R1 with R2 Gi0/0 acting as stratum 5.",
    f"While PC1 pings {A(1, 2)}, show ip nat translations maps its address to {A(1, 1)}. Check show ntp associations for a selected peer after convergence.",
)
start("Protected GRE", "2.2.b")
run(a.crypto)
f(4, "tunnel destination " + L(1), "tunnel destination " + L(2))
emit(
    "Build area 0 underlay and Tunnel0 between R1 and R4 loopbacks with 192.0.2.1 and .2/30. Use the isolated legacy IKEv1 profile in the setup guide.",
    "Ping 192.0.2.2 from R1. Check show interface Tunnel0, show crypto isakmp sa and show crypto ipsec sa. Expect bidirectional encapsulation and decapsulation increments.",
    "Requires crypto support. Use only on disconnected lab segments.",
)
start("Flow visibility and probes", "4.1–4.2 / 4.4")
run(a.flow)
put(1, "logging buffered 16384 informational", "service timestamps log datetime msec")
M(1, "ip sla 1", "icmp-echo " + L(4), "frequency 5")
put(1, "ip sla schedule 1 life forever start-time now")
f(1, "icmp-echo " + L(4), "icmp-echo " + L(99))
emit(
    "Run OSPF area 0. Record IPv4 source, destination, packets and bytes on R1 PC ingress with Flexible NetFlow. Buffer informational messages with milliseconds. Probe R4 Lo0 every five seconds as operation 1.",
    f"PC1 pings {L(4)}. R1 show flow monitor LAB-MON cache lists this pair. show ip sla statistics reports OK. Check show logging after a controlled interface flap.",
    "Use a Flexible NetFlow capable release. No external collector is needed.",
)
start("Device access controls", "5.1 / 5.2.a")
put(
    1,
    "username operator privilege 15 secret LabOnly901",
    "aaa new-model",
    "aaa authentication login OPS local",
    f"access-list 12 permit host {A(1, 2)}",
)
M(
    1,
    "line vty 0 4",
    "login authentication OPS",
    "access-class 12 in",
    "transport input ssh",
)
f(1, "permit host " + A(1, 2), "permit host " + A(2, 2))
emit(
    "Restrict R1 VTY 0–4 to SSH from R2 Gi0/0. Use ACL 12 and a local AAA login list OPS with operator privilege 15 and lab password LabOnly901. Keep console access.",
    "Inspect show access-lists 12 and show running-config | section line vty. Only the R2 address should match. For live login generate RSA keys as described in setup and test from R2 and R3.",
    "Lab only. Inspect additional VTY ranges before allowing any external access.",
)
start("Model-driven management", "4.6 / 6.1–6.3", "xe")
run(a.xe_rest)
f(1, "\nrestconf\n", "\nno restconf\n")
emit(
    "On XE1 enable NETCONF/YANG and RESTCONF over HTTPS, local HTTP authentication and SSH-only VTY 0–4. Use academy.test and labadmin with privilege 15 and lab password LAB-ONLY-PASS.",
    "Complete RSA setup. Check show platform software yang-management process and show ip http server status. From a connected management host verify NETCONF hello on TCP 830 and HTTP 200 on GET /restconf/data/ietf-interfaces:interfaces with Accept application/yang-data+json.",
    "Optional C8000V pair. Use the Python exercise in the setup guide to parse the response. A management client needs a route to XE1.",
)
start("Redundant campus gateway", "1.1 / 3.3.c", "lan")
a.fhrp(c, o, links, ips, "standby")
f(1, "priority 110", "priority 90")
f(2, "standby 10 ip", "standby 11 ip")
emit(
    "Deploy HSRP group 10 on VLAN 10 with virtual host .254, priorities 110/100 on R1/R2 and preemption. Route each remote Lo0 via the dedicated transit.",
    f"show standby brief identifies R1 active and R2 standby. From PC1 ping {L(2)} before and after shutting R1 Gi0/0. Restore it and time recovery.",
    "Draw the collapsed core and identify the remaining single switch failure. Contrast gateway failover with SSO. Repeat using VRRP group 10 and show vrrp brief.",
    True,
)
start("Remote port analysis", "4.3", "switch")
for i in (1, 2, 3):
    M(i, "vlan 90", "remote-span")
M(1, "interface Gi0/1", "shutdown")
put(
    1,
    "monitor session 1 source interface Gi0/3 both",
    "monitor session 1 destination remote vlan 90",
)
put(
    3,
    "monitor session 1 source remote vlan 90",
    "monitor session 1 destination interface Gi0/2",
)
f(1, "source interface Gi0/3", "source interface Gi0/1")
emit(
    "Mirror both directions of PC1 traffic to the PC2 analyzer port using RSPAN 90 and session 1. Disable the spare SW1 Gi0/1 trunk.",
    "show monitor session 1 on SW1 and SW3 should connect the PC1 edge through VLAN 90 to the analyzer. Check show interfaces trunk. Generate ARP from PC1 and capture on the PC2 link using EVE.",
    "Requires RSPAN support. PC2 cannot forward normally as a destination. For local SPAN remove session 1 and mirror SW1 Gi0/3 to the disconnected spare Gi0/1 after isolating its far end.",
)
start("Inter-VLAN routing", "3.1.a / 3.2 · routing extension", "lan")
for p in (0, 1):
    c["SW1"] += a.sub(
        "Gi0/" + str(p),
        "switchport trunk encapsulation dot1q",
        "switchport mode trunk",
        "switchport trunk allowed vlan 10,20",
    )
c["SW1"] += a.sub("Gi0/3", "switchport access vlan 20")
for i in (1, 2):
    I(i, 0, "no ip address")
    for v, b in [(10, 192), (20, 172)]:
        ip = f"{b}.168.{o}.{i}" if v == 10 else f"172.20.{o}.{i}"
        I(
            i,
            "Gi0/0." + str(v),
            "encapsulation dot1Q " + str(v),
            "ip address " + ip + " 255.255.255.0",
        )
f(1, "encapsulation dot1Q 20", "encapsulation dot1Q 30")
emit(
    f"Configure both router trunks for VLANs 10 and 20 only. Use matching subinterface IDs and host numbers 1 and 2 in 192.168.{o}.0/24 and 172.20.{o}.0/24. Move PC2 to VLAN 20.",
    f"Use PC1 gateway 192.168.{o}.1 and PC2 address 172.20.{o}.12/24 gateway 172.20.{o}.1 instead of the baseline. Ping PC2 from PC1. Verify show interfaces trunk and show ip route connected on R1.",
)
start("MST region and load sharing", "3.1.c", "switch")
for i in (1, 2, 3):
    M(
        i,
        "spanning-tree mst configuration",
        "name HQ",
        "revision 1",
        "instance 1 vlan 10",
        "instance 2 vlan 20",
    )
    put(i, "spanning-tree mode mst")
put(1, "spanning-tree mst 1 priority 4096")
put(2, "spanning-tree mst 2 priority 4096")
f(3, "revision 1", "revision 2")
emit(
    "Create MST region HQ revision 1. Map VLAN 10 to instance 1 and VLAN 20 to instance 2. Make SW1 and SW2 respective roots using priority 4096.",
    "Compare show spanning-tree mst configuration on all switches. Expect identical mappings and revision. Verify instance roots using show spanning-tree mst 1 and show spanning-tree mst 2. Confirm PC connectivity.",
)
start("VRRP and routed failover", "3.3.c", "lan")
a.fhrp(c, o, links, ips, "vrrp")
f(2, "priority 100", "priority 120")
emit(
    "Deploy VRRP group 10 on VLAN 10 with virtual host .254, priorities 110/100 on R1/R2 and preemption. Route each remote Lo0 via the dedicated transit.",
    f"show vrrp brief shows R1 master. PC2 ping {L(2)} should recover after disabling R1 Gi0/0. Restore and verify preemption.",
)
start("Static translation", "3.3.b")
run(a.nat)
f(1, "static " + A(5, 2), "static " + A(5, 1))
emit(
    "Use OSPF area 0. Provide a one-to-one translation for PC1 to 198.51.100.10 via R1 Gi0/0. Route that address back from R2 using a static host route.",
    "From R2 Gi0/0 ping 198.51.100.10. On R1 show ip nat translations maps the public address to PC1. Verify both interfaces with show ip nat statistics.",
)
start("Internal BGP mesh", "3.2.c · iBGP extension")
O()
a.bgp(c, links, ips, o, True)
I(4, "Lo10", "ip address 198.51.100.4 255.255.255.255")
M(4, "router bgp 65000", "network 198.51.100.4 mask 255.255.255.255")
f(1, "neighbor " + L(4) + " remote-as 65000", "neighbor " + L(4) + " remote-as 65001")
emit(
    "Use area 0 for transit and Lo0. Establish full mesh iBGP AS 65000 over Lo0. Originate each Lo0 and advertise R4 Lo10 198.51.100.4/32 exclusively in BGP.",
    "On R1 show ip bgp summary has three peers. show ip route 198.51.100.4 reports an internal BGP route. Explain why other clients cannot relay it in a plain mesh.",
)
finish()
begin("ENARSI")
start("Named EIGRP branch", "1.5 / 1.9")
run(a.enamed)
for i in (1, 2):
    put(
        i,
        "key chain WAN",
        " key 1",
        "  key-string LabOnly112",
        " exit",
        "exit",
        "router eigrp ACADEMY",
        " address-family ipv4 unicast autonomous-system 100",
        "  af-interface Gi0/0",
        "   authentication mode md5",
        "   authentication key-chain WAN",
        "  exit-af-interface",
        " exit-address-family",
        "exit",
    )
I(1, 1, "delay 50")
put(
    1,
    "router eigrp ACADEMY",
    " address-family ipv4 unicast autonomous-system 100",
    "  topology base",
    "   variance 2",
    "  exit-af-topology",
    " exit-address-family",
    "exit",
)
put(
    4,
    "router eigrp ACADEMY",
    " address-family ipv4 unicast autonomous-system 100",
    "  eigrp stub connected summary",
    "  network 192.0.2.0 0.0.0.255",
)
for p in (0, 1):
    put(
        4,
        f"  af-interface Gi0/{p}",
        "   summary-address 192.0.2.0 255.255.255.0",
        "  exit-af-interface",
    )
put(4, " exit-address-family", "exit")
for j, h in [(10, 1), (11, 129)]:
    I(4, "Loopback" + str(j), f"ip address 192.0.2.{h} 255.255.255.128")
f(2, "LabOnly112", "LabOnly113")
f(1, "variance 2", "variance 1")
emit(
    "Use ACADEMY IPv4 AS 100 across the diamond including loopbacks. Authenticate R1–R2 with WAN key 1 MD5 LabOnly112. Make R4 a connected/summary stub. Aggregate its Lo10 and Lo11 (192.0.2.1 and .129 /25) on both uplinks. Set R1 Gi0/1 delay 50 units and variance 2.",
    "On R1 show ip eigrp neighbors lists two peers. Inspect show ip eigrp topology all-links and show ip route 192.0.2.0. Expect /24 only. Calculate eligibility using RD < FD and metric within variance. Confirm stub flag on R2 with show ip eigrp neighbors detail.",
    "Named mode required. Compare installed paths with variance 1 after convergence. Record values from your image.",
)
start("NSSA translation", "1.10.b–d", "line")
run(lambda c, o, l, i: a.multi(c, o, l, i, nssa=True))
put(4, "ip route 198.51.100.4 255.255.255.255 Null0")
M(4, "router ospf 1", "redistribute static subnets")
f(3, "area 10 nssa", "area 10 stub")
f(4, "redistribute static subnets", "no redistribute static")
emit(
    "Use OSPF 1 area 0 through R3 and NSSA 10 on R3–R4 including R4 Lo0. Export R4 static discard host 198.51.100.4.",
    "R3 show ip ospf neighbor has two FULL peers. Compare show ip ospf database nssa-external on R4 with show ip ospf database external on R1. Expect type 7 translated to type 5 and O E2 on R1.",
    "Withdraw the export and convert both sides to stub. Check default injection and explain why the ASBR must stop originating externals.",
)
start("Route reflection and community policy", "1.11.c–e")
run(a.rr)
put(4, "ip bgp-community new-format")
M(4, "route-map COLOR permit 10", "set community 65000:40")
peer = "neighbor " + L(1)
M(4, "router bgp 65000", peer + " send-community", peer + " route-map COLOR out")
put(1, "ip bgp-community new-format", "ip community-list standard GOLD permit 65000:40")
M(1, "route-map IMPORT permit 10", "match community GOLD", "set local-preference 180")
M(1, "router bgp 65000", "neighbor " + L(4) + " route-map IMPORT in")
f(4, "send-community", "send-community extended")
f(2, "remote-as 65000", "remote-as 65011")
emit(
    "Run area 0 underlay and iBGP AS 65000 over Lo0. R1 reflects for three clients. Advertise only R4 Lo10 198.51.100.4/32 in BGP. Mark it 65000:40 outbound. R1 accepts only this community from R4 and assigns local preference 180.",
    "R1 show ip bgp summary has three peers. Check show ip bgp 198.51.100.4 on R1 for community and on R2 for local preference 180, originator and cluster list. Verify reachability to the unchanged next hop.",
    "After policy changes refresh the affected direction with a soft clear. Explain why an established session can deliver zero accepted routes.",
)
start("Mutual redistribution", "1.1–1.4", "line")
a.redistribute(c, o, links, ips, tag=True)
f(2, "O2E permit 20", "O2E deny 20")
f(2, "E2O permit 20", "E2O deny 20")
emit(
    "Place R1–R2 in EIGRP 100 and R2–R4 in OSPF 1 area 0. Include loopbacks and PC network. At R2 export OSPF with seed 10000 100 255 1 1500 and tag 200. Export EIGRP with tag 100 and prevent reentry in both directions.",
    f"R1 show ip route {L(4)} should be D EX with AD 170. R4 show ip route {L(1)} should be O E2 with AD 110. Check show route-map and show ip ospf database external. Ping across domains using loopback sources.",
    "Draw the feedback path if a second redistribution point were added. This single border tests the policies without creating a live loop.",
)
start("PBR and route filtering", "1.2 / 1.3 / 1.6")
run(a.pbr)
put(
    2,
    f"ip prefix-list HIDE seq 5 deny {L(3)}/32",
    "ip prefix-list HIDE seq 10 permit 0.0.0.0/0 le 32",
)
M(2, "router ospf 1", "distribute-list prefix HIDE in")
f(1, "set ip next-hop " + A(2, 2), "set ip next-hop " + A(1, 2))
f(2, "deny " + L(3), "deny " + L(4))
emit(
    "Build area 0. Direct PC1 traffic through R3 via ingress PBR on R1. On R2 suppress only R3 Lo0 from the local OSPF RIB using prefix list HIDE.",
    f"PC1 trace {L(4)} crosses R3. Check show route-map PBR matches. R2 show ip route {L(3)} has no /32 while show ip ospf database router 3.3.3.3 retains the LSA. Confirm R4 Lo0 remains installed.",
)
start("Encrypted single-hub DMVPN", "2.3.a–e", "hub")
run(a.dmvpn)
for i in (1, 3, 4):
    M(
        i,
        "crypto isakmp policy 10",
        "encr aes",
        "hash sha",
        "authentication pre-share",
        "group 14",
    )
    put(i, "crypto isakmp key LAB-ONLY-PSK address 0.0.0.0")
    M(i, "crypto ipsec transform-set LAB-SET esp-aes esp-sha-hmac", "mode transport")
    M(i, "crypto ipsec profile LAB-IPSEC", "set transform-set LAB-SET")
    I(i, "Tunnel0", "tunnel protection ipsec profile LAB-IPSEC")
f(3, "tunnel key 100", "tunnel key 101")
f(4, "LAB-ONLY-PSK", "LAB-ONLY-ALT")
emit(
    "Build area 0 underlay with R1 hub, R3/R4 spokes and R2 transit. Use Lo0 NBMA, Tunnel0 192.0.2.router-number/24, mGRE key 100 and NHRP 100. Protect tunnels using the isolated IKE profile with wildcard peer.",
    "Verify loopback pings first. R1 show dmvpn must show two dynamic peers. Ping 192.0.2.4 from R3 Tunnel0 repeatedly. Check show ip nhrp for direct mapping and show crypto ipsec sa for increasing counters on the spoke pair.",
    "Requires mGRE, NHRP and IPsec. Keep wildcard authentication confined to the isolated topology.",
)
start("MPLS L3VPN", "2.1–2.2 · configuration extension", "line")
for i, p, j, h in [(2, 1, 1, 1), (3, 0, 3, 2)]:
    other = 5 - i
    edge = 1 - p
    put(i, "ip cef", "mpls label protocol ldp", "mpls ldp router-id Loopback0 force")
    M(
        i,
        "router ospf 1",
        f"network {A(2, 0)} 0.0.0.3 area 0",
        f"network {L(i)} 0.0.0.0 area 0",
    )
    I(i, p, "mpls ip")
    M(i, "ip vrf BLUE", f"rd 65000:{i}", "route-target both 65000:10")
    I(i, edge, "ip vrf forwarding BLUE", f"ip address {A(j, 3 - h)} 255.255.255.252")
    ce = 1 if i == 2 else 4
    put(i, f"ip route vrf BLUE {L(ce)} 255.255.255.255 {A(j, h)}")
    put(ce, f"ip route {L(5 - ce)} 255.255.255.255 {A(j, 3 - h)}")
    peer = "neighbor " + L(other)
    put(
        i,
        "router bgp 65000",
        " no bgp default ipv4-unicast",
        " " + peer + " remote-as 65000",
        " " + peer + " update-source Loopback0",
        " address-family vpnv4",
        "  " + peer + " activate",
        "  " + peer + " send-community extended",
        " exit-address-family",
        " address-family ipv4 vrf BLUE",
        "  redistribute static",
        " exit-address-family",
        "exit",
    )
f(3, "route-target both 65000:10", "route-target both 65000:11")
f(2, "remote-as 65000", "remote-as 65001")
emit(
    "Use R2/R3 as adjacent PEs with OSPF 1 area 0 on the core and PE loopbacks only. Run LDP and VPNv4 AS 65000 between PEs. Use BLUE RD 65000:PE-number and RT 65000:10. Exchange static CE Lo0 host routes and configure reciprocal CE statics.",
    f"Check show mpls ldp neighbor, show mpls forwarding-table and show bgp vpnv4 unicast all summary. R2 show ip route vrf BLUE includes {L(4)} but global does not. R1 ping {L(4)} source Lo0 succeeds.",
    "MPLS-capable image required. Adjacent PEs can use implicit null for transport. Explain why a capture may show only the VPN label.",
)
start("Edge and control-plane protection", "3.1–3.3")
run(a.copp)
I(
    1,
    2,
    "ip verify unicast source reachable-via rx",
    "ip access-group 111 in",
    "ipv6 address 2001:DB8:108::1/64",
    "ipv6 traffic-filter EDGE6 in",
)
put(
    1,
    f"access-list 111 permit ip host {A(5, 2)} any",
    "aaa new-model",
    "aaa authentication login VTY local",
    "username ops secret LabOnly901",
)
M(1, "line vty 0 4", "login authentication VTY", "transport input ssh")
M(1, "ipv6 access-list EDGE6", "deny tcp any any eq 23", "permit ipv6 any any")
f(1, "permit ip host", "deny ip host")
f(1, "eq 22", "eq 23")
f(1, "deny tcp any any eq 23", "permit tcp any any eq 23")
emit(
    "Use area 0. On R1 apply strict uRPF and allow only PC1 IPv4 source on Gi0/2. Use 2001:db8:108::1/64 there with inbound IPv6 Telnet denied and other IPv6 allowed. Police SSH to CPU at 64 kbps. Use local VTY AAA with ops / LabOnly901 and SSH only.",
    f"PC1 ping {L(4)} succeeds. Check show ip interface Gi0/2, show access-lists 111 and show ipv6 access-list EDGE6. show policy-map control-plane must classify TCP 22. Confirm VTY login list with show running-config | section line vty.",
    "CoPP depends on platform. For IPv6 TCP testing replace PC1 with an IPv6-capable client. Use console throughout.",
)
start("Branch infrastructure services", "4.2–4.5")
run(a.relay)
put(
    1,
    "logging buffered 16384 informational",
    "snmp-server community LabRead RO 15",
    "access-list 15 permit host " + L(2),
)
M(1, "ip sla 1", "icmp-echo " + L(4), "frequency 5")
put(1, "ip sla schedule 1 life forever start-time now", "track 1 ip sla 1 reachability")
f(1, "helper-address " + L(4), "helper-address " + L(3))
f(1, "icmp-echo " + L(4), "icmp-echo " + L(99))
f(1, "permit host " + L(2), "permit host " + L(3))
emit(
    "Build area 0. Relay PC1 leases to R4 Lo0. Reserve gateway .1. On R1 allow SNMPv2c LabRead RO only from R2 Lo0, buffer 16 KiB informational logs and track R4 Lo0 every five seconds as SLA and track 1.",
    f"Use ip dhcp on PC1 instead of static setup. R4 show ip dhcp binding lists {A(5, 2)}. Check R1 show track 1 for Up, show logging for buffer level and show access-lists 15 for the authorized source.",
    "Polling requires an SNMP client. Use disposable lab credentials only.",
)
start("Dual-domain branch outage", "1.4 / 1.9 / 1.10 / 4.5", "line")
a.redistribute(c, o, links, ips, tag=True)
M(1, "ip sla 7", "icmp-echo " + L(4), "frequency 10")
put(1, "ip sla schedule 7 life forever start-time now", "track 7 ip sla 7 reachability")
f(1, "router eigrp 100", "router eigrp 101")
f(3, "router ospf 1", "router ospf 1\n passive-interface Gi0/1")
f(2, "E2O permit 20", "E2O deny 20")
f(1, "icmp-echo " + L(4), "icmp-echo " + L(99))
emit(
    "Restore the branch in 40 minutes. Use EIGRP 100 R1–R2 including PC1, OSPF 1 area 0 R2–R4 and all Lo0s. At R2 export EIGRP with tag 100 and OSPF with tag 200 and seed 10000 100 255 1 1500. Block returning tags. Track R4 Lo0 from R1 every ten seconds with SLA 7.",
    f"Confirm one R1 EIGRP peer and two R3 FULL neighbors. Inspect show ip protocols and show route-map on R2. PC1 ping {L(4)} succeeds in both steady state and after restoring a transit flap. R1 show track 7 returns Up.",
    "Distinguish a missing return route from a false monitoring alarm. Submit a timeline with evidence for each dependency.",
    True,
)
start("Backbone repair and filtering", "1.10.c / 1.3", "line")
for i in range(1, 5):
    M(i, "router ospf 1", "router-id " + ".".join([str(i)] * 4))
    I(i, "Loopback0", "ip ospf 1 area " + ("20" if i == 4 else "0" if i < 3 else "10"))
for i, p, v in [(1, 0, 0), (2, 0, 0), (2, 1, 10), (3, 0, 10), (3, 1, 20), (4, 0, 20)]:
    I(i, p, "ip ospf 1 area " + str(v))
for i, peer in [(2, "3.3.3.3"), (3, "2.2.2.2")]:
    M(i, "router ospf 1", "area 10 virtual-link " + peer)
I(4, "Loopback20", "ip address 192.0.2.20 255.255.255.255", "ip ospf 1 area 20")
put(
    3,
    "ip prefix-list EXPORT deny 192.0.2.20/32",
    "ip prefix-list EXPORT permit 0.0.0.0/0 le 32",
)
M(3, "router ospf 1", "area 20 filter-list prefix EXPORT out")
f(2, "virtual-link 3.3.3.3", "virtual-link 4.4.4.4")
f(3, "EXPORT deny", "EXPORT permit")
emit(
    "Use OSPF 1 with repeated-digit router IDs. Assign successive transit links areas 0, 10 and 20. Put Lo0s in areas 0,0,10,20 respectively. Bridge R2 and R3 through normal area 10 with a virtual link. Suppress only R4 Lo20 192.0.2.20/32 from area 20 exports.",
    f"R2 show ip ospf virtual-links indicates adjacency with 3.3.3.3. R1 show ip route {L(4)} shows O IA. R3 retains 192.0.2.20 while R1 must lack its type 3 LSA. Explain why testing the filter before restoring area 0 is inconclusive.",
)
start("IPv6 routing incident", "1.10.a–b")
run(a.osp6)
for i in (2, 3):
    f(
        i,
        "interface GigabitEthernet0/1\n ipv6 address 2001:db8:112:"
        + str(i + 1)
        + "::1/64\n ipv6 ospf 10 area 0",
        "interface GigabitEthernet0/1\n ipv6 address 2001:db8:112:"
        + str(i + 1)
        + "::1/64\n ipv6 ospf 10 area 1",
    )
emit(
    "Enable IPv6 forwarding and OSPFv3 process 10 area 0 with repeated-digit router IDs. Use 2001:db8:112:100::N/128 for router N Lo0. Number router links in table order from 1 using 2001:db8:112:link::/64 with ::1 on left and ::2 on right.",
    "R4 show ipv6 ospf neighbor lists two FULL peers. Check show ipv6 route ospf for R1 Lo0. Ping 2001:db8:112:100::1 from R4 Lo0. Disable one R4 uplink at a time and verify continued delivery.",
)
finish()
