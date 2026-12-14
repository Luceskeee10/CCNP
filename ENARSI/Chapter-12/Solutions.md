# ENARSI 12 · IPv6 routing incident

[Cisco objectives](../../validation/SOURCES.md) · 1.10.a–b



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R2 incident
+++ R2 target
@@ -25,6 +25,6 @@
 exit
 interface GigabitEthernet0/1
  ipv6 address 2001:db8:112:3::1/64
- ipv6 ospf 10 area 1
+ ipv6 ospf 10 area 0
 exit
 end
--- R3 incident
+++ R3 target
@@ -25,6 +25,6 @@
 exit
 interface GigabitEthernet0/1
  ipv6 address 2001:db8:112:4::1/64
- ipv6 ospf 10 area 1
+ ipv6 ospf 10 area 0
 exit
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 1.1.1.1
exit
interface Loopback0
 ipv6 address 2001:db8:112:100::1/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:112:1::1/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:112:2::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R2

~~~ios
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 2.2.2.2
exit
interface Loopback0
 ipv6 address 2001:db8:112:100::2/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:112:1::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:112:3::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R3

~~~ios
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 3.3.3.3
exit
interface Loopback0
 ipv6 address 2001:db8:112:100::3/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:112:2::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:112:4::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R4

~~~ios
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 4.4.4.4
exit
interface Loopback0
 ipv6 address 2001:db8:112:100::4/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:112:3::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:112:4::2/64
 ipv6 ospf 10 area 0
exit
end
~~~

## Expected evidence

R4 show ipv6 ospf neighbor lists two FULL peers. Check show ipv6 route ospf for R1 Lo0. Ping 2001:db8:112:100::1 from R4 Lo0. Disable one R4 uplink at a time and verify continued delivery.
