# ENCOR 18.1 — WLC/AP Architecture (Guided) | Configuration

**Duration:** 45 minutes (suggested) · **Lab:** [Configuration.unl](Configuration.unl)

## Scenario and Task

You are managing an isolated enterprise practice network. Use SW1 as the access layer, R1 as gateway, PC1 as an AP-management surrogate and PC2 as client. Create VLAN 10 for management and VLAN20 for clients; trunk R1–SW1. Use the addressing plan. Draw CAPWAP control/data toward a hypothetical WLC at 192.168.10.50. Describe DHCP/DNS discovery.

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
| 1 | R1 Gi0/0 | SW1 Gi0/0 | L2 / no IP | L2 / no IP |
| 2 | SW1 Gi0/1 | PC1 eth0 | L2 / no IP | 192.168.10.10 |
| 3 | SW1 Gi0/2 | PC2 eth0 | L2 / no IP | 192.168.20.10 |

### Router and loopback addresses

| Device | Interface | IPv4 address | Mask |
|---|---|---|---|
| R1 | Loopback0 | 172.16.18.1 | 255.255.255.255 |
| R1 | Gi0/0.10 | 192.168.10.1 | 255.255.255.0 |
| R1 | Gi0/0.20 | 192.168.20.1 | 255.255.255.0 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 192.168.10.10/24 | 192.168.10.1 |
| PC2 | 192.168.20.10/24 | 192.168.20.1 |

For each host, enter `ip ADDRESS/PREFIX GATEWAY` and `save`.

**Manual wired setup:** configure SW1 Gi0/0 as a trunk; VLAN 10 access on Gi0/1 and VLAN 20 access on Gi0/2. On R1 Gi0/0 use no shutdown; configure subinterfaces .10 and .20 with encapsulation dot1Q VLAN-ID and the IP addresses above. This is the target configuration, not automatically preconfigured.

## Execution

- [ ] Verify physical/logical links and local IP connectivity.
- [ ] Complete the requirements in **Scenario and Task** in order; save a copy of your working configuration before making changes.
- [ ] Record a prediction (route, port role, neighbor or policy result) and compare it with the actual outcome.
- [ ] Test normal and abnormal conditions; reverse every temporary fault.

## Verification and Acceptance

- [ ] `show interfaces trunk`: record relevant output.
- [ ] `show vlan brief`: record relevant output.
- [ ] `show ip interface brief`: record relevant output.

**Pass criteria:** Management and client VLANs work over the wired underlay; WLC/CAPWAP remains a design exercise without additional appliances.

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
