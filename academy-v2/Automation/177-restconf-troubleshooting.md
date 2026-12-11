# 177 — Restconf

**Mode:** Troubleshooting · **Time target:** 15–30 minutes · **Blueprint:** ENCOR 4.6; 6.5  
**Start:** [177-restconf-troubleshooting.unl](177-restconf-troubleshooting.unl) · **Status:** Injected fault (feature-dependent)

## Task and requirements

Restore the required end state. The cause is not disclosed; inspect operational state and change only what is necessary.

Enable RESTCONF on XE1; generate RSA key and configure management reachability from your laptop or authorized Linux host. GET ietf-interfaces:interfaces with HTTPS and inspect status/JSON.

## Guidelines

- Do not change addressing, unrelated protocols, interface mapping or existing device names unless the task explicitly requires it.
- Keep the lab isolated and preserve console access. Record pre-change state and save working configuration after successful verification.
- Use CLI help if a feature is unavailable; record the image version. No live boot test is claimed.

Requires separate isolated management connection, HTTPS certificate trust and manual keys; no external LAN forwarding.

## Topology

~~~mermaid
flowchart LR
  XE1["XE1"]
  XE2["XE2"]
  XE1 ---|"Gi1 / Gi1"| XE2
~~~

## Addressing and interfaces

Lab octet: **177**.

| A / interface | A address | B / interface | B address |
|---|---|---|---|
| XE1 GigabitEthernet1 | 10.177.1.1/30 | XE2 GigabitEthernet1 | 10.177.1.2/30 |

**Loopbacks (baseline):** XE1 172.16.177.1/32, XE2 172.16.177.2/32



## Acceptance criteria

- All requirements in the task are demonstrably satisfied, not merely present in running-config.
- Required adjacencies, routes, forwarding paths and policy state match the task. For guided work, submit a justified design and expected output instead.
- `show running-config | include restconf` — record the relevant output and compare it with the stated end state.
- `show ip http server status` — record the relevant output and compare it with the stated end state.
- Record a positive test and, when applicable, a negative test. Restore temporary shutdowns and save.

## Solution

Do not open the [instructor reference](SOLUTIONS.md#lab-177) until after completing the exercise. References are intended end-state CLI, not proof of actual runtime support.
