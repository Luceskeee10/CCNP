# ENARSI 09 · Branch infrastructure services

[Cisco objectives](../../validation/SOURCES.md) · 4.2–4.5



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -22,13 +22,13 @@
  passive-interface Loopback0
 exit
 interface Gi0/2
- ip helper-address 172.16.109.3
+ ip helper-address 172.16.109.4
 exit
 logging buffered 16384 informational
 snmp-server community LabRead RO 15
-access-list 15 permit host 172.16.109.3
+access-list 15 permit host 172.16.109.2
 ip sla 1
- icmp-echo 172.16.109.99
+ icmp-echo 172.16.109.4
  frequency 5
 exit
 ip sla schedule 1 life forever start-time now
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.109.0.0 0.0.255.255 area 0
 network 172.16.109.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip helper-address 172.16.109.4
exit
logging buffered 16384 informational
snmp-server community LabRead RO 15
access-list 15 permit host 172.16.109.2
ip sla 1
 icmp-echo 172.16.109.4
 frequency 5
exit
ip sla schedule 1 life forever start-time now
track 1 ip sla 1 reachability
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.109.0.0 0.0.255.255 area 0
 network 172.16.109.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.109.0.0 0.0.255.255 area 0
 network 172.16.109.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.109.0.0 0.0.255.255 area 0
 network 172.16.109.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip dhcp pool REMOTE
 network 10.109.5.0 255.255.255.252
 default-router 10.109.5.1
exit
ip dhcp excluded-address 10.109.5.1
end
~~~

## Expected evidence

Use ip dhcp on PC1 instead of static setup. R4 show ip dhcp binding lists 10.109.5.2. Check R1 show track 1 for Up, show logging for buffer level and show access-lists 15 for the authorized source.
