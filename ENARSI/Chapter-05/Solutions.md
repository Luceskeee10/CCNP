# ENARSI 05 · PBR and route filtering

[Cisco objectives](../../validation/SOURCES.md) · 1.2 / 1.3 / 1.6



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -24,7 +24,7 @@
 access-list 10 permit 10.105.5.0 0.0.0.3
 route-map PBR permit 10
  match ip address 10
- set ip next-hop 10.105.1.2
+ set ip next-hop 10.105.2.2
 exit
 interface Gi0/2
  ip policy route-map PBR
--- R2 incident
+++ R2 target
@@ -17,7 +17,7 @@
  network 172.16.105.0 0.0.0.255 area 0
  passive-interface Loopback0
 exit
-ip prefix-list HIDE seq 5 deny 172.16.105.4/32
+ip prefix-list HIDE seq 5 deny 172.16.105.3/32
 ip prefix-list HIDE seq 10 permit 0.0.0.0/0 le 32
 router ospf 1
  distribute-list prefix HIDE in
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.105.0.0 0.0.255.255 area 0
 network 172.16.105.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
access-list 10 permit 10.105.5.0 0.0.0.3
route-map PBR permit 10
 match ip address 10
 set ip next-hop 10.105.2.2
exit
interface Gi0/2
 ip policy route-map PBR
exit
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.105.0.0 0.0.255.255 area 0
 network 172.16.105.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip prefix-list HIDE seq 5 deny 172.16.105.3/32
ip prefix-list HIDE seq 10 permit 0.0.0.0/0 le 32
router ospf 1
 distribute-list prefix HIDE in
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.105.0.0 0.0.255.255 area 0
 network 172.16.105.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.105.0.0 0.0.255.255 area 0
 network 172.16.105.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Expected evidence

PC1 trace 172.16.105.4 crosses R3. Check show route-map PBR matches. R2 show ip route 172.16.105.3 has no /32 while show ip ospf database router 3.3.3.3 retains the LSA. Confirm R4 Lo0 remains installed.
