# ENCOR 21 · Static translation

[Cisco objectives](../../validation/SOURCES.md) · 3.3.b



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -27,7 +27,7 @@
 interface Gi0/0
  ip nat outside
 exit
-ip nat inside source static 10.21.5.1 198.51.100.10
+ip nat inside source static 10.21.5.2 198.51.100.10
 router ospf 1
  redistribute static subnets
 exit
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.21.0.0 0.0.255.255 area 0
 network 172.16.21.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip nat inside
exit
interface Gi0/0
 ip nat outside
exit
ip nat inside source static 10.21.5.2 198.51.100.10
router ospf 1
 redistribute static subnets
exit
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.21.0.0 0.0.255.255 area 0
 network 172.16.21.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip route 198.51.100.10 255.255.255.255 10.21.1.1
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.21.0.0 0.0.255.255 area 0
 network 172.16.21.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.21.0.0 0.0.255.255 area 0
 network 172.16.21.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Expected evidence

From R2 Gi0/0 ping 198.51.100.10. On R1 show ip nat translations maps the public address to PC1. Verify both interfaces with show ip nat statistics.
