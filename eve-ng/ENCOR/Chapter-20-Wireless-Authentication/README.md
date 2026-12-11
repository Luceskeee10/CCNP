# 20 — Wireless Authentication
**Focus:** 802.1X/EAP, RADIUS, WPA2/WPA3 concepts  
**Goal:** Validate a RADIUS policy with a test host  
**Level:** Guided exercise; protocol configuration is manual
## Topology
```mermaid
flowchart LR
  R1["R1 · router"]
  SW1["SW1 · switch"]
  PC1["PC1 · pc"]
  PC2["PC2 · pc"]
  R1 ---|"Gi0/0 / Gi0/0"| SW1
  SW1 ---|"Gi0/1 / eth0"| PC1
  SW1 ---|"Gi0/2 / eth0"| PC2
```
## Links
| A | B | Routed subnet (campus uses VLAN addressing instead) |
|---|---|---|
| R1 Gi0/0 | SW1 Gi0/0 | VLAN / L2 |
| SW1 Gi0/1 | PC1 eth0 | VLAN / L2 |
| SW1 Gi0/2 | PC2 eth0 | VLAN / L2 |
## Exercises
1. **Configuration:** start the corresponding UNL; verify interfaces, then implement the goal. Set VPCS IPs using configs/VPCS.
2. **Troubleshooting:** start baseline and introduce a fault yourself: Shared secret mismatch; EAP identity issue
3. **Challenge:** start baseline; implement the goal, shut a redundant link, predict and measure convergence, restore it, and document evidence.
## Verification
- `show ip interface brief`
- `show ip route`
- `show interfaces`
## Finish criteria
- Document expected and actual paths, protocol state and failure/recovery evidence.
- Compare with configs/Solution (only a baseline for guided labs).
- Save configs, record progress, and stop nodes before opening the next lab.
