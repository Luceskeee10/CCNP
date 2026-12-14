# ENARSI 08 · Edge and control-plane protection

[Cisco objectives](../../validation/SOURCES.md) · 3.1–3.3



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -22,7 +22,7 @@
  passive-interface Loopback0
 exit
 ip access-list extended CONTROL-SSH
- permit tcp any any eq 23
+ permit tcp any any eq 22
 exit
 class-map match-all SSH-CONTROL
  match access-group name CONTROL-SSH
@@ -41,7 +41,7 @@
  ipv6 address 2001:DB8:108::1/64
  ipv6 traffic-filter EDGE6 in
 exit
-access-list 111 deny ip host 10.108.5.2 any
+access-list 111 permit ip host 10.108.5.2 any
 aaa new-model
 aaa authentication login VTY local
 username ops secret LabOnly901
@@ -50,7 +50,7 @@
  transport input ssh
 exit
 ipv6 access-list EDGE6
- permit tcp any any eq 23
+ deny tcp any any eq 23
  permit ipv6 any any
 exit
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.108.0.0 0.0.255.255 area 0
 network 172.16.108.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip access-list extended CONTROL-SSH
 permit tcp any any eq 22
exit
class-map match-all SSH-CONTROL
 match access-group name CONTROL-SSH
exit
policy-map CP-POLICY
 class SSH-CONTROL
  police 64000 conform-action transmit exceed-action drop
 exit
exit
control-plane
 service-policy input CP-POLICY
exit
interface Gi0/2
 ip verify unicast source reachable-via rx
 ip access-group 111 in
 ipv6 address 2001:DB8:108::1/64
 ipv6 traffic-filter EDGE6 in
exit
access-list 111 permit ip host 10.108.5.2 any
aaa new-model
aaa authentication login VTY local
username ops secret LabOnly901
line vty 0 4
 login authentication VTY
 transport input ssh
exit
ipv6 access-list EDGE6
 deny tcp any any eq 23
 permit ipv6 any any
exit
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.108.0.0 0.0.255.255 area 0
 network 172.16.108.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.108.0.0 0.0.255.255 area 0
 network 172.16.108.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.108.0.0 0.0.255.255 area 0
 network 172.16.108.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Expected evidence

PC1 ping 172.16.108.4 succeeds. Check show ip interface Gi0/2, show access-lists 111 and show ipv6 access-list EDGE6. show policy-map control-plane must classify TCP 22. Confirm VTY login list with show running-config | section line vty.
