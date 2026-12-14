# ENCOR 13 · Flow visibility and probes

[Cisco objectives](../../validation/SOURCES.md) · 4.1–4.2 / 4.4



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -37,7 +37,7 @@
 logging buffered 16384 informational
 service timestamps log datetime msec
 ip sla 1
- icmp-echo 172.16.13.99
+ icmp-echo 172.16.13.4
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
 network 10.13.0.0 0.0.255.255 area 0
 network 172.16.13.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
flow record LAB-REC
 match ipv4 source address
 match ipv4 destination address
 collect counter bytes long
 collect counter packets long
exit
flow monitor LAB-MON
 record LAB-REC
 cache timeout active 60
exit
interface Gi0/2
 ip flow monitor LAB-MON input
exit
logging buffered 16384 informational
service timestamps log datetime msec
ip sla 1
 icmp-echo 172.16.13.4
 frequency 5
exit
ip sla schedule 1 life forever start-time now
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.13.0.0 0.0.255.255 area 0
 network 172.16.13.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.13.0.0 0.0.255.255 area 0
 network 172.16.13.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.13.0.0 0.0.255.255 area 0
 network 172.16.13.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Expected evidence

PC1 pings 172.16.13.4. R1 show flow monitor LAB-MON cache lists this pair. show ip sla statistics reports OK. Check show logging after a controlled interface flap.
