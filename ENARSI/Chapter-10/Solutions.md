# ENARSI 10 · Dual-domain branch outage

[Cisco objectives](../../validation/SOURCES.md) · 1.4 / 1.9 / 1.10 / 4.5

Additional challenge repair on R2 — restore Gi0/1 with no shutdown. Verify bidirectional reachability before retesting monitoring or failover.

## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -11,14 +11,14 @@
 interface Loopback0
  ip address 172.16.110.1 255.255.255.255
 exit
-router eigrp 101
+router eigrp 100
  network 10.110.1.0 0.0.0.3
  network 172.16.110.1 0.0.0.0
  no auto-summary
  network 10.110.4.0 0.0.0.3
 exit
 ip sla 7
- icmp-echo 172.16.110.99
+ icmp-echo 172.16.110.4
  frequency 10
 exit
 ip sla schedule 7 life forever start-time now
--- R2 incident
+++ R2 target
@@ -31,7 +31,7 @@
 route-map E2O deny 10
  match tag 200
 exit
-route-map E2O deny 20
+route-map E2O permit 20
  set tag 100
 exit
 router eigrp 100
--- R3 incident
+++ R3 target
@@ -12,7 +12,6 @@
  ip address 172.16.110.3 255.255.255.255
 exit
 router ospf 1
- passive-interface Gi0/1
  router-id 3.3.3.3
  network 10.110.2.0 0.0.0.3
  network 10.110.3.0 0.0.0.3
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router eigrp 100
 network 10.110.1.0 0.0.0.3
 network 172.16.110.1 0.0.0.0
 no auto-summary
 network 10.110.4.0 0.0.0.3
exit
ip sla 7
 icmp-echo 172.16.110.4
 frequency 10
exit
ip sla schedule 7 life forever start-time now
track 7 ip sla 7 reachability
end
~~~

### R2

~~~ios
router eigrp 100
 network 10.110.1.0 0.0.0.3
 network 172.16.110.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.110.2.0 0.0.0.3
 network 10.110.3.0 0.0.0.3
 network 172.16.110.2 0.0.0.0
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
 network 10.110.2.0 0.0.0.3
 network 10.110.3.0 0.0.0.3
 network 172.16.110.3 0.0.0.0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.110.2.0 0.0.0.3
 network 10.110.3.0 0.0.0.3
 network 172.16.110.4 0.0.0.0
exit
end
~~~

## Expected evidence

Confirm one R1 EIGRP peer and two R3 FULL neighbors. Inspect show ip protocols and show route-map on R2. PC1 ping 172.16.110.4 succeeds in both steady state and after restoring a transit flap. R1 show track 7 returns Up.
