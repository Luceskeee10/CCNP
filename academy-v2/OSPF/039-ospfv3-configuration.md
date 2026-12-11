# 039 — Ospfv3

**Mode:** Configuration · **Time target:** 15–30 minutes · **Blueprint:** ENCOR 3.2.b; ENARSI 1.10.a  
**Start:** [039-ospfv3-configuration.unl](039-ospfv3-configuration.unl) · **Status:** Configuration / analysis

## Task and requirements

Implement the required end state.

Create OSPFv3 area 0. For transit link L use 2001:db8:39:L::1/64 and ::2/64 on A/B; each router loopback 2001:db8:39:100::N/128 (N is router number).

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

Lab octet: **39**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| R1 GigabitEthernet0/0 | 10.39.1.1/30 | R2 GigabitEthernet0/0 | 10.39.1.2/30 |
| R1 GigabitEthernet0/1 | 10.39.2.1/30 | R3 GigabitEthernet0/0 | 10.39.2.2/30 |
| R2 GigabitEthernet0/1 | 10.39.3.1/30 | R4 GigabitEthernet0/0 | 10.39.3.2/30 |
| R3 GigabitEthernet0/1 | 10.39.4.1/30 | R4 GigabitEthernet0/1 | 10.39.4.2/30 |
| R1 GigabitEthernet0/2 | 10.39.5.1/30 | PC1 eth0 | 10.39.5.2/30 |

**Loopbacks (baseline):** R1 172.16.39.1/32, R2 172.16.39.2/32, R3 172.16.39.3/32, R4 172.16.39.4/32

**VPCS setup (baseline; follow task if DHCP or different gateway is required):**
- PC1: `ip 10.39.5.2/30 10.39.5.1` then `save`.

**Additional target addresses / changes:**
- R1 Loopback0: `ipv6 address 2001:db8:39:100::1/128`
- R1 GigabitEthernet0/0: `ipv6 address 2001:db8:39:1::1/64`
- R1 GigabitEthernet0/1: `ipv6 address 2001:db8:39:2::1/64`
- R2 Loopback0: `ipv6 address 2001:db8:39:100::2/128`
- R2 GigabitEthernet0/0: `ipv6 address 2001:db8:39:1::2/64`
- R2 GigabitEthernet0/1: `ipv6 address 2001:db8:39:3::1/64`
- R3 Loopback0: `ipv6 address 2001:db8:39:100::3/128`
- R3 GigabitEthernet0/0: `ipv6 address 2001:db8:39:2::2/64`
- R3 GigabitEthernet0/1: `ipv6 address 2001:db8:39:4::1/64`
- R4 Loopback0: `ipv6 address 2001:db8:39:100::4/128`
- R4 GigabitEthernet0/0: `ipv6 address 2001:db8:39:3::2/64`
- R4 GigabitEthernet0/1: `ipv6 address 2001:db8:39:4::2/64`

## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show ipv6 ospf neighbor` — record the relevant output and compare it with the stated end state.
- `show ipv6 route ospf` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-039) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
