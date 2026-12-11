# Troubleshooting Workflow

1. Collect symptoms and scope: who, what, since when, which VLAN, which subnet.
2. Verify L1/L2: `show interfaces status`, `show interfaces trunk`, `show spanning-tree`, `show etherchannel summary`, `show mac address-table`.
3. Verify L3: `show ip interface brief`, `show arp`, `show ip route`, `show ip cef`, `show ip protocols`.
4. Verify control plane: `show ip ospf neighbor`, `show ip ospf database`, `show ip eigrp neighbors`, `show bgp ipv4 unicast summary`.
5. Change as little as possible, record the configuration diff, and test the required route/policy rather than only ping.
6. Document root cause, impact, fix, rollback, prevention and relevant command output.

**Scoring:** analysis 30, justified verification 20, recovery 30, root-cause explanation 20. Minimum 80/100.
