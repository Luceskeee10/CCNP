# ENCOR 04 · Campus aggregation

[Cisco objectives](../../validation/SOURCES.md) · 3.1.a–b



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- SW1 incident
+++ SW1 target
@@ -28,7 +28,7 @@
 exit
 interface Gi0/0
  switchport trunk allowed vlan 10,20
- channel-group 1 mode passive
+ channel-group 1 mode active
 exit
 interface Gi0/1
  switchport trunk allowed vlan 10,20
--- SW2 incident
+++ SW2 target
@@ -22,7 +22,7 @@
 exit
 interface Gi0/0
  switchport trunk allowed vlan 10,20
- channel-group 1 mode passive
+ channel-group 1 mode active
 exit
 interface Gi0/1
  switchport trunk allowed vlan 10,20
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### SW1

~~~ios
interface Gi0/0
 switchport trunk allowed vlan 10,20
 channel-group 1 mode active
exit
interface Gi0/1
 switchport trunk allowed vlan 10,20
 channel-group 1 mode active
exit
end
~~~

### SW2

~~~ios
interface Gi0/0
 switchport trunk allowed vlan 10,20
 channel-group 1 mode active
exit
interface Gi0/1
 switchport trunk allowed vlan 10,20
 channel-group 1 mode active
exit
end
~~~

## Expected evidence

show etherchannel summary shows Po1(SU) with two P members. Check show interfaces trunk and show lacp neighbor.
