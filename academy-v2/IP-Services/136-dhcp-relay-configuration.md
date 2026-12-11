# 136 — Dhcp Relay

**Mode:** Configuration · **Time target:** 15–30 minutes · **Blueprint:** ENARSI 4.4  
**Start:** [136-dhcp-relay-configuration.unl](136-dhcp-relay-configuration.unl) · **Status:** Guided / external dependency (feature-dependent)

## Task and requirements

Implement the required end state.

Use R4 as DHCP server and R1 Gi0/2 as relay; PC1 uses DHCP. Verify the lease and relay path.

## Guidelines

- Do not change addressing, unrelated protocols, interface mapping or existing device names unless the task explicitly requires it.
- Keep the lab isolated and preserve console access. Record pre-change state and save working configuration after successful verification.
- Use CLI help if a feature is unavailable; record the image version. No live boot test is claimed.

Use ip dhcp on PC1 instead of the listed static IP; the static plan is the baseline only.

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

Lab octet: **136**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| R1 GigabitEthernet0/0 | 10.136.1.1/30 | R2 GigabitEthernet0/0 | 10.136.1.2/30 |
| R1 GigabitEthernet0/1 | 10.136.2.1/30 | R3 GigabitEthernet0/0 | 10.136.2.2/30 |
| R2 GigabitEthernet0/1 | 10.136.3.1/30 | R4 GigabitEthernet0/0 | 10.136.3.2/30 |
| R3 GigabitEthernet0/1 | 10.136.4.1/30 | R4 GigabitEthernet0/1 | 10.136.4.2/30 |
| R1 GigabitEthernet0/2 | 10.136.5.1/30 | PC1 eth0 | 10.136.5.2/30 |

**Loopbacks (baseline):** R1 172.16.136.1/32, R2 172.16.136.2/32, R3 172.16.136.3/32, R4 172.16.136.4/32

**VPCS setup (baseline; follow task if DHCP or different gateway is required):**
- PC1: `ip 10.136.5.2/30 10.136.5.1` then `save`.



## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show ip dhcp binding` — record the relevant output and compare it with the stated end state.
- `show ip interface Gi0/2` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-136) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
