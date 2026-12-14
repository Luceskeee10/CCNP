# ENCOR 16 · Redundant campus gateway

[Cisco objectives](../../validation/SOURCES.md) · 1.1 / 3.3.c

Additional challenge repair on R2 — restore Gi0/1 with no shutdown. Verify bidirectional reachability before retesting monitoring or failover.

## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -13,7 +13,7 @@
 exit
 interface Gi0/0
  standby 10 ip 192.168.16.254
- standby 10 priority 90
+ standby 10 priority 110
  standby 10 preempt
 exit
 ip route 172.16.16.2 255.255.255.255 10.16.5.2
--- R2 incident
+++ R2 target
@@ -12,7 +12,7 @@
  ip address 172.16.16.2 255.255.255.255
 exit
 interface Gi0/0
- standby 11 ip 192.168.16.254
+ standby 10 ip 192.168.16.254
  standby 10 priority 100
  standby 10 preempt
 exit
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
interface Gi0/0
 standby 10 ip 192.168.16.254
 standby 10 priority 110
 standby 10 preempt
exit
ip route 172.16.16.2 255.255.255.255 10.16.5.2
end
~~~

### R2

~~~ios
interface Gi0/0
 standby 10 ip 192.168.16.254
 standby 10 priority 100
 standby 10 preempt
exit
ip route 172.16.16.1 255.255.255.255 10.16.5.1
end
~~~

## Expected evidence

show standby brief identifies R1 active and R2 standby. From PC1 ping 172.16.16.2 before and after shutting R1 Gi0/0. Restore it and time recovery.
