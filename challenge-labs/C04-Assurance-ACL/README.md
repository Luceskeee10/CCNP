# C04-Assurance-ACL

[Challenge index](../README.md) | [Configuration UNL](C04-Assurance-ACL-Configuration.unl) | [Troubleshooting UNL](C04-Assurance-ACL-Troubleshooting.unl)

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
| R1 Gi0/0 - R2 Gi0/0 | 10.204.1.1/30 | 10.204.1.2/30 |
| R2 Gi0/1 - R3 Gi0/0 | 10.204.2.1/30 | 10.204.2.2/30 |
| R3 Gi0/1 - R4 Gi0/0 | 10.204.3.1/30 | 10.204.3.2/30 |
| R1 Gi0/1 - PC1 | 10.204.4.1/30 | 10.204.4.2/30 |

Loopback0 R1-R4: 172.16.204.1-4/32 respectively. PC1: `ip 10.204.4.2/30 10.204.4.1` then `save`.

## Assignment

**ENCOR assurance/security + ENARSI infrastructure services | 35/30 min.** OSPF area0 all transit links and loopbacks, R1 LAN passive. SLA7 sends ICMP from R1 Lo0 to R4 Lo0 every 10 seconds, track 7 monitors reachability. On R4 inbound Gi0/0 ACL SERVICE-PROTECT explicitly permits monitor echo, blocks PC subnet to R4 Lo0, and permits other IP traffic. In the incident, monitoring is not operating and segmentation fails. Restore monitor and ACL including explicit permit; do not broadly block OSPF.

**Acceptance:** show ip sla statistics and show track 7 indicate success/up after convergence. R1 extended ping sourced from Lo0 succeeds; PC1 ping R4 Lo0 fails but PC1 ping R3 Lo0 succeeds. Show ACL hit counts and direction. Temporarily shut R3-R4 link, confirm track down then restore and confirm up. Feature-dependent: if the IOSv image lacks IP SLA/track CLI, record unsupported and use a licensed suitable router image with adapted ports.

Configuration mode starts with addressing and basic interface configuration only. Troubleshooting mode contains the target configuration plus deliberate defects. Do not read configs/Troubleshooting or the answer key before diagnosis. Preserve addresses, topology and unrelated services. Record initial symptoms, hypotheses, command evidence, repairs, positive and negative tests; save and stop all nodes. If startup configs do not load, paste the corresponding text files through the console from config mode. Do not inspect the troubleshooting files yourself if practicing blind: ask a partner to load them.

[Answer key](SOLUTIONS.md) (spoilers).
