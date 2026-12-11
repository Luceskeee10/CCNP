# 133 — Vrrp

**Mode:** Troubleshooting · **Time target:** 15–30 minutes · **Blueprint:** ENCOR 3.3.c  
**Start:** [133-vrrp-troubleshooting.unl](133-vrrp-troubleshooting.unl) · **Status:** Injected fault (feature-dependent)

## Task and requirements

Restore the required end state. The cause is not disclosed; inspect operational state and change only what is necessary.

Configure VRRP group 10 on shared LAN, virtual .254, R1 priority 110/preempt and R2 priority 100. Ping gateway and test R1 shutdown.

## Guidelines

- Do not change addressing, unrelated protocols, interface mapping or existing device names unless the task explicitly requires it.
- Keep the lab isolated and preserve console access. Record pre-change state and save working configuration after successful verification.
- Use CLI help if a feature is unavailable; record the image version. No live boot test is claimed.

Verify FHRP support on exact image; IOSvL2 and IOS-XE are possible alternatives.

## Topology

~~~mermaid
flowchart LR
  R1["R1"]
  R2["R2"]
  SW1["SW1"]
  PC1["PC1"]
  PC2["PC2"]
  R1 ---|"Gi0/0 / Gi0/0"| SW1
  R2 ---|"Gi0/0 / Gi0/1"| SW1
  SW1 ---|"Gi0/2 / eth0"| PC1
  SW1 ---|"Gi0/3 / eth0"| PC2
  R1 ---|"Gi0/1 / Gi0/1"| R2
~~~

## Addressing and interfaces

Lab octet: **133**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| R1 GigabitEthernet0/0 | 192.168.133.1/24 | SW1 GigabitEthernet0/0 | L2 |
| R2 GigabitEthernet0/0 | 192.168.133.2/24 | SW1 GigabitEthernet0/1 | L2 |
| SW1 GigabitEthernet0/2 | L2 | PC1 eth0 | 192.168.133.11/24 |
| SW1 GigabitEthernet0/3 | L2 | PC2 eth0 | 192.168.133.12/24 |
| R1 GigabitEthernet0/1 | 10.133.5.1/30 | R2 GigabitEthernet0/1 | 10.133.5.2/30 |

**Loopbacks (baseline):** R1 172.16.133.1/32, R2 172.16.133.2/32

**VPCS setup (baseline; follow task if DHCP or different gateway is required):**
- PC1: `ip 192.168.133.11/24 192.168.133.254` then `save`.
- PC2: `ip 192.168.133.12/24 192.168.133.254` then `save`.



## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show vrrp brief` — record the relevant output and compare it with the stated end state.
- `show ip interface brief` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-133) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
