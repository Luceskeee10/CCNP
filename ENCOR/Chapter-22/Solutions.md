# ENCOR 22 · Internal BGP mesh

[Cisco objectives](../../validation/SOURCES.md) · 3.2.c · iBGP extension



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -27,7 +27,7 @@
  neighbor 172.16.22.2 update-source Loopback0
  neighbor 172.16.22.3 remote-as 65000
  neighbor 172.16.22.3 update-source Loopback0
- neighbor 172.16.22.4 remote-as 65001
+ neighbor 172.16.22.4 remote-as 65000
  neighbor 172.16.22.4 update-source Loopback0
 exit
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.22.0.0 0.0.255.255 area 0
 network 172.16.22.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.22.1 mask 255.255.255.255
 neighbor 172.16.22.2 remote-as 65000
 neighbor 172.16.22.2 update-source Loopback0
 neighbor 172.16.22.3 remote-as 65000
 neighbor 172.16.22.3 update-source Loopback0
 neighbor 172.16.22.4 remote-as 65000
 neighbor 172.16.22.4 update-source Loopback0
exit
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.22.0.0 0.0.255.255 area 0
 network 172.16.22.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.22.2 mask 255.255.255.255
 neighbor 172.16.22.1 remote-as 65000
 neighbor 172.16.22.1 update-source Loopback0
 neighbor 172.16.22.3 remote-as 65000
 neighbor 172.16.22.3 update-source Loopback0
 neighbor 172.16.22.4 remote-as 65000
 neighbor 172.16.22.4 update-source Loopback0
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.22.0.0 0.0.255.255 area 0
 network 172.16.22.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.22.3 mask 255.255.255.255
 neighbor 172.16.22.1 remote-as 65000
 neighbor 172.16.22.1 update-source Loopback0
 neighbor 172.16.22.2 remote-as 65000
 neighbor 172.16.22.2 update-source Loopback0
 neighbor 172.16.22.4 remote-as 65000
 neighbor 172.16.22.4 update-source Loopback0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.22.0.0 0.0.255.255 area 0
 network 172.16.22.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.22.4 mask 255.255.255.255
 neighbor 172.16.22.1 remote-as 65000
 neighbor 172.16.22.1 update-source Loopback0
 neighbor 172.16.22.2 remote-as 65000
 neighbor 172.16.22.2 update-source Loopback0
 neighbor 172.16.22.3 remote-as 65000
 neighbor 172.16.22.3 update-source Loopback0
exit
interface Lo10
 ip address 198.51.100.4 255.255.255.255
exit
router bgp 65000
 network 198.51.100.4 mask 255.255.255.255
exit
end
~~~

## Expected evidence

On R1 show ip bgp summary has three peers. show ip route 198.51.100.4 reports an internal BGP route. Explain why other clients cannot relay it in a plain mesh.
