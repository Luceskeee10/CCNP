# ENCOR 01 · Packet forwarding

[Cisco objectives](../../validation/SOURCES.md) · 3.2.a / 4.1 · CEF extension



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -22,5 +22,5 @@
  passive-interface Loopback0
 exit
 ip route 172.16.1.0 255.255.255.0 Null0
-ip route 172.16.1.4 255.255.255.255 Null0
+ip route 172.16.1.4 255.255.255.255 10.1.1.2
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router ospf 1
 router-id 1.1.1.1
 network 10.1.0.0 0.0.255.255 area 0
 network 172.16.1.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip route 172.16.1.0 255.255.255.0 Null0
ip route 172.16.1.4 255.255.255.255 10.1.1.2
end
~~~

### R2

~~~ios
router ospf 1
 router-id 2.2.2.2
 network 10.1.0.0 0.0.255.255 area 0
 network 172.16.1.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~ios
router ospf 1
 router-id 3.3.3.3
 network 10.1.0.0 0.0.255.255 area 0
 network 172.16.1.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~ios
router ospf 1
 router-id 4.4.4.4
 network 10.1.0.0 0.0.255.255 area 0
 network 172.16.1.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Expected evidence

On R1 compare show ip route 172.16.1.4 and show ip cef 172.16.1.4 detail. Expect the static /32 via R2. Ping 172.16.1.4 source Lo0 succeeds. Repeat for 172.16.1.99 and explain the drop using longest prefix match.
