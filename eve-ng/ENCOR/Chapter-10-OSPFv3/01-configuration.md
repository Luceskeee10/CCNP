# ENCOR 10.1 — OSPFv3 | Configuration

**Duration:** 45 minutes (suggested) · **Lab:** [Configuration.unl](Configuration.unl)

## Scenario and Task

You are managing an isolated enterprise practice network. For each router link numbered L, use IPv6 prefix 2001:db8:10:L::/64, ::1 on A and ::2 on B (write L as a decimal-looking hexadecimal label). Use Loopback0 2001:db8:10:100::N/128, where N is the router number. Enable ipv6 unicast-routing and OSPFv3 process 10, area 0, on router links and loopbacks. Leave PC1 on IPv4 for this exercise.

## Preparation

1. Import the linked UNL below, start the nodes and verify the baseline configuration.
2. Verify the selected image and all required interfaces using `show ip interface brief` or `show interfaces status`.
3. If the startup configuration is missing, use [configs/Configuration](configs/Configuration) and save the configuration. For VPCS, use the addresses below.
4. Record the initial state, modify only the necessary devices and keep console access available.

## Network Diagram

![Network Topology](topology.svg)

## Interface and IP Addressing Plan

| Link | A | B | IP A | IP B |
|---:|---|---|---|---|
| 1 | R1 Gi0/0 | R2 Gi0/0 | 10.10.1.1 | 10.10.1.2 |
| 2 | R1 Gi0/1 | R4 Gi0/0 | 10.10.2.1 | 10.10.2.2 |
| 3 | R2 Gi0/1 | R3 Gi0/0 | 10.10.3.1 | 10.10.3.2 |
| 4 | R2 Gi0/2 | R4 Gi0/1 | 10.10.4.1 | 10.10.4.2 |
| 5 | R3 Gi0/1 | R5 Gi0/0 | 10.10.5.1 | 10.10.5.2 |
| 6 | R4 Gi0/2 | R5 Gi0/1 | 10.10.6.1 | 10.10.6.2 |
| 7 | R1 Gi0/2 | PC1 eth0 | 10.10.7.2 | 10.10.7.1 |

### Router and loopback addresses

| Device | Interface | IPv4 address | Mask |
|---|---|---|---|
| R1 | Gi0/0 | 10.10.1.1 | 255.255.255.252 |
| R1 | Gi0/1 | 10.10.2.1 | 255.255.255.252 |
| R1 | Gi0/2 | 10.10.7.2 | 255.255.255.252 |
| R1 | Loopback0 | 172.16.10.1 | 255.255.255.255 |
| R2 | Gi0/0 | 10.10.1.2 | 255.255.255.252 |
| R2 | Gi0/1 | 10.10.3.1 | 255.255.255.252 |
| R2 | Gi0/2 | 10.10.4.1 | 255.255.255.252 |
| R2 | Loopback0 | 172.16.10.2 | 255.255.255.255 |
| R3 | Gi0/0 | 10.10.3.2 | 255.255.255.252 |
| R3 | Gi0/1 | 10.10.5.1 | 255.255.255.252 |
| R3 | Loopback0 | 172.16.10.3 | 255.255.255.255 |
| R4 | Gi0/0 | 10.10.2.2 | 255.255.255.252 |
| R4 | Gi0/1 | 10.10.4.2 | 255.255.255.252 |
| R4 | Gi0/2 | 10.10.6.1 | 255.255.255.252 |
| R4 | Loopback0 | 172.16.10.4 | 255.255.255.255 |
| R5 | Gi0/0 | 10.10.5.2 | 255.255.255.252 |
| R5 | Gi0/1 | 10.10.6.2 | 255.255.255.252 |
| R5 | Loopback0 | 172.16.10.5 | 255.255.255.255 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 10.10.7.1/30 | 10.10.7.2 |

For each host, enter `ip ADDRESS/PREFIX GATEWAY` and `save`.

### IPv6 addressing plan

| Link | A IPv6 | B IPv6 |
|---|---|---|
| 1 | R1 2001:db8:10:1::1/64 | R2 2001:db8:10:1::2/64 |
| 2 | R1 2001:db8:10:2::1/64 | R4 2001:db8:10:2::2/64 |
| 3 | R2 2001:db8:10:3::1/64 | R3 2001:db8:10:3::2/64 |
| 4 | R2 2001:db8:10:4::1/64 | R4 2001:db8:10:4::2/64 |
| 5 | R3 2001:db8:10:5::1/64 | R5 2001:db8:10:5::2/64 |
| 6 | R4 2001:db8:10:6::1/64 | R5 2001:db8:10:6::2/64 |

Loopback0 R1–R5: 2001:db8:10:100::1 through ::5 /128.

## Execution

- [ ] Verify physical/logical links and local IP connectivity.
- [ ] Complete the requirements in **Scenario and Task** in order; save a copy of your working configuration before making changes.
- [ ] Record a prediction (route, port role, neighbor or policy result) and compare it with the actual outcome.
- [ ] Test normal and abnormal conditions; reverse every temporary fault.

## Verification and Acceptance

- [ ] `show ipv6 ospf neighbor`: record relevant output.
- [ ] `show ipv6 route ospf`: record relevant output.
- [ ] `show ipv6 interface brief`: record relevant output.

**Pass criteria:** IPv6 loopbacks are mutually reachable; OSPFv3 adjacencies reach FULL.

## Self-Assessment Deliverables

| Evidence | Completed |
|---|---|
| Image and version used | |
| Initial state / symptom | |
| Key configuration change | |
| Show command output or ping evidence before/after | |
| Root cause / design decision | |
| Self-score /10 | |

Scoring: 4 points for meeting requirements, 3 for verification evidence, 2 for analysis, 1 for recovery/documentation. Pass at 8/10.

## Solutions (review only after completion)

[Reference configuration](configs/Solution) — for guided topics, this is only the baseline configuration, not a complete solution. No injected fault; use the scenario requirements and acceptance criteria.

[Back to chapter](README.md)
