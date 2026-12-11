# Final ENCOR Capstone — Multi-Domain Troubleshooting

**Time:** 120 minutes. Work in two separate EVE-NG labs to remain within the seven-node limit.

## Part A — Campus (60 min)

Use [Chapter 05](eve-ng/ENCOR/Chapter-05-VLAN-Trunks-and-EtherChannel-Bundles/README.md) and its IP addressing plan. Build RSTP with SW1 as root for VLAN10, SW2 as root for VLAN20, and LACP Po1. Have a study partner introduce two faults (VLAN allowed-list mismatch, unexpected STP root or one shutdown). Restore the campus and document which ports block and why.

## Part B — Routed Core (60 min)

Use [Chapter 09](eve-ng/ENCOR/Chapter-09-Advanced-OSPF/README.md) and its IP addressing plan. Build area 0/10, ABRs, inter-area routes, buffered logging and an IP SLA probe. Have a study partner introduce a timer mismatch and remove an SLA schedule. Restore all routes and verification.

## Acceptance Criteria

Both parts demonstrate working reachability, documented root causes, minimal fixes, before/after evidence and rollback. Score per part: requirements 25, verification 15, analysis 10; total minimum 80/100.
