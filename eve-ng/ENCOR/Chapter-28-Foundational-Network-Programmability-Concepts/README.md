# 28 — Foundational Network Programmability Concepts
**Focus:** JSON, REST, NETCONF/RESTCONF and basic Python  
**Goal:** Use local mock REST API to collect interface metadata  
**Level:** Guided exercise; protocol configuration is manual
## Topology
```mermaid
flowchart LR
  R1["R1 · router"]
  R2["R2 · router"]
  PC1["PC1 · pc"]
  R1 ---|"Gi0/0 / Gi0/0"| R2
  R1 ---|"Gi0/1 / eth0"| PC1
```
## Links
| A | B | Routed subnet (campus uses VLAN addressing instead) |
|---|---|---|
| R1 Gi0/0 | R2 Gi0/0 | 10.28.1.0/30 |
| R1 Gi0/1 | PC1 eth0 | 10.28.2.0/30 |
## Exercises
1. **Configuration:** start the corresponding UNL; verify interfaces, then implement the goal. Set VPCS IPs using configs/VPCS.
2. **Troubleshooting:** start baseline and introduce a fault yourself: 401 and malformed JSON; API request validation
3. **Challenge:** start baseline; implement the goal, shut a redundant link, predict and measure convergence, restore it, and document evidence.
## Verification
- `show ip interface brief`
- `show ip route`
- `show interfaces`
## Finish criteria
- Document expected and actual paths, protocol state and failure/recovery evidence.
- Compare with configs/Solution (only a baseline for guided labs).
- Save configs, record progress, and stop nodes before opening the next lab.
