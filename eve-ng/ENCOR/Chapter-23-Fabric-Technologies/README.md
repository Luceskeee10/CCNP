# 23 — Fabric Technologies
**Focus:** SD-Access, SD-WAN roles, underlay and overlay concepts  
**Goal:** Design fabric control/data plane in worksheet and verify underlay routing  
**Level:** Guided exercise; protocol configuration is manual
## Topology
```mermaid
flowchart LR
  UNDERLAY1["UNDERLAY1 · router"]
  UNDERLAY2["UNDERLAY2 · router"]
  UNDERLAY3["UNDERLAY3 · router"]
  CLIENT1["CLIENT1 · pc"]
  CLIENT2["CLIENT2 · pc"]
  UNDERLAY1 ---|"Gi0/0 / Gi0/0"| UNDERLAY2
  UNDERLAY2 ---|"Gi0/1 / Gi0/0"| UNDERLAY3
  UNDERLAY1 ---|"Gi0/1 / eth0"| CLIENT1
  UNDERLAY3 ---|"Gi0/1 / eth0"| CLIENT2
```
## Links
| A | B | Routed subnet (campus uses VLAN addressing instead) |
|---|---|---|
| UNDERLAY1 Gi0/0 | UNDERLAY2 Gi0/0 | 10.23.1.0/30 |
| UNDERLAY2 Gi0/1 | UNDERLAY3 Gi0/0 | 10.23.2.0/30 |
| UNDERLAY1 Gi0/1 | CLIENT1 eth0 | 10.23.3.0/30 |
| UNDERLAY3 Gi0/1 | CLIENT2 eth0 | 10.23.4.0/30 |
## Exercises
1. **Configuration:** start the corresponding UNL; verify interfaces, then implement the goal. Set VPCS IPs using configs/VPCS.
2. **Troubleshooting:** start baseline and introduce a fault yourself: Underlay route loss; fabric role mismatch (conceptual)
3. **Challenge:** start baseline; implement the goal, shut a redundant link, predict and measure convergence, restore it, and document evidence.
## Verification
- `show ip interface brief`
- `show ip route`
- `show interfaces`
## Finish criteria
- Document expected and actual paths, protocol state and failure/recovery evidence.
- Compare with configs/Solution (only a baseline for guided labs).
- Save configs, record progress, and stop nodes before opening the next lab.
