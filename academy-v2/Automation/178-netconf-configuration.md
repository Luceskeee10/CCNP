# 178 — Netconf

**Mode:** Configuration · **Time target:** 15–30 minutes · **Blueprint:** ENCOR 4.6; 6.3  
**Start:** [178-netconf-configuration.unl](178-netconf-configuration.unl) · **Status:** Guided / external dependency (feature-dependent)

## Task and requirements

Implement the required end state.

Enable NETCONF-YANG on XE1; generate RSA keys and establish isolated management reachability. Use SSH subsystem on port 830 and inspect capabilities/get-config.

## Guidelines

- Do not change addressing, unrelated protocols, interface mapping or existing device names unless the task explicitly requires it.
- Keep the lab isolated and preserve console access. Record pre-change state and save working configuration after successful verification.
- Use CLI help if a feature is unavailable; record the image version. No live boot test is claimed.

IOS-XE feature/licensing varies; manual management connection and keys required.

## Topology

~~~mermaid
flowchart LR
  XE1["XE1"]
  XE2["XE2"]
  XE1 ---|"Gi1 / Gi1"| XE2
~~~

## Addressing and interfaces

Lab octet: **178**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| XE1 GigabitEthernet1 | 10.178.1.1/30 | XE2 GigabitEthernet1 | 10.178.1.2/30 |

**Loopbacks (baseline):** XE1 172.16.178.1/32, XE2 172.16.178.2/32



## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show netconf-yang sessions` — record the relevant output and compare it with the stated end state.
- `show running-config | include netconf` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-178) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
