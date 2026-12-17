# C02-OSPF-BGP

[Challenge index](../README.md) | [Configuration UNL](C02-OSPF-BGP-Configuration.unl) | [Troubleshooting UNL](C02-OSPF-BGP-Troubleshooting.unl)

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
| R1 Gi0/0 - R2 Gi0/0 | 10.202.1.1/30 | 10.202.1.2/30 |
| R2 Gi0/1 - R3 Gi0/0 | 10.202.2.1/30 | 10.202.2.2/30 |
| R3 Gi0/1 - R4 Gi0/0 | 10.202.3.1/30 | 10.202.3.2/30 |
| R1 Gi0/1 - PC1 | 10.202.4.1/30 | 10.202.4.2/30 |

Loopback0 R1-R4: 172.16.202.1-4/32 respectively. PC1: `ip 10.202.4.2/30 10.202.4.1` then `save`.

## Assignment

**ENCOR OSPF/eBGP + ENARSI iBGP | 45/40 min.** AS65000 uses OSPF area0 only on R1-R2-R3, including R1 host subnet and internal loopbacks. R1 and R3 peer via loopbacks using iBGP. R3 and R4 peer using directly connected eBGP (AS65100). Advertise R4 Lo0 from R4 and PC subnet from R3, set next-hop-self toward R1. Originate an OSPF default from R3 (always, in this isolated lab) so BGP-free R2 can forward external traffic. Do not redistribute BGP into OSPF or add static routes.

**Incident:** PC1 cannot reach the external service and the internal BGP session is impaired. Restore adjacency, route origination and next-hop policy. **Acceptance:** R1 sees 172.16.202.4/32 via BGP with next hop 172.16.202.3; R4 learns 10.202.4.0/30; PC1 pings R4 Lo0. On R1 show ip bgp summary, show ip bgp and show ip route. On R2/R3 show ip ospf neighbor. Withdraw R4 network temporarily, verify the specific BGP route disappears, then restore.

Configuration mode starts with addressing and basic interface configuration only. Troubleshooting mode contains the target configuration plus deliberate defects. Do not read configs/Troubleshooting or the answer key before diagnosis. Preserve addresses, topology and unrelated services. Record initial symptoms, hypotheses, command evidence, repairs, positive and negative tests; save and stop all nodes. If startup configs do not load, paste the corresponding text files through the console from config mode. Do not inspect the troubleshooting files yourself if practicing blind: ask a partner to load them.

[Answer key](SOLUTIONS.md) (spoilers).
