# ENCOR 06 · EIGRP feasibility

[Cisco objectives](../../validation/SOURCES.md) · 3.2.a



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R2 incident
+++ R2 target
@@ -11,7 +11,7 @@
 interface Loopback0
  ip address 172.16.6.2 255.255.255.255
 exit
-router eigrp 101
+router eigrp 100
  network 10.6.0.0 0.0.255.255
  network 172.16.6.0 0.0.0.255
  passive-interface Loopback0
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router eigrp 100
 network 10.6.0.0 0.0.255.255
 network 172.16.6.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
interface Gi0/1
 delay 50
exit
end
~~~

### R2

~~~ios
router eigrp 100
 network 10.6.0.0 0.0.255.255
 network 172.16.6.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

### R3

~~~ios
router eigrp 100
 network 10.6.0.0 0.0.255.255
 network 172.16.6.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

### R4

~~~ios
router eigrp 100
 network 10.6.0.0 0.0.255.255
 network 172.16.6.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Expected evidence

R1 show ip eigrp neighbors shows two peers. Compare show ip eigrp topology all-links with show ip route 172.16.6.4. R2 wins. Test whether R3 reported distance is strictly below feasible distance before removing the primary link.
