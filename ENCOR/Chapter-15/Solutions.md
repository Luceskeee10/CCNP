# ENCOR 15 · Model-driven management

[Cisco objectives](../../validation/SOURCES.md) · 4.6 / 6.1–6.3



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- XE1 incident
+++ XE1 target
@@ -11,7 +11,7 @@
 username labadmin privilege 15 secret LAB-ONLY-PASS
 ip http secure-server
 ip http authentication local
-no restconf
+restconf
 netconf-yang
 line vty 0 4
  login local
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### XE1

~~~ios
ip domain-name academy.test
username labadmin privilege 15 secret LAB-ONLY-PASS
ip http secure-server
ip http authentication local
restconf
netconf-yang
line vty 0 4
 login local
 transport input ssh
exit
end
~~~

## Expected evidence

Complete RSA setup. Check show platform software yang-management process and show ip http server status. From a connected management host verify NETCONF hello on TCP 830 and HTTP 200 on GET /restconf/data/ietf-interfaces:interfaces with Accept application/yang-data+json.
