# 05 — VLAN Trunks and EtherChannel Bundles
**Focus:** 802.1Q trunks, LACP, port channels, VTP/DTP interpretation  
**Goal:** Build Po1 LACP across two links; permit VLANs 10/20/30  
**Level:** Preconfigured protocol and injected fault
## Topology
```mermaid
flowchart LR
  SW1["SW1 · switch"]
  SW2["SW2 · switch"]
  SW3["SW3 · switch"]
  SW4["SW4 · switch"]
  PC1["PC1 · pc"]
  PC2["PC2 · pc"]
  R1["R1 · router"]
  SW1 ---|"Gi0/0 / Gi0/0"| SW2
  SW1 ---|"Gi0/1 / Gi0/1"| SW2
  SW1 ---|"Gi0/2 / Gi0/0"| SW3
  SW2 ---|"Gi0/2 / Gi0/0"| SW4
  SW3 ---|"Gi0/1 / Gi0/1"| SW4
  SW3 ---|"Gi0/2 / eth0"| PC1
  SW4 ---|"Gi0/2 / eth0"| PC2
  SW2 ---|"Gi0/3 / Gi0/0"| R1
```
## Links
| A | B | Routed subnet (campus uses VLAN addressing instead) |
|---|---|---|
| SW1 Gi0/0 | SW2 Gi0/0 | VLAN / L2 |
| SW1 Gi0/1 | SW2 Gi0/1 | VLAN / L2 |
| SW1 Gi0/2 | SW3 Gi0/0 | VLAN / L2 |
| SW2 Gi0/2 | SW4 Gi0/0 | VLAN / L2 |
| SW3 Gi0/1 | SW4 Gi0/1 | VLAN / L2 |
| SW3 Gi0/2 | PC1 eth0 | VLAN / L2 |
| SW4 Gi0/2 | PC2 eth0 | VLAN / L2 |
| SW2 Gi0/3 | R1 Gi0/0 | VLAN / L2 |
## Exercises
1. **Configuration:** start the corresponding UNL; verify interfaces, then implement the goal. Set VPCS IPs using configs/VPCS.
2. **Troubleshooting:** start faulty UNL; diagnose before viewing fault solution.
3. **Challenge:** start baseline; implement the goal, shut a redundant link, predict and measure convergence, restore it, and document evidence.
## Verification
- `show spanning-tree`
- `show interfaces trunk`
- `show etherchannel summary`
## Finish criteria
- Document expected and actual paths, protocol state and failure/recovery evidence.
- Compare with configs/Solution (only a baseline for guided labs).
- Save configs, record progress, and stop nodes before opening the next lab.
