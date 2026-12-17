# C01-Campus

[Challenge index](../README.md) | [Configuration UNL](C01-Campus-Configuration.unl) | [Troubleshooting UNL](C01-Campus-Troubleshooting.unl)

## Topology

```mermaid
flowchart LR
  SW1 ---|"Gi0/0 / Gi0/0"| SW2
  SW1 ---|"Gi0/1 / Gi0/1"| SW2
  SW1 ---|"Gi0/2 / Gi0/0"| SW3
  SW2 ---|"Gi0/2 / Gi0/1"| SW3
  SW1 ---|"Gi0/3 / eth0"| PC1
  SW3 ---|"Gi0/2 / eth0"| PC2
```

## Address plan

PC1: `ip 192.168.10.11/24` then `save`. PC2: `ip 192.168.10.12/24` then `save`. Both hosts belong to VLAN10; no gateway is required. Trunks permit VLAN10 and VLAN20.

## Assignment

**ENCOR Layer 2 | 35 min configuration / 30 min incident.** Configure LACP Po1 between SW1 and SW2 using both links. Set SW1 root for VLAN10 and SW2 root for VLAN20. Use rapid-PVST and preserve VLAN10 host ports with BPDU Guard. In the incident, the users cannot reach each other and the expected root and bundle capacity are wrong. Restore all three properties.

**Acceptance:** PC1 pings PC2; SW1 is VLAN10 root, SW2 VLAN20 root; Po1 has two bundled members on both ends; a single member shutdown leaves connectivity intact (restore it). Verify with show etherchannel summary, show spanning-tree vlan 10/20, show interfaces trunk and show vlan brief. Record the alternate port and root ID.

Configuration mode starts with addressing and basic interface configuration only. Troubleshooting mode contains the target configuration plus deliberate defects. Do not read configs/Troubleshooting or the answer key before diagnosis. Preserve addresses, topology and unrelated services. Record initial symptoms, hypotheses, command evidence, repairs, positive and negative tests; save and stop all nodes. If startup configs do not load, paste the corresponding text files through the console from config mode. Do not inspect the troubleshooting files yourself if practicing blind: ask a partner to load them.

[Answer key](SOLUTIONS.md) (spoilers).
