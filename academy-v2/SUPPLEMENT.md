# Supplemental guided tasks (not counted in the 230 importable exercises)

These address objectives that need an external environment, different topology or additional implementation. They are not validated fault snapshots.

| Objective | Exercise | Evidence |
|---|---|---|
| ENCOR 1.1 | Compare two-tier, three-tier and cloud design. Map redundant paths, failure domains, FHRP and SSO to a campus. Explain control-plane switchover vs gateway failover. | Annotated design and failure table |
| ENCOR 1.4 | Given class EF priority 20%, AF bandwidth 30%, default remaining, interpret congestion behavior and distinguish policing from shaping. Use legacy QoS task to inspect counters. | Identify classes and expected treatment, no throughput claim |
| ENCOR 2.1 | Draw VMware Workstation (type 2), EVE guest and nested QEMU; compare with bare-metal hypervisor and virtual switching. | Explain isolation and nested virtualization |
| ENCOR 3.3.d | Compare multicast RPF, IGMPv2/v3, ASM/SSM, PIM sparse/bidirectional and MSDP. Use legacy multicast lab and inspect mroute. | Correct (*,G)/(S,G), RP and RPF interpretation |
| ENARSI 1.8 | Explain BFD rapid detection vs IGP hello timers, asynchronous control and echo mode; use supported IOS-XE if available. | Detection-time calculation and distinction from routing |
| ENARSI 1.9 | Extend named EIGRP into a VRF and use IPv6 address family. Compare stub and SIA detection with EIGRP topology output. | Separate VRF table, neighbor and reasoned SIA diagnosis |
| ENARSI 1.10 | Extend multi-area lab with area 20 beyond area 10 and use a virtual link between ABRs on a non-stub transit area; compare NBMA and point-to-multipoint. | Area 0 continuity, route table and LSDB |
| ENARSI 1.11 | Extend BGP using address-family ipv6 unicast, activate neighbors, advertise IPv6 loopbacks, use peer groups and route refresh. For VRF isolate peers with VRF-Lite. | IPv6 BGP summary and RIB, independent VRF |
| ENARSI 2.3 | Extend single-hub DMVPN with an IPsec profile; choose lab-only credentials and compatible transform; inspect IKE/IPsec/NHRP and spoke-to-spoke. | SA counters and tunnel ping; exact image support required |
| ENARSI 3.2 | Extend ACL with a periodic time-range and test at two lab clock times; never modify production clock. | ACL counters before/after and intended policy |
| ENARSI 4.1 | Configure SCP or TFTP to a private lab server, compare authentication and transport; never send sensitive configuration to public servers. | Successful transfer and file integrity, no secrets |
| ENARSI 4.4 | Extend DHCP relay to IPv6 using an IOS-XE or Linux client/server; compare SLAAC, stateful DHCPv6 and stateless options. | IPv6 lease, router advertisement and relay evidence |
| ENARSI 4.6 | Compare NetFlow v9/IPFIX templates, exporter and collector; use private Linux collector and supported IOS-XE monitor. | Sample flow fields and counters |
| ENCOR 4.5/6.4 | Use Cisco DevNet sandbox to interpret device health, AI-powered troubleshooting workflow, and controller API response. | Read-only query output and incident analysis |

For additional theory, use the official cert guide and current Cisco exam topics. These exercises are intentionally not presented as ready-to-boot working labs.
