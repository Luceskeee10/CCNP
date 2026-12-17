# CCNP Enterprise | EVE-NG practice

**[ENCOR 350-401](ENCOR/README.md)** · **[ENARSI 300-410](ENARSI/README.md)** · [Setup, sources and limitations](validation/SOURCES.md) · [Offline results](validation/results.txt)

Start with the configuration workbook, then open the independent troubleshooting lab on the same address plan. Keep Solutions closed until you have recorded your evidence. Integrated challenges are in ENCOR 16 and ENARSI 10.

| Track | Chapters | Configuration | Troubleshooting | Integrated | EVE import |
|---|---:|---:|---:|---:|---|
| ENCOR | 22 | 22 | 22 | 1 | [45 labs](eve-ng/CCNP-ENCOR-EVE.zip) |
| ENARSI | 12 | 12 | 12 | 1 | [25 labs](eve-ng/CCNP-ENARSI-EVE.zip) |

The packages use repository image names. Live EVE validation is pending. VPCS setup is manual. Check the optional XE dependency before starting ENCOR 15.

## Start here: Multi-technology challenge labs

**[Open the new challenge track](challenge-labs/README.md)** | [Download EVE-NG ZIP](challenge-labs/CCNP-Challenges.zip)

Four original combined scenarios, eight pre-wired labs: campus switching, OSPF/BGP, redistribution and assurance/ACL. Each scenario has a clean configuration variant, a separate injected-fault variant, an English workbook, addressing, CLI fallback, acceptance tests and separate solutions. Live validation is pending.

## Academy 2.0

**[Open the new Academy 2.0](academy-v2/README.md)** · [230 exercise catalog](academy-v2/LAB-CATALOG.md) · [Blueprint coverage](academy-v2/BLUEPRINT.md)

230 new English exercises with 121 injected-fault variants, including 30 timed replays and 10 capstones, using lightweight prebuilt EVE-NG topologies. Guided and feature-dependent exercises are marked. See the validation guide for live-test requirements.

## Original chapter-based track (111 legacy exercises)

The original 111 exercises remain available for revision. Wireless chapters 17–21 are optional enrichment, not part of ENCOR v1.2.

## Legacy setup

1. Start EVE-NG and verify IOSv and IOSvL2.
2. Download the [ENCOR import ZIP](eve-ng/Legacy-ENCOR.zip) or [ENARSI import ZIP](eve-ng/Legacy-ENARSI.zip) using GitHub's Download raw file option.
3. In EVE-NG, select **Import lab**, then select the ZIP without extracting it.
4. Open one lab, start the nodes, check **Startup-configs**, and apply the VPCS configurations.
5. Open the [complete lab catalog with all 111 task workbooks](eve-ng/LAB-CATALOG.md). Select the chapter and lab variant. All relevant IP addresses, interfaces, objectives, scenarios and verification criteria are on the task page.

| Package | Topics | UNL files |
|---|---:|---:|
| ENCOR | 29 | 87 |
| ENARSI extension | 8 | 24 |
| Total | 37 | 111 |

Each folder includes a prebuilt topology, SVG network diagram, interface mapping, configuration files and three exercise variants. Configuration and Challenge start with a baseline configuration; Troubleshooting contains an injected fault for supported scenarios. Other scenarios are explicitly guided exercises rather than preconfigured fault snapshots. This does not guarantee full exam coverage.

## Image profile

| Role | EVE folder name | Template |
|---|---|---|
| Router | vios-router | vios |
| Switch | viosl2-switch | viosl2 |
| Host | Built-in VPCS | vpcs |
| IOS-XE advanced practice (optional) | c8000v-17.06.03 | c8000v |
| IOS-XE alternative (optional) | csr1000vng-universalk9.17.03.05 | csr1000vng |

The ZIPs use lightweight IOSv/IOSvL2 images to suit a 32 GB laptop and remain within seven network devices per lab. Use legally obtained images. CSR and Catalyst are optional manual replacements for individual IOS-XE exercises; their interface names differ. No vendor images are included.

- [Installation and import guide](eve-ng/INSTALLATION.md)
- [ENCOR progress tracker](tracking/progress.csv)
- [ENARSI progress tracker](eve-ng/ENARSI-progress.csv)
- [Complete lab catalog](eve-ng/LAB-CATALOG.md)
- [Final capstone](FINAL-CAPSTONE.md)
- [Study plan](docs/PLANNING.md)
- [Troubleshooting workflow](docs/TROUBLESHOOTING.md)
- [Image compatibility](docs/IMAGE_COMPATIBILITY.md)

## Status and limitations

XML, links, configuration encoding and ZIP structure have been validated offline. The labs have not been started on a live EVE-NG server; verify startup configurations and image-specific CLI support. VPCS IP addresses must be set manually. Wireless RF/roaming, actual SD-Access/SD-WAN and certain security and automation features require additional appliances or sandboxes. The ENARSI extension is a foundational set, not a complete ENARSI course.
