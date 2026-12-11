# 09 — Advanced OSPF
**Focus:** Multi-area routing, LSAs, ABRs, area summary  
**Goal:** Use area 0 backbone and area 10/20 loopbacks with summaries  
**Level:** Preconfigured protocol and injected fault
## Topology
```mermaid
flowchart LR
  R1["R1 · router"]
  R2["R2 · router"]
  R3["R3 · router"]
  R4["R4 · router"]
  R5["R5 · router"]
  PC1["PC1 · pc"]
  R1 ---|"Gi0/0 / Gi0/0"| R2
  R1 ---|"Gi0/1 / Gi0/0"| R4
  R2 ---|"Gi0/1 / Gi0/0"| R3
  R2 ---|"Gi0/2 / Gi0/1"| R4
  R3 ---|"Gi0/1 / Gi0/0"| R5
  R4 ---|"Gi0/2 / Gi0/1"| R5
  PC1 ---|"eth0 / Gi0/2"| R1
```
## Links
| A | B | Routed subnet (campus uses VLAN addressing instead) |
|---|---|---|
| R1 Gi0/0 | R2 Gi0/0 | 10.9.1.0/30 |
| R1 Gi0/1 | R4 Gi0/0 | 10.9.2.0/30 |
| R2 Gi0/1 | R3 Gi0/0 | 10.9.3.0/30 |
| R2 Gi0/2 | R4 Gi0/1 | 10.9.4.0/30 |
| R3 Gi0/1 | R5 Gi0/0 | 10.9.5.0/30 |
| R4 Gi0/2 | R5 Gi0/1 | 10.9.6.0/30 |
| PC1 eth0 | R1 Gi0/2 | 10.9.7.0/30 |
## Exercises
1. **Configuration:** start the corresponding UNL; verify interfaces, then implement the goal. Set VPCS IPs using configs/VPCS.
2. **Troubleshooting:** start faulty UNL; diagnose before viewing fault solution.
3. **Challenge:** start baseline; implement the goal, shut a redundant link, predict and measure convergence, restore it, and document evidence.
## Verification
- `show ip ospf neighbor`
- `show ip ospf database`
- `show ip route ospf`
## Finish criteria
- Document expected and actual paths, protocol state and failure/recovery evidence.
- Compare with configs/Solution (only a baseline for guided labs).
- Save configs, record progress, and stop nodes before opening the next lab.
