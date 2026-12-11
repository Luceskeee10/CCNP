# 113 — Dmvpn Registration

**Mode:** Troubleshooting · **Time target:** 15–30 minutes · **Blueprint:** ENARSI 2.3.a/b/d  
**Start:** [113-dmvpn-registration-troubleshooting.unl](113-dmvpn-registration-troubleshooting.unl) · **Status:** Injected fault (feature-dependent)

## Task and requirements

Restore the required end state. The cause is not disclosed; inspect operational state and change only what is necessary.

Configure single hub R1 and spokes R3/R4 using mGRE/NHRP; verify dynamic spoke registration and hub reachability.

## Guidelines

- Do not change addressing, unrelated protocols, interface mapping or existing device names unless the task explicitly requires it.
- Keep the lab isolated and preserve console access. Record pre-change state and save working configuration after successful verification.
- Use CLI help if a feature is unavailable; record the image version. No live boot test is claimed.

Requires mGRE/NHRP support in your image.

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

Lab octet: **113**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| R1 GigabitEthernet0/0 | 10.113.1.1/30 | R2 GigabitEthernet0/0 | 10.113.1.2/30 |
| R2 GigabitEthernet0/1 | 10.113.2.1/30 | R3 GigabitEthernet0/0 | 10.113.2.2/30 |
| R2 GigabitEthernet0/2 | 10.113.3.1/30 | R4 GigabitEthernet0/0 | 10.113.3.2/30 |

**Loopbacks (baseline):** R1 172.16.113.1/32, R2 172.16.113.2/32, R3 172.16.113.3/32, R4 172.16.113.4/32

**Additional target addresses / changes:**
- R1 Tunnel0: `ip address 192.0.2.1 255.255.255.0`
- R3 Tunnel0: `ip address 192.0.2.3 255.255.255.0`
- R4 Tunnel0: `ip address 192.0.2.4 255.255.255.0`

## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show dmvpn` — record the relevant output and compare it with the stated end state.
- `show ip nhrp` — record the relevant output and compare it with the stated end state.
- `show interface Tunnel0` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-113) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
