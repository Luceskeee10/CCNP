# ENCOR 12 · Protected GRE

[Cisco objectives](../../validation/SOURCES.md) · 2.2.b



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R4 incident
+++ R4 target
@@ -20,7 +20,7 @@
 interface Tunnel0
  ip address 192.0.2.2 255.255.255.252
  tunnel source Loopback0
- tunnel destination 172.16.12.2
+ tunnel destination 172.16.12.1
 exit
 crypto isakmp policy 10
  encr aes
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.12.0.0 0.0.255.255 area 0
 network 172.16.12.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.12.4
exit
crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 14
exit
crypto isakmp key LAB-ONLY-PSK address 172.16.12.4
crypto ipsec transform-set LAB-SET esp-aes esp-sha-hmac
 mode transport
exit
crypto ipsec profile LAB-IPSEC
 set transform-set LAB-SET
exit
interface Tunnel0
 tunnel protection ipsec profile LAB-IPSEC
exit
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.12.0.0 0.0.255.255 area 0
 network 172.16.12.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.12.0.0 0.0.255.255 area 0
 network 172.16.12.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.12.0.0 0.0.255.255 area 0
 network 172.16.12.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.2 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.12.1
exit
crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 14
exit
crypto isakmp key LAB-ONLY-PSK address 172.16.12.1
crypto ipsec transform-set LAB-SET esp-aes esp-sha-hmac
 mode transport
exit
crypto ipsec profile LAB-IPSEC
 set transform-set LAB-SET
exit
interface Tunnel0
 tunnel protection ipsec profile LAB-IPSEC
exit
end
~~~

## Expected evidence

Ping 192.0.2.2 from R1. Check show interface Tunnel0, show crypto isakmp sa and show crypto ipsec sa. Expect bidirectional encapsulation and decapsulation increments.
