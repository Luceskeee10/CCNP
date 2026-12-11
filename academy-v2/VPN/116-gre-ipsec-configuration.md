# 116 — Gre Ipsec

**Mode:** Configuration · **Time target:** 15–30 minutes · **Blueprint:** ENCOR 2.2.b; ENARSI 2.3.c  
**Start:** [116-gre-ipsec-configuration.unl](116-gre-ipsec-configuration.unl) · **Status:** Guided / external dependency (feature-dependent)

## Task and requirements

Implement the required end state.

Protect the GRE tunnel with matching lab-only IKEv1 policy and IPsec profile. Verify security associations after tunnel traffic.

## Guidelines

- Do not change addressing, unrelated protocols, interface mapping or existing device names unless the task explicitly requires it.
- Keep the lab isolated and preserve console access. Record pre-change state and save working configuration after successful verification.
- Use CLI help if a feature is unavailable; record the image version. No live boot test is claimed.

Legacy IKEv1/SHA1 example for isolated certification practice only; use modern approved cryptography in production.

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

Lab octet: **116**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| R1 GigabitEthernet0/0 | 10.116.1.1/30 | R2 GigabitEthernet0/0 | 10.116.1.2/30 |
| R1 GigabitEthernet0/1 | 10.116.2.1/30 | R3 GigabitEthernet0/0 | 10.116.2.2/30 |
| R2 GigabitEthernet0/1 | 10.116.3.1/30 | R4 GigabitEthernet0/0 | 10.116.3.2/30 |
| R3 GigabitEthernet0/1 | 10.116.4.1/30 | R4 GigabitEthernet0/1 | 10.116.4.2/30 |
| R1 GigabitEthernet0/2 | 10.116.5.1/30 | PC1 eth0 | 10.116.5.2/30 |

**Loopbacks (baseline):** R1 172.16.116.1/32, R2 172.16.116.2/32, R3 172.16.116.3/32, R4 172.16.116.4/32

**VPCS setup (baseline; follow task if DHCP or different gateway is required):**
- PC1: `ip 10.116.5.2/30 10.116.5.1` then `save`.

**Additional target addresses / changes:**
- R1 Tunnel0: `ip address 192.0.2.1 255.255.255.252`
- R4 Tunnel0: `ip address 192.0.2.2 255.255.255.252`

## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show crypto isakmp sa` — record the relevant output and compare it with the stated end state.
- `show crypto ipsec sa` — record the relevant output and compare it with the stated end state.
- `show interface Tunnel0` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-116) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
