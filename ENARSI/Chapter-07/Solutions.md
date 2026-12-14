# ENARSI 07 · MPLS L3VPN

[Cisco objectives](../../validation/SOURCES.md) · 2.1–2.2 · configuration extension



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R2 incident
+++ R2 target
@@ -32,7 +32,7 @@
 ip route vrf BLUE 172.16.107.1 255.255.255.255 10.107.1.1
 router bgp 65000
  no bgp default ipv4-unicast
- neighbor 172.16.107.3 remote-as 65001
+ neighbor 172.16.107.3 remote-as 65000
  neighbor 172.16.107.3 update-source Loopback0
  address-family vpnv4
   neighbor 172.16.107.3 activate
--- R3 incident
+++ R3 target
@@ -23,7 +23,7 @@
 exit
 ip vrf BLUE
  rd 65000:3
- route-target both 65000:11
+ route-target both 65000:10
 exit
 interface Gi0/1
  ip vrf forwarding BLUE
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
ip route 172.16.107.4 255.255.255.255 10.107.1.2
end
~~~

### R2

~~~ios
ip cef
mpls label protocol ldp
mpls ldp router-id Loopback0 force
router ospf 1
 network 10.107.2.0 0.0.0.3 area 0
 network 172.16.107.2 0.0.0.0 area 0
exit
interface Gi0/1
 mpls ip
exit
ip vrf BLUE
 rd 65000:2
 route-target both 65000:10
exit
interface Gi0/0
 ip vrf forwarding BLUE
 ip address 10.107.1.2 255.255.255.252
exit
ip route vrf BLUE 172.16.107.1 255.255.255.255 10.107.1.1
router bgp 65000
 no bgp default ipv4-unicast
 neighbor 172.16.107.3 remote-as 65000
 neighbor 172.16.107.3 update-source Loopback0
 address-family vpnv4
  neighbor 172.16.107.3 activate
  neighbor 172.16.107.3 send-community extended
 exit-address-family
 address-family ipv4 vrf BLUE
  redistribute static
 exit-address-family
exit
end
~~~

### R3

~~~ios
ip cef
mpls label protocol ldp
mpls ldp router-id Loopback0 force
router ospf 1
 network 10.107.2.0 0.0.0.3 area 0
 network 172.16.107.3 0.0.0.0 area 0
exit
interface Gi0/0
 mpls ip
exit
ip vrf BLUE
 rd 65000:3
 route-target both 65000:10
exit
interface Gi0/1
 ip vrf forwarding BLUE
 ip address 10.107.3.1 255.255.255.252
exit
ip route vrf BLUE 172.16.107.4 255.255.255.255 10.107.3.2
router bgp 65000
 no bgp default ipv4-unicast
 neighbor 172.16.107.2 remote-as 65000
 neighbor 172.16.107.2 update-source Loopback0
 address-family vpnv4
  neighbor 172.16.107.2 activate
  neighbor 172.16.107.2 send-community extended
 exit-address-family
 address-family ipv4 vrf BLUE
  redistribute static
 exit-address-family
exit
end
~~~

### R4

~~~ios
ip route 172.16.107.1 255.255.255.255 10.107.3.1
end
~~~

## Expected evidence

Check show mpls ldp neighbor, show mpls forwarding-table and show bgp vpnv4 unicast all summary. R2 show ip route vrf BLUE includes 172.16.107.4 but global does not. R1 ping 172.16.107.4 source Lo0 succeeds.
