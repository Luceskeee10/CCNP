# 120 — Mpls Label Path

**Mode:** Configuration · **Time target:** 15–30 minutes · **Blueprint:** ENARSI 2.1  
**Start:** [120-mpls-label-path-configuration.unl](120-mpls-label-path-configuration.unl) · **Status:** Configuration / analysis

## Task and requirements

Implement the required end state.

Inspect label forwarding toward R4 loopback; explain label push, swap and pop. Switch off one transit link and compare the alternate LSP.

## Guidelines

- Do not change addressing, unrelated protocols, interface mapping or existing device names unless the task explicitly requires it.
- Keep the lab isolated and preserve console access. Record pre-change state and save working configuration after successful verification.
- Use CLI help if a feature is unavailable; record the image version. No live boot test is claimed.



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

Lab octet: **120**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| R1 GigabitEthernet0/0 | 10.120.1.1/30 | R2 GigabitEthernet0/0 | 10.120.1.2/30 |
| R1 GigabitEthernet0/1 | 10.120.2.1/30 | R3 GigabitEthernet0/0 | 10.120.2.2/30 |
| R2 GigabitEthernet0/1 | 10.120.3.1/30 | R4 GigabitEthernet0/0 | 10.120.3.2/30 |
| R3 GigabitEthernet0/1 | 10.120.4.1/30 | R4 GigabitEthernet0/1 | 10.120.4.2/30 |
| R1 GigabitEthernet0/2 | 10.120.5.1/30 | PC1 eth0 | 10.120.5.2/30 |

**Loopbacks (baseline):** R1 172.16.120.1/32, R2 172.16.120.2/32, R3 172.16.120.3/32, R4 172.16.120.4/32

**VPCS setup (baseline; follow task if DHCP or different gateway is required):**
- PC1: `ip 10.120.5.2/30 10.120.5.1` then `save`.



## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show mpls forwarding-table` — record the relevant output and compare it with the stated end state.
- `show mpls ldp neighbor` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-120) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
