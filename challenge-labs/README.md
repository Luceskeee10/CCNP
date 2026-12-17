# Multi-technology challenge track

Original practice inspired by the configuration and troubleshooting approach of [101 CCNP Labs](https://www.howtonetwork.org/101-ccnp-labs/). These are not copies of its lab workbooks or official exam questions. Use this track after basic protocol exercises.

## Start now

1. [Download the EVE-NG import ZIP](CCNP-Challenges.zip) using Download raw file. Import the ZIP without extracting in EVE-NG. The archive contains eight UNL files under CCNP-Challenges.
2. Open one Configuration lab at a time; check Startup-configs, start nodes and set VPCS addresses as shown in the workbook. Use the paired Troubleshooting lab afterwards. Stop all devices before opening another.
3. If startup config did not load, the corresponding console-ready CLI is included under each lab's configs folder. Check image folder names against /opt/unetlab/addons/qemu (vios-router, viosl2-switch). See [installation](../eve-ng/INSTALLATION.md).
4. Keep SOLUTIONS and troubleshooting configs closed until finished. Record failed and passing checks, actual command output, repair order, time and image version in [progress.csv](progress.csv).

| Lab | Topics | Level |
|---|---|---|
| [C01 Campus](C01-Campus/README.md) | Rapid-PVST, LACP, VLAN, edge protection | ENCOR |
| [C02 OSPF/BGP](C02-OSPF-BGP/README.md) | OSPF, eBGP, iBGP, next hop, default | ENCOR / ENARSI |
| [C03 Redistribution](C03-Redistribution/README.md) | EIGRP, OSPF, tags, route maps | ENARSI |
| [C04 Assurance](C04-Assurance-ACL/README.md) | OSPF, IP SLA, tracking, ACL | ENCOR / ENARSI |

For topic-specific progression use [Academy 2.0](../academy-v2/README.md): basic configuration, advanced chapter exercises, troubleshooting and then these combined cases. [Official blueprint references](../validation/SOURCES.md). This adds four scenario pairs, not 101 new labs. No live boot, parser or forwarding validation has been performed. ZIP uses stored entries and repository image names. EVE import and command support remain to be checked. All topologies are isolated, maximum four network devices plus a VPCS host (campus three switches and two hosts).
