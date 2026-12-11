# ENCOR 15.2 — IP Services | Troubleshooting

**Duration:** 30 minutes (suggested) · **Lab:** [Troubleshooting.unl](Troubleshooting.unl)

## Scenario and Task

You are managing an isolated enterprise practice network. First add R2 and configure HSRP. On a copy, change the HSRP group on R2 for VLAN10 to 11 and diagnose dual-active/no backup; restore group 10.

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
| 1 | SW1 Gi0/0 | SW2 Gi0/0 | L2 / no IP | L2 / no IP |
| 2 | SW1 Gi0/1 | SW2 Gi0/1 | L2 / no IP | L2 / no IP |
| 3 | SW1 Gi0/2 | SW3 Gi0/0 | L2 / no IP | L2 / no IP |
| 4 | SW2 Gi0/2 | SW4 Gi0/0 | L2 / no IP | L2 / no IP |
| 5 | SW3 Gi0/1 | SW4 Gi0/1 | L2 / no IP | L2 / no IP |
| 6 | SW3 Gi0/2 | PC1 eth0 | L2 / no IP | 192.168.10.10 |
| 7 | SW4 Gi0/2 | PC2 eth0 | L2 / no IP | 192.168.20.10 |
| 8 | SW2 Gi0/3 | R1 Gi0/0 | L2 / no IP | L2 / no IP |

### Router and loopback addresses

| Device | Interface | IPv4 address | Mask |
|---|---|---|---|
| R1 | Gi0/0.10 | 192.168.10.1 | 255.255.255.0 |
| R1 | Gi0/0.20 | 192.168.20.1 | 255.255.255.0 |

### VPCS

| Host | IP/prefix | Gateway |
|---|---|---|
| PC1 | 192.168.10.10/24 | 192.168.10.1 |
| PC2 | 192.168.20.10/24 | 192.168.20.1 |

For each host, enter `ip ADDRESS/PREFIX GATEWAY` and `save`.

**HSRP target IPs:** change R1 .1 to .2, R2 .3 on VLAN10/20; virtual .1. The table shows the original startup configuration.

## Execution

- [ ] Verify physical/logical links and local IP connectivity.
- [ ] Complete the requirements in **Scenario and Task** in order; save a copy of your working configuration before making changes.
- [ ] Record a prediction (route, port role, neighbor or policy result) and compare it with the actual outcome.
- [ ] Test normal and abnormal conditions; reverse every temporary fault.

## Verification and Acceptance

- [ ] `show standby brief`: record relevant output.
- [ ] `show ntp associations`: record relevant output.
- [ ] `show ip dhcp binding`: record relevant output.

**Pass criteria:** One Active and one Standby per VLAN; after R1 fails, R2 takes over the gateway. Requires an extra node, six network devices total.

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
