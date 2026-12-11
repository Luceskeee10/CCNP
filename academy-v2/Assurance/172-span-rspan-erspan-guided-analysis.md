# 172 — Span Rspan Erspan

**Mode:** Guided Analysis · **Time target:** 15–30 minutes · **Blueprint:** ENCOR 4.3  
**Start:** [172-span-rspan-erspan-guided-analysis.unl](172-span-rspan-erspan-guided-analysis.unl) · **Status:** Guided / external dependency (feature-dependent)

## Task and requirements

Analyze the supplied topology and reference state. Document the expected behavior and failure modes; identify evidence needed to distinguish them.

Design local SPAN source Gi0/3 and unused destination port; compare RSPAN VLAN and ERSPAN tunnel. Explain why a destination port is dedicated. Use supported hardware or sandbox for real capture.

## Guidelines

- Do not change addressing, unrelated protocols, interface mapping or existing device names unless the task explicitly requires it.
- Keep the lab isolated and preserve console access. Record pre-change state and save working configuration after successful verification.
- Use CLI help if a feature is unavailable; record the image version. No live boot test is claimed.

IOSvL2 does not support SPAN; no live mirroring is claimed.

## Topology

~~~mermaid
flowchart LR
  SW1["SW1"]
  SW2["SW2"]
  SW3["SW3"]
  PC1["PC1"]
  PC2["PC2"]
  SW1 ---|"Gi0/0 / Gi0/0"| SW2
  SW1 ---|"Gi0/1 / Gi0/1"| SW2
  SW1 ---|"Gi0/2 / Gi0/0"| SW3
  SW2 ---|"Gi0/2 / Gi0/1"| SW3
  SW1 ---|"Gi0/3 / eth0"| PC1
  SW3 ---|"Gi0/2 / eth0"| PC2
~~~

## Addressing and interfaces

Lab octet: **172**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| SW1 GigabitEthernet0/0 | L2 | SW2 GigabitEthernet0/0 | L2 |
| SW1 GigabitEthernet0/1 | L2 | SW2 GigabitEthernet0/1 | L2 |
| SW1 GigabitEthernet0/2 | L2 | SW3 GigabitEthernet0/0 | L2 |
| SW2 GigabitEthernet0/2 | L2 | SW3 GigabitEthernet0/1 | L2 |
| SW1 GigabitEthernet0/3 | L2 | PC1 eth0 | 192.168.172.11/24 |
| SW3 GigabitEthernet0/2 | L2 | PC2 eth0 | 192.168.172.12/24 |

**Loopbacks (baseline):** 

**VPCS setup (baseline; follow task if DHCP or different gateway is required):**
- PC1: `ip 192.168.172.11/24` then `save`.
- PC2: `ip 192.168.172.12/24` then `save`.



## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show interfaces status` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-172) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
