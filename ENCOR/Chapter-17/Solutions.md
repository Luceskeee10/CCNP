# ENCOR 17 · Remote port analysis

[Cisco objectives](../../validation/SOURCES.md) · 4.3



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- SW1 incident
+++ SW1 target
@@ -32,6 +32,6 @@
 interface Gi0/1
  shutdown
 exit
-monitor session 1 source interface Gi0/1 both
+monitor session 1 source interface Gi0/3 both
 monitor session 1 destination remote vlan 90
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### SW1

~~~ios
vlan 90
 remote-span
exit
interface Gi0/1
 shutdown
exit
monitor session 1 source interface Gi0/3 both
monitor session 1 destination remote vlan 90
end
~~~

### SW2

~~~ios
vlan 90
 remote-span
exit
end
~~~

### SW3

~~~ios
vlan 90
 remote-span
exit
monitor session 1 source remote vlan 90
monitor session 1 destination interface Gi0/2
end
~~~

## Expected evidence

show monitor session 1 on SW1 and SW3 should connect the PC1 edge through VLAN 90 to the analyzer. Check show interfaces trunk. Generate ARP from PC1 and capture on the PC2 link using EVE.
