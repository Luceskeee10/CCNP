# 22 — Enterprise Network Architecture
**Focus:** Two-tier and three-tier design; redundancy  
**Goal:** Compare STP access with routed access design  
**Level:** Guided exercise; protocol configuration is manual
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
2. **Troubleshooting:** start baseline and introduce a fault yourself: Single points of failure; asymmetry after cutover
3. **Challenge:** start baseline; implement the goal, shut a redundant link, predict and measure convergence, restore it, and document evidence.
## Verification
- `show ip interface brief`
- `show ip route`
- `show interfaces`
## Finish criteria
- Document expected and actual paths, protocol state and failure/recovery evidence.
- Compare with configs/Solution (only a baseline for guided labs).
- Save configs, record progress, and stop nodes before opening the next lab.
