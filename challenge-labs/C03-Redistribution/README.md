# C03-Redistribution

[Challenge index](../README.md) | [Configuration UNL](C03-Redistribution-Configuration.unl) | [Troubleshooting UNL](C03-Redistribution-Troubleshooting.unl)

## Topology

```mermaid
flowchart LR
  R1 ---|"Gi0/0 / Gi0/0"| R2
  R2 ---|"Gi0/1 / Gi0/0"| R3
  R3 ---|"Gi0/1 / Gi0/0"| R4
  R1 ---|"Gi0/1 / eth0"| PC1
```

## Address plan

| Link | Left | Right |
|---|---|---|
| R1 Gi0/0 - R2 Gi0/0 | 10.203.1.1/30 | 10.203.1.2/30 |
| R2 Gi0/1 - R3 Gi0/0 | 10.203.2.1/30 | 10.203.2.2/30 |
| R3 Gi0/1 - R4 Gi0/0 | 10.203.3.1/30 | 10.203.3.2/30 |
| R1 Gi0/1 - PC1 | 10.203.4.1/30 | 10.203.4.2/30 |

Loopback0 R1-R4: 172.16.203.1-4/32 respectively. PC1: `ip 10.203.4.2/30 10.203.4.1` then `save`.

## Assignment

**ENARSI redistribution, filtering, EIGRP/OSPF | 45/40 min.** Run classic EIGRP 100 on R1-R2, R1 LAN and R1/R2 loopbacks. Run OSPF area0 on R2-R3-R4, R3/R4 loopbacks. On R2 redistribute both directions with tags 100 (EIGRP to OSPF) and 200 (OSPF to EIGRP), reject returning tags and use seed metric 10000 100 255 1 1500 for EIGRP.

**Incident:** Branch PC cannot reach R4 and route tags fail policy audit. Restore both protocols and policy without static routes. **Acceptance:** R1 has D EX route to R4 Lo0 with tag 200; R4 has O E2 route to R1 LAN with tag 100; PC1 pings R4 Lo0. Inspect show ip route, show ip protocols, show route-map, show ip eigrp neighbors and show ip ospf neighbor. Explain why tags prevent feedback if a second boundary is added; no second boundary is simulated.

Configuration mode starts with addressing and basic interface configuration only. Troubleshooting mode contains the target configuration plus deliberate defects. Do not read configs/Troubleshooting or the answer key before diagnosis. Preserve addresses, topology and unrelated services. Record initial symptoms, hypotheses, command evidence, repairs, positive and negative tests; save and stop all nodes. If startup configs do not load, paste the corresponding text files through the console from config mode. Do not inspect the troubleshooting files yourself if practicing blind: ask a partner to load them.

[Answer key](SOLUTIONS.md) (spoilers).
