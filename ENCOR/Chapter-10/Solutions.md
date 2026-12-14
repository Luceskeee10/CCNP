# ENCOR 10 · QoS at the WAN edge

[Cisco objectives](../../validation/SOURCES.md) · 1.4



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -15,7 +15,7 @@
 interface Loopback0
  ip address 172.16.10.1 255.255.255.255
 exit
-access-list 110 permit tcp any any
+access-list 110 permit icmp any any
 class-map match-all PROBE
  match access-group 110
 exit
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
access-list 110 permit icmp any any
class-map match-all PROBE
 match access-group 110
exit
policy-map MARK
 class PROBE
  set dscp af31
  police 128000 8000 conform-action transmit exceed-action drop
 exit
exit
interface Gi0/2
 service-policy input MARK
exit
policy-map WAN
 class class-default
  shape average 1000000
 exit
exit
interface Gi0/0
 service-policy output WAN
exit
end
~~~

## Expected evidence

Ping 10.10.1.2 from PC1 after adding a return route on R2 or use 10.10.1.1 as target for ingress only. show policy-map interface Gi0/2 shows matching packets. Check Gi0/0 for the shaping rate.
