# ENCOR 03 · Edge and root protection

[Cisco objectives](../../validation/SOURCES.md) · 3.1.c



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- SW1 incident
+++ SW1 target
@@ -32,6 +32,6 @@
  spanning-tree bpduguard enable
 exit
 interface Gi0/2
- spanning-tree guard none
+ spanning-tree guard root
 exit
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### SW1

~~~ios
spanning-tree vlan 10 priority 0
interface Gi0/3
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
interface Gi0/2
 spanning-tree guard root
exit
end
~~~

### SW2

~~~ios
interface Gi0/1
 spanning-tree guard loop
exit
end
~~~

## Expected evidence

show spanning-tree interface gi0/2 detail on SW1 shows root guard. Inspect SW1 Gi0/3 with the same command for PortFast and BPDU Guard. Confirm loop guard on SW2 Gi0/1. No inconsistent ports in steady state.
