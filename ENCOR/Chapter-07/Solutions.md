# ENCOR 07 · Area boundary

[Cisco objectives](../../validation/SOURCES.md) · 3.2.b



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R4 incident
+++ R4 target
@@ -14,7 +14,7 @@
  passive-interface Loopback0
 exit
 interface GigabitEthernet0/0
- ip ospf 1 area 20
+ ip ospf 1 area 10
 exit
 interface Loopback0
  ip ospf 1 area 10
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.7.0.0 0.0.255.255 area 0
 network 172.16.7.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip ospf network point-to-point
exit
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.7.0.0 0.0.255.255 area 0
 network 172.16.7.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip ospf network point-to-point
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.7.0.0 0.0.255.255 area 0
 network 172.16.7.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/1
 ip ospf 1 area 10
exit
router ospf 1
 area 10 range 172.16.7.0 255.255.255.0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.7.0.0 0.0.255.255 area 0
 network 172.16.7.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/0
 ip ospf 1 area 10
exit
interface Loopback0
 ip ospf 1 area 10
exit
end
~~~

## Expected evidence

show ip ospf neighbor shows FULL without DR on R1. R3–R4 elect DR/BDR. On R1 inspect show ip route ospf for an O IA aggregate alongside specific backbone routes.
