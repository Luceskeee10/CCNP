# Blueprint Coverage — ENCOR v1.2 / ENARSI v1.1

Reviewed against Cisco's published objectives (December 2026). IDs in the catalog are direct mappings to the intended objective, not a claim of complete coverage. Recheck versions when scheduling the exam.

| ENCOR domain | Weight | Academy 2.0 practice | Remaining dependency / gaps |
|---|---:|---|---|
| 1 Architecture | 15% | Legacy campus architecture and QoS; VPN fabric design | SSO, cloud design, controller workflows, QoS interpretation; use supplementary worksheet |
| 2 Virtualization | 10% | VRF, GRE/IPsec, VXLAN/LISP interpretation | Hypervisors and virtual switching interpretation, real fabric requires external environment |
| 3 Infrastructure | 30% | Trunks/DTP, LACP/PAgP/static channels, RSTP/MST, OSPFv2/v3, eBGP, PBR, NAT/PAT, FHRP, NTP/PTP | Legacy multicast; RPF, IGMP, SSM, bidir, MSDP interpretation; OSPF filtering and more network types |
| 4 Assurance | 10% | IP SLA, SNMPv3, Flexible NetFlow, debug, log, SPAN design, Catalyst Center and IOS-XE NETCONF/RESTCONF | External collector, supported SPAN hardware, true controller; live confirmation |
| 5 Security | 20% | ACL, SSH, AAA, CoPP, IPv6 ACL, uRPF, TrustSec/MACsec and API security | Server-backed RADIUS/TACACS+, actual hardware security features; additional theory |
| 6 Automation and AI | 15% | Python, JSON, YANG, EEM, RESTCONF, NETCONF, Ansible, controller API interpretation | Actual controller APIs via Cisco sandbox; AI-enabled workflows interpretation |

| ENARSI domain | Weight | Academy 2.0 practice | Remaining dependency / gaps |
|---|---:|---|---|
| 1 Layer 3 | 35% | AD, route maps, tags, separate-domain redistribution, summary, PBR, VRF, EIGRP named/classic/IPv6/stub/variance/authentication, OSPF types/stub/NSSA/authentication/v3, BGP policies/RR/multihop | BFD theory; EIGRP SIA and VRF, OSPF virtual links/NBMA, MP-BGP IPv6/VRF, route-refresh and peer groups need additional practice |
| 2 VPN | 20% | GRE, mGRE/NHRP, spoke registration, IPsec-protected GRE, MPLS/LDP, L3VPN design | Integrated DMVPN with IPsec, complete MPLS VPN dataplane require further build/test |
| 3 Security | 20% | AAA, IPv4/IPv6 ACL, uRPF, CoPP, IPv6 first-hop security | Time-based ACL and server-backed AAA, specific platform feature constraints |
| 4 Services | 25% | SSH, SNMPv3, logging, DHCPv4 relay/server, SLA/tracking, FNF, Catalyst Center | IPv6 DHCP, SCP/TFTP, IPFIX, SNMPv2c, jitter probes, telemetry; external collectors |

## Sources

- [ENCOR v1.2 official topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/350-401-ENCORE-v1.2.pdf)
- [ENCOR course and wireless exclusion](https://www.cisco.com/site/us/en/learn/training-certifications/training/courses/encor.html)
- [ENARSI official topics](https://learningcontent.cisco.com/documents/300-410-ENARSI-v1.1.7-2025.pdf)
- [ENARSI course](https://www.cisco.com/site/us/en/learn/training-certifications/training/courses/enarsi.html)
- [Cisco IOSv capabilities](https://developer.cisco.com/docs/modeling-labs/iosv/)
- [Cisco IOSvL2 capabilities](https://developer.cisco.com/docs/modeling-labs/iosvl2/)
- [Catalyst 8000V capabilities](https://developer.cisco.com/docs/modeling-labs/cat-8000v/)
- [Cisco performance-based lab items](https://blogs.cisco.com/learning/new-performance-based-lab-exam-items-build-opportunities)
- [Cisco DevNet Sandboxes](https://developer.cisco.com/docs/sandbox/)
