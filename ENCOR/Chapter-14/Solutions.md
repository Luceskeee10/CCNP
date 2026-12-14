# ENCOR 14 · Device access controls

[Cisco objectives](../../validation/SOURCES.md) · 5.1 / 5.2.a



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -18,7 +18,7 @@
 username operator privilege 15 secret LabOnly901
 aaa new-model
 aaa authentication login OPS local
-access-list 12 permit host 10.14.2.2
+access-list 12 permit host 10.14.1.2
 line vty 0 4
  login authentication OPS
  access-class 12 in
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
username operator privilege 15 secret LabOnly901
aaa new-model
aaa authentication login OPS local
access-list 12 permit host 10.14.1.2
line vty 0 4
 login authentication OPS
 access-class 12 in
 transport input ssh
exit
end
~~~

## Expected evidence

Inspect show access-lists 12 and show running-config | section line vty. Only the R2 address should match. For live login generate RSA keys as described in setup and test from R2 and R3.
