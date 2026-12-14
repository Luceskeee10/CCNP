# ENCOR 02 · Root election and convergence

[Cisco objectives](../../validation/SOURCES.md) · 3.1.c



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- SW1 incident
+++ SW1 target
@@ -27,5 +27,5 @@
  no shutdown
 exit
 spanning-tree mode rapid-pvst
-spanning-tree vlan 10 priority 32768
+spanning-tree vlan 10 priority 4096
 end
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### SW1

~~~ios
spanning-tree mode rapid-pvst
spanning-tree vlan 10 priority 4096
end
~~~

### SW2

~~~ios
spanning-tree mode rapid-pvst
spanning-tree vlan 10 priority 8192
end
~~~

### SW3

~~~ios
spanning-tree mode rapid-pvst
spanning-tree vlan 10 priority 12288
end
~~~

## Expected evidence

show spanning-tree vlan 10 identifies SW1 as root and one alternate parallel port on SW2. Ping PC2 from PC1 while disabling the active parallel link. Restore it and record port roles.
