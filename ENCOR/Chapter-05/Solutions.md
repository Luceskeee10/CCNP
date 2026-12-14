# ENCOR 05 · VRF-Lite static forwarding

[Cisco objectives](../../validation/SOURCES.md) · 2.2.a



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -22,5 +22,5 @@
  ip vrf forwarding BLUE
  ip address 192.0.2.1 255.255.255.255
 exit
-ip route 192.0.2.2 255.255.255.255 10.5.1.2
+ip route vrf BLUE 192.0.2.2 255.255.255.255 10.5.1.2
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
ip vrf BLUE
 rd 65000:10
exit
interface Gi0/0
 ip vrf forwarding BLUE
 ip address 10.5.1.1 255.255.255.252
exit
interface Lo10
 ip vrf forwarding BLUE
 ip address 192.0.2.1 255.255.255.255
exit
ip route vrf BLUE 192.0.2.2 255.255.255.255 10.5.1.2
end
~~~

### R2

~~~ios
ip vrf BLUE
 rd 65000:10
exit
interface Gi0/0
 ip vrf forwarding BLUE
 ip address 10.5.1.2 255.255.255.252
exit
interface Lo10
 ip vrf forwarding BLUE
 ip address 192.0.2.2 255.255.255.255
exit
ip route vrf BLUE 192.0.2.1 255.255.255.255 10.5.1.1
end
~~~

## Expected evidence

show ip route vrf BLUE lists the remote host. On R1 ping vrf BLUE 192.0.2.2 source Lo10 works. Global lookup must fail.
