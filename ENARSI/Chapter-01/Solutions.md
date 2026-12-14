# ENARSI 01 · Named EIGRP branch

[Cisco objectives](../../validation/SOURCES.md) · 1.5 / 1.9



## Repair guide

Remove obsolete statements in their original context before applying replacements. Minus lines show the incident state. Plus lines show intended state.

~~~diff
--- R1 incident
+++ R1 target
@@ -40,7 +40,7 @@
 router eigrp ACADEMY
  address-family ipv4 unicast autonomous-system 100
   topology base
-   variance 1
+   variance 2
   exit-af-topology
  exit-address-family
 exit
--- R2 incident
+++ R2 target
@@ -19,7 +19,7 @@
 exit
 key chain WAN
  key 1
-  key-string LabOnly113
+  key-string LabOnly112
  exit
 exit
 router eigrp ACADEMY
~~~

## Clean build from Configuration

Enter global configuration mode on each listed node.

### R1

~~~ios
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.101.0.0 0.0.255.255
  network 172.16.101.0 0.0.0.255
 exit-address-family
exit
key chain WAN
 key 1
  key-string LabOnly112
 exit
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  af-interface Gi0/0
   authentication mode md5
   authentication key-chain WAN
  exit-af-interface
 exit-address-family
exit
interface Gi0/1
 delay 50
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  topology base
   variance 2
  exit-af-topology
 exit-address-family
exit
end
~~~

### R2

~~~ios
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.101.0.0 0.0.255.255
  network 172.16.101.0 0.0.0.255
 exit-address-family
exit
key chain WAN
 key 1
  key-string LabOnly112
 exit
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  af-interface Gi0/0
   authentication mode md5
   authentication key-chain WAN
  exit-af-interface
 exit-address-family
exit
end
~~~

### R3

~~~ios
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.101.0.0 0.0.255.255
  network 172.16.101.0 0.0.0.255
 exit-address-family
exit
end
~~~

### R4

~~~ios
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.101.0.0 0.0.255.255
  network 172.16.101.0 0.0.0.255
 exit-address-family
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  eigrp stub connected summary
  network 192.0.2.0 0.0.0.255
  af-interface Gi0/0
   summary-address 192.0.2.0 255.255.255.0
  exit-af-interface
  af-interface Gi0/1
   summary-address 192.0.2.0 255.255.255.0
  exit-af-interface
 exit-address-family
exit
interface Loopback10
 ip address 192.0.2.1 255.255.255.128
exit
interface Loopback11
 ip address 192.0.2.129 255.255.255.128
exit
end
~~~

## Expected evidence

On R1 show ip eigrp neighbors lists two peers. Inspect show ip eigrp topology all-links and show ip route 192.0.2.0. Expect /24 only. Calculate eligibility using RD < FD and metric within variance. Confirm stub flag on R2 with show ip eigrp neighbors detail.
