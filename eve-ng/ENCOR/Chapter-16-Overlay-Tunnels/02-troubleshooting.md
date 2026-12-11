# ENCOR 16.2 — GRE | Troubleshooting

**Duration:** 30 minutes (suggested) · **Lab:** [Troubleshooting.unl](Troubleshooting.unl)

## Scenario and Task

You are managing an isolated enterprise practice network. Build GRE first; change the destination on EDGE1 to 192.0.2.99. Check underlay, recursive lookup and tunnel state; restore the correct destination.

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
| 1 | EDGE1 Gi0/0 | ISP Gi0/0 | 10.16.1.1 | 10.16.1.2 |
| 2 | ISP Gi0/1 | EDGE2 Gi0/0 | 10.16.2.1 | 10.16.2.2 |
| 3 | EDGE1 Gi0/1 | PC1 eth0 | 10.16.3.1 | 10.16.3.2 |
| 4 | EDGE2 Gi0/1 | PC2 eth0 | 10.16.4.1 | 10.16.4.2 |

### Router and loopback addresses

| Device | Interface | IPv4 address | Mask |
|---|---|---|---|
| EDGE1 | Gi0/0 | 10.16.1.1 | 255.255.255.252 |
| EDGE1 | Gi0/1 | 10.16.3.1 | 255.255.255.252 |
| EDGE1 | Loopback0 | 172.16.16.1 | 255.255.255.255 |
| EDGE2 | Gi0/0 | 10.16.2.2 | 255.255.255.252 |
| EDGE2 | Gi0/1 | 10.16.4.1 | 255.255.255.252 |
| EDGE2 | Loopback0 | 172.16.16.3 | 255.255.255.255 |
| ISP | Gi0/0 | 10.16.1.2 | 255.255.255.252 |
| ISP | Gi0/1 | 10.16.2.1 | 255.255.255.252 |
| ISP | Loopback0 | 172.16.16.2 | 255.255.255.255 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 10.16.3.2/30 | 10.16.3.1 |
| PC2 | 10.16.4.2/30 | 10.16.4.1 |

For each host, enter `ip ADDRESS/PREFIX GATEWAY` and `save`.

## Execution

- [ ] Verify physical/logical links and local IP connectivity.
- [ ] Complete the requirements in **Scenario and Task** in order; save a copy of your working configuration before making changes.
- [ ] Record a prediction (route, port role, neighbor or policy result) and compare it with the actual outcome.
- [ ] Test normal and abnormal conditions; reverse every temporary fault.

## Verification and Acceptance

- [ ] `show interface Tunnel0`: record relevant output.
- [ ] `show ip route`: record relevant output.
- [ ] `show ip ospf neighbor`: record relevant output.
- [ ] `traceroute`: record relevant output.

**Pass criteria:** Tunnel is up/up and both PCs are reachable through it; traffic to the tunnel destination uses ISP.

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
