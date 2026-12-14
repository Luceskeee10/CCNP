# ENCOR 20 · VRRP and routed failover

[Cisco objectives](../../validation/SOURCES.md) · 3.3.c



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R2 incident
+++ R2 target
@@ -13,7 +13,7 @@
 exit
 interface Gi0/0
  vrrp 10 ip 192.168.20.254
- vrrp 10 priority 120
+ vrrp 10 priority 100
  vrrp 10 preempt
 exit
 ip route 172.16.20.1 255.255.255.255 10.20.5.1
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
interface Gi0/0
 vrrp 10 ip 192.168.20.254
 vrrp 10 priority 110
 vrrp 10 preempt
exit
ip route 172.16.20.2 255.255.255.255 10.20.5.2
end
~~~

### R2

~~~ios
interface Gi0/0
 vrrp 10 ip 192.168.20.254
 vrrp 10 priority 100
 vrrp 10 preempt
exit
ip route 172.16.20.1 255.255.255.255 10.20.5.1
end
~~~

## Expected evidence

show vrrp brief shows R1 master. PC2 ping 172.16.20.2 should recover after disabling R1 Gi0/0. Restore and verify preemption.
