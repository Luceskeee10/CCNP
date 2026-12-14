# ENARSI 06 · Encrypted single-hub DMVPN

[Cisco objectives](../../validation/SOURCES.md) · 2.3.a–e



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R3 incident
+++ R3 target
@@ -21,7 +21,7 @@
  ip nhrp nhs 192.0.2.1
  tunnel source Loopback0
  tunnel mode gre multipoint
- tunnel key 101
+ tunnel key 100
 exit
 crypto isakmp policy 10
  encr aes
--- R4 incident
+++ R4 target
@@ -29,7 +29,7 @@
  authentication pre-share
  group 14
 exit
-crypto isakmp key LAB-ONLY-ALT address 0.0.0.0
+crypto isakmp key LAB-ONLY-PSK address 0.0.0.0
 crypto ipsec transform-set LAB-SET esp-aes esp-sha-hmac
  mode transport
 exit
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.106.0.0 0.0.255.255 area 0
 network 172.16.106.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map multicast dynamic
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 14
exit
crypto isakmp key LAB-ONLY-PSK address 0.0.0.0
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
 network 10.106.0.0 0.0.255.255 area 0
 network 172.16.106.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.106.0.0 0.0.255.255 area 0
 network 172.16.106.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.3 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map 192.0.2.1 172.16.106.1
 ip nhrp map multicast 172.16.106.1
 ip nhrp nhs 192.0.2.1
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 14
exit
crypto isakmp key LAB-ONLY-PSK address 0.0.0.0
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

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.106.0.0 0.0.255.255 area 0
 network 172.16.106.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.4 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map 192.0.2.1 172.16.106.1
 ip nhrp map multicast 172.16.106.1
 ip nhrp nhs 192.0.2.1
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 14
exit
crypto isakmp key LAB-ONLY-PSK address 0.0.0.0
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

Verify loopback pings first. R1 show dmvpn must show two dynamic peers. Ping 192.0.2.4 from R3 Tunnel0 repeatedly. Check show ip nhrp for direct mapping and show crypto ipsec sa for increasing counters on the spoke pair.
