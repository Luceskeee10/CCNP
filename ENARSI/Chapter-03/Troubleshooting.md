# ENARSI 03 · Route reflection and community policy

[Cisco objectives](../../validation/SOURCES.md) · 1.11.c–e

Open **ENARSI-03-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

Run area 0 underlay and iBGP AS 65000 over Lo0. R1 reflects for three clients. Advertise only R4 Lo10 198.51.100.4/32 in BGP. Mark it 65000:40 outbound. R1 accepts only this community from R4 and assigns local preference 180.

## Acceptance tests

R1 show ip bgp summary has three peers. Check show ip bgp 198.51.100.4 on R1 for community and on R2 for local preference 180, originator and cluster list. Verify reachability to the unchanged next hop.

After policy changes refresh the affected direction with a soft clear. Explain why an established session can deliver zero accepted routes.

Record control-plane evidence, forwarding impact, independent secondary failures and rollback. Include a negative test.
