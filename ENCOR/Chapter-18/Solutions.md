# ENCOR 18 · Inter-VLAN routing

[Cisco objectives](../../validation/SOURCES.md) · 3.1.a / 3.2 · routing extension



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -19,7 +19,7 @@
  ip address 192.168.18.1 255.255.255.0
 exit
 interface Gi0/0.20
- encapsulation dot1Q 30
+ encapsulation dot1Q 20
  ip address 172.20.18.1 255.255.255.0
 exit
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
interface Gi0/0
 no ip address
exit
interface Gi0/0.10
 encapsulation dot1Q 10
 ip address 192.168.18.1 255.255.255.0
exit
interface Gi0/0.20
 encapsulation dot1Q 20
 ip address 172.20.18.1 255.255.255.0
exit
end
~~~

### R2

~~~ios
interface Gi0/0
 no ip address
exit
interface Gi0/0.10
 encapsulation dot1Q 10
 ip address 192.168.18.2 255.255.255.0
exit
interface Gi0/0.20
 encapsulation dot1Q 20
 ip address 172.20.18.2 255.255.255.0
exit
end
~~~

### SW1

~~~ios
interface Gi0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 10,20
exit
interface Gi0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 10,20
exit
interface Gi0/3
 switchport access vlan 20
exit
end
~~~

## Expected evidence

Use PC1 gateway 192.168.18.1 and PC2 address 172.20.18.12/24 gateway 172.20.18.1 instead of the baseline. Ping PC2 from PC1. Verify show interfaces trunk and show ip route connected on R1.
