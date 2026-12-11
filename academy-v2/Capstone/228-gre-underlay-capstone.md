# 228 — Gre Underlay

**Mode:** Capstone · **Time target:** 45–60 minutes · **Blueprint:** ENCOR 2.2.b; ENARSI 1.10  
**Start:** [228-gre-underlay-capstone.unl](228-gre-underlay-capstone.unl) · **Status:** Injected fault

## Task and requirements

Restore the required end state. The cause is not disclosed; inspect operational state and change only what is necessary.

Restore GRE destination and underlay; verify the remote overlay /32.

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

Lab octet: **228**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| R1 GigabitEthernet0/0 | 10.228.1.1/30 | R2 GigabitEthernet0/0 | 10.228.1.2/30 |
| R1 GigabitEthernet0/1 | 10.228.2.1/30 | R3 GigabitEthernet0/0 | 10.228.2.2/30 |
| R2 GigabitEthernet0/1 | 10.228.3.1/30 | R4 GigabitEthernet0/0 | 10.228.3.2/30 |
| R3 GigabitEthernet0/1 | 10.228.4.1/30 | R4 GigabitEthernet0/1 | 10.228.4.2/30 |
| R1 GigabitEthernet0/2 | 10.228.5.1/30 | PC1 eth0 | 10.228.5.2/30 |

**Loopbacks (baseline):** R1 172.16.228.1/32, R2 172.16.228.2/32, R3 172.16.228.3/32, R4 172.16.228.4/32

**VPCS setup (baseline; follow task if DHCP or different gateway is required):**
- PC1: `ip 10.228.5.2/30 10.228.5.1` then `save`.

**Additional target addresses / changes:**
- R1 Tunnel0: `ip address 192.0.2.1 255.255.255.252`
- R1 Loopback10: `ip address 198.51.100.1 255.255.255.255`
- R4 Tunnel0: `ip address 192.0.2.2 255.255.255.252`
- R4 Loopback10: `ip address 198.51.100.4 255.255.255.255`

## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show interface Tunnel0` — record the relevant output and compare it with the stated end state.
- `show ip route` — record the relevant output and compare it with the stated end state.
- `show ip ospf neighbor` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-228) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
