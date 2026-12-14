# ENCOR 11 · PAT and time service

[Cisco objectives](../../validation/SOURCES.md) · 3.3.a–b



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -25,7 +25,7 @@
  ip nat inside
 exit
 interface Gi0/0
- ip nat inside
+ ip nat outside
 exit
 access-list 1 permit 10.11.5.0 0.0.0.3
 ip nat inside source list 1 interface Gi0/0 overload
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.11.0.0 0.0.255.255 area 0
 network 172.16.11.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip nat inside
exit
interface Gi0/0
 ip nat outside
exit
access-list 1 permit 10.11.5.0 0.0.0.3
ip nat inside source list 1 interface Gi0/0 overload
ntp server 10.11.1.2
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.11.0.0 0.0.255.255 area 0
 network 172.16.11.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ntp master 5
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.11.0.0 0.0.255.255 area 0
 network 172.16.11.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.11.0.0 0.0.255.255 area 0
 network 172.16.11.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Expected evidence

While PC1 pings 10.11.1.2, show ip nat translations maps its address to 10.11.1.1. Check show ntp associations for a selected peer after convergence.
