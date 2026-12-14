# ENARSI 04 · Mutual redistribution

[Cisco objectives](../../validation/SOURCES.md) · 1.1–1.4



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R2 incident
+++ R2 target
@@ -25,13 +25,13 @@
 route-map O2E deny 10
  match tag 100
 exit
-route-map O2E deny 20
+route-map O2E permit 20
  set tag 200
 exit
 route-map E2O deny 10
  match tag 200
 exit
-route-map E2O deny 20
+route-map E2O permit 20
  set tag 100
 exit
 router eigrp 100
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router eigrp 100
 network 10.104.1.0 0.0.0.3
 network 172.16.104.1 0.0.0.0
 no auto-summary
 network 10.104.4.0 0.0.0.3
exit
end
~~~

### R2

~~~ios
router eigrp 100
 network 10.104.1.0 0.0.0.3
 network 172.16.104.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.104.2.0 0.0.0.3
 network 10.104.3.0 0.0.0.3
 network 172.16.104.2 0.0.0.0
exit
route-map O2E deny 10
 match tag 100
exit
route-map O2E permit 20
 set tag 200
exit
route-map E2O deny 10
 match tag 200
exit
route-map E2O permit 20
 set tag 100
exit
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500 route-map O2E
exit
router ospf 1
 redistribute eigrp 100 subnets route-map E2O
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.104.2.0 0.0.0.3
 network 10.104.3.0 0.0.0.3
 network 172.16.104.3 0.0.0.0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.104.2.0 0.0.0.3
 network 10.104.3.0 0.0.0.3
 network 172.16.104.4 0.0.0.0
exit
end
~~~

## Expected evidence

R1 show ip route 172.16.104.4 should be D EX with AD 170. R4 show ip route 172.16.104.1 should be O E2 with AD 110. Check show route-map and show ip ospf database external. Ping across domains using loopback sources.
