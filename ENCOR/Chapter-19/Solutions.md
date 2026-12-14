# ENCOR 19 · MST region and load sharing

[Cisco objectives](../../validation/SOURCES.md) · 3.1.c



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- SW3 incident
+++ SW3 target
@@ -23,7 +23,7 @@
 exit
 spanning-tree mst configuration
  name HQ
- revision 2
+ revision 1
  instance 1 vlan 10
  instance 2 vlan 20
 exit
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### SW1

~~~ios
spanning-tree mst configuration
 name HQ
 revision 1
 instance 1 vlan 10
 instance 2 vlan 20
exit
spanning-tree mode mst
spanning-tree mst 1 priority 4096
end
~~~

### SW2

~~~ios
spanning-tree mst configuration
 name HQ
 revision 1
 instance 1 vlan 10
 instance 2 vlan 20
exit
spanning-tree mode mst
spanning-tree mst 2 priority 4096
end
~~~

### SW3

~~~ios
spanning-tree mst configuration
 name HQ
 revision 1
 instance 1 vlan 10
 instance 2 vlan 20
exit
spanning-tree mode mst
end
~~~

## Expected evidence

Compare show spanning-tree mst configuration on all switches. Expect identical mappings and revision. Verify instance roots using show spanning-tree mst 1 and show spanning-tree mst 2. Confirm PC connectivity.
