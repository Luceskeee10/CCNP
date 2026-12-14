# ENARSI 02 · NSSA translation

[Cisco objectives](../../validation/SOURCES.md) · 1.10.b–d



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R3 incident
+++ R3 target
@@ -21,6 +21,6 @@
  ip ospf 1 area 10
 exit
 router ospf 1
- area 10 stub
+ area 10 nssa
 exit
 end
--- R4 incident
+++ R4 target
@@ -24,6 +24,6 @@
 exit
 ip route 198.51.100.4 255.255.255.255 Null0
 router ospf 1
- no redistribute static
+ redistribute static subnets
 exit
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.102.0.0 0.0.255.255 area 0
 network 172.16.102.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.102.0.0 0.0.255.255 area 0
 network 172.16.102.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.102.0.0 0.0.255.255 area 0
 network 172.16.102.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/1
 ip ospf 1 area 10
exit
router ospf 1
 area 10 nssa
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.102.0.0 0.0.255.255 area 0
 network 172.16.102.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/0
 ip ospf 1 area 10
exit
interface Loopback0
 ip ospf 1 area 10
exit
router ospf 1
 area 10 nssa
exit
ip route 198.51.100.4 255.255.255.255 Null0
router ospf 1
 redistribute static subnets
exit
end
~~~

## Expected evidence

R3 show ip ospf neighbor has two FULL peers. Compare show ip ospf database nssa-external on R4 with show ip ospf database external on R1. Expect type 7 translated to type 5 and O E2 on R1.
