# 174 — Catalyst Center

**Mode:** Guided Analysis · **Time target:** 15–30 minutes · **Blueprint:** ENCOR 4.5; ENARSI 4.7  
**Start:** [174-catalyst-center-guided-analysis.unl](174-catalyst-center-guided-analysis.unl) · **Status:** Guided / external dependency (feature-dependent)

## Task and requirements

Analyze the supplied topology and reference state. Document the expected behavior and failure modes; identify evidence needed to distinguish them.

Use Cisco DevNet Catalyst Center sandbox to interpret device health and assurance workflows; classify issue scope and relate to this lab underlay.

## Guidelines

- Do not change addressing, unrelated protocols, interface mapping or existing device names unless the task explicitly requires it.
- Keep the lab isolated and preserve console access. Record pre-change state and save working configuration after successful verification.
- Use CLI help if a feature is unavailable; record the image version. No live boot test is claimed.

Guided external sandbox; no controller included.

## Topology

~~~mermaid
flowchart LR
  R1["R1"]
  R2["R2"]
  R3["R3"]
  R4["R4"]
  PC1["PC1"]
  R1 ---|"Gi0/0 / Gi0/0"| R2
  R1 ---|"Gi0/1 / Gi0/0"| R3
  R2 ---|"Gi0/1 / Gi0/0"| R4
  R3 ---|"Gi0/1 / Gi0/1"| R4
  R1 ---|"Gi0/2 / eth0"| PC1
~~~

## Addressing and interfaces

Lab octet: **174**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| R1 GigabitEthernet0/0 | 10.174.1.1/30 | R2 GigabitEthernet0/0 | 10.174.1.2/30 |
| R1 GigabitEthernet0/1 | 10.174.2.1/30 | R3 GigabitEthernet0/0 | 10.174.2.2/30 |
| R2 GigabitEthernet0/1 | 10.174.3.1/30 | R4 GigabitEthernet0/0 | 10.174.3.2/30 |
| R3 GigabitEthernet0/1 | 10.174.4.1/30 | R4 GigabitEthernet0/1 | 10.174.4.2/30 |
| R1 GigabitEthernet0/2 | 10.174.5.1/30 | PC1 eth0 | 10.174.5.2/30 |

**Loopbacks (baseline):** R1 172.16.174.1/32, R2 172.16.174.2/32, R3 172.16.174.3/32, R4 172.16.174.4/32

**VPCS setup (baseline; follow task if DHCP or different gateway is required):**
- PC1: `ip 10.174.5.2/30 10.174.5.1` then `save`.



## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show ip route` — record the relevant output and compare it with the stated end state.
- `show ip ospf neighbor` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-174) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
