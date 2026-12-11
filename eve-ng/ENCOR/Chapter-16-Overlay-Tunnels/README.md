# 16 — Overlay Tunnels
**Focus:** GRE underlay and overlay, IPsec concepts  
**Goal:** Establish GRE tunnel between edge routers and run route over tunnel  
**Level:** Guided exercise; protocol configuration is manual
## Topology
```mermaid
flowchart LR
  EDGE1["EDGE1 · router"]
  ISP["ISP · router"]
  EDGE2["EDGE2 · router"]
  PC1["PC1 · pc"]
  PC2["PC2 · pc"]
  EDGE1 ---|"Gi0/0 / Gi0/0"| ISP
  ISP ---|"Gi0/1 / Gi0/0"| EDGE2
  EDGE1 ---|"Gi0/1 / eth0"| PC1
  EDGE2 ---|"Gi0/1 / eth0"| PC2
```
## Links
| A | B | Routed subnet (campus uses VLAN addressing instead) |
|---|---|---|
| EDGE1 Gi0/0 | ISP Gi0/0 | 10.16.1.0/30 |
| ISP Gi0/1 | EDGE2 Gi0/0 | 10.16.2.0/30 |
| EDGE1 Gi0/1 | PC1 eth0 | 10.16.3.0/30 |
| EDGE2 Gi0/1 | PC2 eth0 | 10.16.4.0/30 |
## Exercises
1. **Configuration:** start the corresponding UNL; verify interfaces, then implement the goal. Set VPCS IPs using configs/VPCS.
2. **Troubleshooting:** start baseline and introduce a fault yourself: Tunnel destination recursion; tunnel source mismatch
3. **Challenge:** start baseline; implement the goal, shut a redundant link, predict and measure convergence, restore it, and document evidence.
## Verification
- `show ip interface brief`
- `show ip route`
- `show interfaces`
## Finish criteria
- Document expected and actual paths, protocol state and failure/recovery evidence.
- Compare with configs/Solution (only a baseline for guided labs).
- Save configs, record progress, and stop nodes before opening the next lab.
