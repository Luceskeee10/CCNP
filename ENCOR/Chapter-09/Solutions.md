# ENCOR 09 · Multicast distribution

[Cisco objectives](../../validation/SOURCES.md) · 3.3.d



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R3 incident
+++ R3 target
@@ -23,7 +23,7 @@
  ip pim sparse-mode
 exit
 interface Gi0/1
- no ip pim sparse-mode
+ ip pim sparse-mode
 exit
 interface Loopback0
  ip pim sparse-mode
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.9.0.0 0.0.255.255 area 0
 network 172.16.9.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip multicast-routing
ip pim rp-address 172.16.9.2
interface Gi0/0
 ip pim sparse-mode
exit
interface Loopback0
 ip pim sparse-mode
exit
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.9.0.0 0.0.255.255 area 0
 network 172.16.9.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip multicast-routing
ip pim rp-address 172.16.9.2
interface Gi0/0
 ip pim sparse-mode
exit
interface Gi0/1
 ip pim sparse-mode
exit
interface Loopback0
 ip pim sparse-mode
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.9.0.0 0.0.255.255 area 0
 network 172.16.9.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip multicast-routing
ip pim rp-address 172.16.9.2
interface Gi0/0
 ip pim sparse-mode
exit
interface Gi0/1
 ip pim sparse-mode
exit
interface Loopback0
 ip pim sparse-mode
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.9.0.0 0.0.255.255 area 0
 network 172.16.9.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip multicast-routing
ip pim rp-address 172.16.9.2
interface Gi0/0
 ip pim sparse-mode
exit
interface Loopback0
 ip pim sparse-mode
exit
interface Loopback0
 ip igmp join-group 239.10.10.10
exit
end
~~~

## Expected evidence

R3 show ip pim neighbor lists two peers. On R4 show ip igmp groups includes the join and show ip rpf 172.16.9.1 points to R3. Send repeated multicast pings from R1 Lo0 and inspect show ip mroute for source state.
