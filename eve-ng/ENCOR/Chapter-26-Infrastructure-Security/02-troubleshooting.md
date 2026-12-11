# ENCOR 26.2 — ACL and SSH | Troubleshooting

**Duration:** 30 minutes (suggested) · **Lab:** [Troubleshooting.unl](Troubleshooting.unl)

## Scenario and Task

You are managing an isolated enterprise practice network. After a working baseline, reverse deny/permit for the test prefix on a copy. Use ACL counters and ping to identify the cause; restore the order.

## Preparation

1. Import the linked UNL below, start the nodes and verify the baseline configuration. This variant is a guided exercise: complete the Configuration lab first and introduce the specified fault in a copy; have someone else inject the fault if possible.
2. Verify the selected image and all required interfaces using `show ip interface brief` or `show interfaces status`.
3. If the startup configuration is missing, use [configs/Troubleshooting](configs/Troubleshooting) and save the configuration. For VPCS, use the addresses below.
4. Record the initial state, modify only the necessary devices and keep console access available.

## Network Diagram

![Network Topology](topology.svg)

## Interface and IP Addressing Plan

| Link | A | B | IP A | IP B |
|---:|---|---|---|---|
| 1 | R1 Gi0/0 | R2 Gi0/0 | 10.26.1.1 | 10.26.1.2 |
| 2 | R1 Gi0/1 | R4 Gi0/0 | 10.26.2.1 | 10.26.2.2 |
| 3 | R2 Gi0/1 | R3 Gi0/0 | 10.26.3.1 | 10.26.3.2 |
| 4 | R2 Gi0/2 | R4 Gi0/1 | 10.26.4.1 | 10.26.4.2 |
| 5 | R3 Gi0/1 | R5 Gi0/0 | 10.26.5.1 | 10.26.5.2 |
| 6 | R4 Gi0/2 | R5 Gi0/1 | 10.26.6.1 | 10.26.6.2 |
| 7 | R1 Gi0/2 | PC1 eth0 | 10.26.7.2 | 10.26.7.1 |

### Router and loopback addresses

| Device | Interface | IPv4 address | Mask |
|---|---|---|---|
| R1 | Gi0/0 | 10.26.1.1 | 255.255.255.252 |
| R1 | Gi0/1 | 10.26.2.1 | 255.255.255.252 |
| R1 | Gi0/2 | 10.26.7.2 | 255.255.255.252 |
| R1 | Loopback0 | 172.16.26.1 | 255.255.255.255 |
| R2 | Gi0/0 | 10.26.1.2 | 255.255.255.252 |
| R2 | Gi0/1 | 10.26.3.1 | 255.255.255.252 |
| R2 | Gi0/2 | 10.26.4.1 | 255.255.255.252 |
| R2 | Loopback0 | 172.16.26.2 | 255.255.255.255 |
| R3 | Gi0/0 | 10.26.3.2 | 255.255.255.252 |
| R3 | Gi0/1 | 10.26.5.1 | 255.255.255.252 |
| R3 | Loopback0 | 172.16.26.3 | 255.255.255.255 |
| R4 | Gi0/0 | 10.26.2.2 | 255.255.255.252 |
| R4 | Gi0/1 | 10.26.4.2 | 255.255.255.252 |
| R4 | Gi0/2 | 10.26.6.1 | 255.255.255.252 |
| R4 | Loopback0 | 172.16.26.4 | 255.255.255.255 |
| R5 | Gi0/0 | 10.26.5.2 | 255.255.255.252 |
| R5 | Gi0/1 | 10.26.6.2 | 255.255.255.252 |
| R5 | Loopback0 | 172.16.26.5 | 255.255.255.255 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 10.26.7.1/30 | 10.26.7.2 |

For each host, enter `ip ADDRESS/PREFIX GATEWAY` and `save`.

## Execution

- [ ] Verify physical/logical links and local IP connectivity.
- [ ] Complete the requirements in **Scenario and Task** in order; save a copy of your working configuration before making changes.
- [ ] Record a prediction (route, port role, neighbor or policy result) and compare it with the actual outcome.
- [ ] Test normal and abnormal conditions; reverse every temporary fault.

## Verification and Acceptance

- [ ] `show access-lists`: record relevant output.
- [ ] `show ip ssh`: record relevant output.
- [ ] `show ip interface Gi0/2`: record relevant output.

**Pass criteria:** PC1 can ping R5's loopback but not R4's loopback; other permitted traffic works; console remains available.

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
