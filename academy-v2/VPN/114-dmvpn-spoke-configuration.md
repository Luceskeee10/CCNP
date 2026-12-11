# 114 — Dmvpn Spoke

**Mode:** Configuration · **Time target:** 15–30 minutes · **Blueprint:** ENARSI 2.3.e  
**Start:** [114-dmvpn-spoke-configuration.unl](114-dmvpn-spoke-configuration.unl) · **Status:** Guided / external dependency (feature-dependent)

## Task and requirements

Implement the required end state.

Build DMVPN Phase 2 with mGRE on all nodes; after registration ping spoke tunnel IPs and inspect dynamic NHRP mapping.

## Guidelines

- Do not change addressing, unrelated protocols, interface mapping or existing device names unless the task explicitly requires it.
- Keep the lab isolated and preserve console access. Record pre-change state and save working configuration after successful verification.
- Use CLI help if a feature is unavailable; record the image version. No live boot test is claimed.

Spoke-to-spoke behavior must be verified on the actual image.

## Topology

~~~mermaid
flowchart LR
  R1["R1"]
  R2["R2"]
  R3["R3"]
  R4["R4"]
  R1 ---|"Gi0/0 / Gi0/0"| R2
  R2 ---|"Gi0/1 / Gi0/0"| R3
  R2 ---|"Gi0/2 / Gi0/0"| R4
~~~

## Addressing and interfaces

Lab octet: **114**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| R1 GigabitEthernet0/0 | 10.114.1.1/30 | R2 GigabitEthernet0/0 | 10.114.1.2/30 |
| R2 GigabitEthernet0/1 | 10.114.2.1/30 | R3 GigabitEthernet0/0 | 10.114.2.2/30 |
| R2 GigabitEthernet0/2 | 10.114.3.1/30 | R4 GigabitEthernet0/0 | 10.114.3.2/30 |

**Loopbacks (baseline):** R1 172.16.114.1/32, R2 172.16.114.2/32, R3 172.16.114.3/32, R4 172.16.114.4/32

**Additional target addresses / changes:**
- R1 Tunnel0: `ip address 192.0.2.1 255.255.255.0`
- R3 Tunnel0: `ip address 192.0.2.3 255.255.255.0`
- R4 Tunnel0: `ip address 192.0.2.4 255.255.255.0`

## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show ip nhrp` — record the relevant output and compare it with the stated end state.
- `show dmvpn` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-114) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
