# ENCOR 08 · Two external paths

[Cisco objectives](../../validation/SOURCES.md) · 3.2.c



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -17,7 +17,7 @@
 exit
 router bgp 65001
  network 172.16.8.1 mask 255.255.255.255
- neighbor 10.8.1.2 remote-as 65102
+ neighbor 10.8.1.2 remote-as 65002
  neighbor 10.8.2.2 remote-as 65003
 exit
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router bgp 65001
 network 172.16.8.1 mask 255.255.255.255
 neighbor 10.8.1.2 remote-as 65002
 neighbor 10.8.2.2 remote-as 65003
exit
end
~~~

### R2

~~~ios
router bgp 65002
 network 172.16.8.2 mask 255.255.255.255
 neighbor 10.8.1.1 remote-as 65001
 neighbor 10.8.3.2 remote-as 65004
exit
end
~~~

### R3

~~~ios
router bgp 65003
 network 172.16.8.3 mask 255.255.255.255
 neighbor 10.8.2.1 remote-as 65001
 neighbor 10.8.4.2 remote-as 65004
exit
end
~~~

### R4

~~~ios
router bgp 65004
 network 172.16.8.4 mask 255.255.255.255
 neighbor 10.8.3.1 remote-as 65002
 neighbor 10.8.4.1 remote-as 65003
exit
end
~~~

## Expected evidence

R1 show ip bgp summary has two established peers. show ip bgp 172.16.8.4 displays two AS paths. Identify the selected path and explain the tie breaker.
