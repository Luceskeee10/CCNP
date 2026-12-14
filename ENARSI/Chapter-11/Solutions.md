# ENARSI 11 · Backbone repair and filtering

[Cisco objectives](../../validation/SOURCES.md) · 1.10.c / 1.3



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R2 incident
+++ R2 target
@@ -24,6 +24,6 @@
  ip ospf 1 area 10
 exit
 router ospf 1
- area 10 virtual-link 4.4.4.4
+ area 10 virtual-link 3.3.3.3
 exit
 end
--- R3 incident
+++ R3 target
@@ -26,7 +26,7 @@
 router ospf 1
  area 10 virtual-link 2.2.2.2
 exit
-ip prefix-list EXPORT permit 192.0.2.20/32
+ip prefix-list EXPORT deny 192.0.2.20/32
 ip prefix-list EXPORT permit 0.0.0.0/0 le 32
 router ospf 1
  area 20 filter-list prefix EXPORT out
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
exit
interface Loopback0
 ip ospf 1 area 0
exit
interface Gi0/0
 ip ospf 1 area 0
exit
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
exit
interface Loopback0
 ip ospf 1 area 0
exit
interface Gi0/0
 ip ospf 1 area 0
exit
interface Gi0/1
 ip ospf 1 area 10
exit
router ospf 1
 area 10 virtual-link 3.3.3.3
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
exit
interface Loopback0
 ip ospf 1 area 10
exit
interface Gi0/0
 ip ospf 1 area 10
exit
interface Gi0/1
 ip ospf 1 area 20
exit
router ospf 1
 area 10 virtual-link 2.2.2.2
exit
ip prefix-list EXPORT deny 192.0.2.20/32
ip prefix-list EXPORT permit 0.0.0.0/0 le 32
router ospf 1
 area 20 filter-list prefix EXPORT out
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
exit
interface Loopback0
 ip ospf 1 area 20
exit
interface Gi0/0
 ip ospf 1 area 20
exit
interface Loopback20
 ip address 192.0.2.20 255.255.255.255
 ip ospf 1 area 20
exit
end
~~~

## Expected evidence

R2 show ip ospf virtual-links indicates adjacency with 3.3.3.3. R1 show ip route 172.16.111.4 shows O IA. R3 retains 192.0.2.20 while R1 must lack its type 3 LSA. Explain why testing the filter before restoring area 0 is inconclusive.
