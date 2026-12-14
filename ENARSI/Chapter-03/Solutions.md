# ENARSI 03 · Route reflection and community policy

[Cisco objectives](../../validation/SOURCES.md) · 1.11.c–e



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R2 incident
+++ R2 target
@@ -18,7 +18,7 @@
  passive-interface Loopback0
 exit
 router bgp 65000
- neighbor 172.16.103.1 remote-as 65011
+ neighbor 172.16.103.1 remote-as 65000
  neighbor 172.16.103.1 update-source Loopback0
 exit
 end
--- R4 incident
+++ R4 target
@@ -30,7 +30,7 @@
  set community 65000:40
 exit
 router bgp 65000
- neighbor 172.16.103.1 send-community extended
+ neighbor 172.16.103.1 send-community
  neighbor 172.16.103.1 route-map COLOR out
 exit
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.103.0.0 0.0.255.255 area 0
 network 172.16.103.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.103.2 remote-as 65000
 neighbor 172.16.103.2 update-source Loopback0
 neighbor 172.16.103.2 route-reflector-client
 neighbor 172.16.103.3 remote-as 65000
 neighbor 172.16.103.3 update-source Loopback0
 neighbor 172.16.103.3 route-reflector-client
 neighbor 172.16.103.4 remote-as 65000
 neighbor 172.16.103.4 update-source Loopback0
 neighbor 172.16.103.4 route-reflector-client
exit
ip bgp-community new-format
ip community-list standard GOLD permit 65000:40
route-map IMPORT permit 10
 match community GOLD
 set local-preference 180
exit
router bgp 65000
 neighbor 172.16.103.4 route-map IMPORT in
exit
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.103.0.0 0.0.255.255 area 0
 network 172.16.103.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.103.1 remote-as 65000
 neighbor 172.16.103.1 update-source Loopback0
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.103.0.0 0.0.255.255 area 0
 network 172.16.103.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.103.1 remote-as 65000
 neighbor 172.16.103.1 update-source Loopback0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.103.0.0 0.0.255.255 area 0
 network 172.16.103.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Loopback10
 ip address 198.51.100.4 255.255.255.255
exit
router bgp 65000
 neighbor 172.16.103.1 remote-as 65000
 neighbor 172.16.103.1 update-source Loopback0
 network 198.51.100.4 mask 255.255.255.255
exit
ip bgp-community new-format
route-map COLOR permit 10
 set community 65000:40
exit
router bgp 65000
 neighbor 172.16.103.1 send-community
 neighbor 172.16.103.1 route-map COLOR out
exit
end
~~~

## Expected evidence

R1 show ip bgp summary has three peers. Check show ip bgp 198.51.100.4 on R1 for community and on R2 for local preference 180, originator and cluster list. Verify reachability to the unchanged next hop.
