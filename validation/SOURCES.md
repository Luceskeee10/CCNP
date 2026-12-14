# Practice guide and evidence limits

## Sources reviewed 14 December 2026

* [Cisco ENCOR 350-401 v1.2](https://learningcontent.cisco.com/documents/marketing/exam-topics/350-401-ENCORE-v1.2.pdf) — architecture 15%, virtualization 10%, infrastructure 30%, assurance 10%, security 20%, automation and AI 15%.
* [Cisco ENARSI 300-410 v1.1](https://learningcontent.cisco.com/documents/300-410-ENARSI-v1.1.7-2025.pdf) — Layer 3 35%, VPN 20%, infrastructure security 20%, infrastructure services 25%.
* [EVE supported images](https://www.eve-ng.net/index.php/documentation/supported-images/) lists Cisco vIOS L3, vIOS L2 and Catalyst 8000v. A listed family does not certify individual features or boot behavior.

Chapter numbers are local. Objective references use the track PDF. ENCOR 3.2.c targets directly connected eBGP. The iBGP exercise extends it toward ENARSI 1.11. ENCOR 1.4 asks for interpretation, 3.3.d for description and ENARSI 2.1–2.2 for description. Building these services is additional practice. CEF, inter-VLAN routing and static forwarding are foundations. This collection addresses selected objectives and does not claim exhaustive exam coverage. See [additional scenarios](../academy-v2/SUPPLEMENT.md) and [coverage notes](../academy-v2/BLUEPRINT.md).

## Import and resource planning

Use the chapter index to choose a workbook. Download its track ZIP as raw data, use EVE Import and open the matching name under Practice-ENCOR or Practice-ENARSI. Start one topology at a time in an isolated environment. The two variants share an address plan for comparison. Documentation networks and overlay addresses can recur in disconnected labs. Never bridge these labs together.

| Repository image folder | Template | Interfaces | Requested RAM / vCPU per node |
|---|---|---|---|
| vios-router | vios | Gi0/0 onward | 512 MiB / 1 |
| viosl2-switch | viosl2 | Gi0/0 onward | 1024 MiB / 1 |
| c8000v-17.06.03 | c8000v | Gi1 onward | 4096 MiB / 2 |

These are names from the existing repository. Compare them with /opt/unetlab/addons/qemu on the target server. Only ENCOR 15 uses the 8 GiB XE pair. No vendor images are distributed. Verify Startup-configs before boot. Apply the chapter VPCS commands manually, respecting DHCP and gateway overrides. Use fresh imports for retries or wipe only disposable node state after saving your work. The CLI blocks in Solutions are additions to the clean configuration variant. For incidents use the diff and repair in place.

## Management and crypto

For SSH configure a lab domain if absent, generate a fresh RSA key with crypto key generate rsa modulus 2048 and select ip ssh version 2. Verify show ip ssh. Keep console access. For XE verify HTTPS and YANG services after key generation. For NETCONF use an SSH subsystem client on port 830. Check the advertised capabilities before requesting a module. For RESTCONF validate the device certificate using the lab trust store and save the interface response as interfaces.json. Run this local parsing exercise and then remove the top-level namespace in a copy. Explain the resulting KeyError and distinguish it from an HTTP 401 or 403.

~~~python
import json
from pathlib import Path
data = json.loads(Path("interfaces.json").read_text())
for row in data["ietf-interfaces:interfaces"]["interface"]:
    print(row["name"], row.get("enabled", "unspecified"))
~~~

Legacy isolated exercise profile only — IKEv1 policy 10, AES, SHA-1, group 14, pre-shared LAB-ONLY-PSK, transform LAB-SET ESP AES with SHA HMAC transport, profile LAB-IPSEC. Bind GRE peers to remote Lo0. The DMVPN exercise uses a wildcard key. All secrets and communities in this track are public examples. Never reuse them.

## Design review

1. A two-tier site grows to six buildings. Draw failure domains before and after adding a routed core. Identify what FHRP, dual power and SSO each protect.
2. On the same drawing locate SD-Access edge, border and control-plane nodes. Trace an endpoint lookup using LISP and forwarding using VXLAN. Identify the handoff to a traditional distribution block.
3. For two WAN transports, separate controller policy from encrypted forwarding. Predict which existing and new flows could survive controller isolation. State what operational evidence would confirm the prediction.
4. Compare a type-1 hypervisor vSwitch to a physical trunk. Identify the extra failure domain when both virtual gateways share one host.
5. For optional wireless enrichment, explain why a packet capture cannot establish RF coverage. Specify site-survey measurements and controller telemetry needed. Physical RF and genuine controller workflows require external facilities.

## Reproduction and live acceptance

Run python3 scripts/practice.py and python3 scripts/check_practice.py from the repository root. The generator imports topology helpers from tools/academy_v2.py. Offline checks cover package structure only. No live EVE import, boot, parser acceptance, convergence, failover timing or traffic result is claimed.

For each live run record lab, EVE build, image folder, show version, observed port mapping, rejected lines, initial failed checks, repair order, final outputs and reset result. Compare both variants. Check feature support especially for RSPAN, QoS, Flexible NetFlow, CoPP, named EIGRP, multicast, MPLS and crypto. Missing CLI requires a suitable licensed release and potentially remapped ports. Record unsupported rather than passing the lab.
