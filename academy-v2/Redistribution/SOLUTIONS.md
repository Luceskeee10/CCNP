# Instructor references — Redistribution

These are offline-generated intended configurations; feature-dependent commands require live verification.

## Lab 091

**mutual — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.91.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.91.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.91.1 255.255.255.255
exit
router eigrp 100
 network 10.91.1.0 0.0.0.3
 network 172.16.91.1 0.0.0.0
 no auto-summary
 network 10.91.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.91.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.91.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.91.2 255.255.255.255
exit
router eigrp 100
 network 10.91.1.0 0.0.0.3
 network 172.16.91.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.91.2.0 0.0.0.3
 network 10.91.3.0 0.0.0.3
 network 172.16.91.2 0.0.0.0
exit
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500
exit
router ospf 1
 redistribute eigrp 100 subnets
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.91.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.91.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.91.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.91.2.0 0.0.0.3
 network 10.91.3.0 0.0.0.3
 network 172.16.91.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.91.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.91.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.91.2.0 0.0.0.3
 network 10.91.3.0 0.0.0.3
 network 172.16.91.4 0.0.0.0
exit
end
~~~

## Lab 092

**mutual — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
router eigrp 100
 no redistribute ospf 1
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.92.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.92.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.92.1 255.255.255.255
exit
router eigrp 100
 network 10.92.1.0 0.0.0.3
 network 172.16.92.1 0.0.0.0
 no auto-summary
 network 10.92.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.92.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.92.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.92.2 255.255.255.255
exit
router eigrp 100
 network 10.92.1.0 0.0.0.3
 network 172.16.92.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.92.2.0 0.0.0.3
 network 10.92.3.0 0.0.0.3
 network 172.16.92.2 0.0.0.0
exit
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500
exit
router ospf 1
 redistribute eigrp 100 subnets
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.92.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.92.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.92.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.92.2.0 0.0.0.3
 network 10.92.3.0 0.0.0.3
 network 172.16.92.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.92.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.92.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.92.2.0 0.0.0.3
 network 10.92.3.0 0.0.0.3
 network 172.16.92.4 0.0.0.0
exit
end
~~~

## Lab 093

**tags — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.93.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.93.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.93.1 255.255.255.255
exit
router eigrp 100
 network 10.93.1.0 0.0.0.3
 network 172.16.93.1 0.0.0.0
 no auto-summary
 network 10.93.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.93.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.93.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.93.2 255.255.255.255
exit
router eigrp 100
 network 10.93.1.0 0.0.0.3
 network 172.16.93.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.93.2.0 0.0.0.3
 network 10.93.3.0 0.0.0.3
 network 172.16.93.2 0.0.0.0
exit
route-map O2E deny 10
 match tag 100
exit
route-map O2E permit 20
 set tag 200
exit
route-map E2O deny 10
 match tag 200
exit
route-map E2O permit 20
 set tag 100
exit
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500 route-map O2E
exit
router ospf 1
 redistribute eigrp 100 subnets route-map E2O
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.93.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.93.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.93.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.93.2.0 0.0.0.3
 network 10.93.3.0 0.0.0.3
 network 172.16.93.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.93.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.93.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.93.2.0 0.0.0.3
 network 10.93.3.0 0.0.0.3
 network 172.16.93.4 0.0.0.0
exit
end
~~~

## Lab 094

**tags — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
route-map O2E permit 20
 set tag 100
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.94.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.94.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.94.1 255.255.255.255
exit
router eigrp 100
 network 10.94.1.0 0.0.0.3
 network 172.16.94.1 0.0.0.0
 no auto-summary
 network 10.94.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.94.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.94.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.94.2 255.255.255.255
exit
router eigrp 100
 network 10.94.1.0 0.0.0.3
 network 172.16.94.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.94.2.0 0.0.0.3
 network 10.94.3.0 0.0.0.3
 network 172.16.94.2 0.0.0.0
exit
route-map O2E deny 10
 match tag 100
exit
route-map O2E permit 20
 set tag 200
exit
route-map E2O deny 10
 match tag 200
exit
route-map E2O permit 20
 set tag 100
exit
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500 route-map O2E
exit
router ospf 1
 redistribute eigrp 100 subnets route-map E2O
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.94.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.94.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.94.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.94.2.0 0.0.0.3
 network 10.94.3.0 0.0.0.3
 network 172.16.94.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.94.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.94.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.94.2.0 0.0.0.3
 network 10.94.3.0 0.0.0.3
 network 172.16.94.4 0.0.0.0
exit
end
~~~

## Lab 095

**seed-metric — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.95.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.95.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.95.1 255.255.255.255
exit
router eigrp 100
 network 10.95.1.0 0.0.0.3
 network 172.16.95.1 0.0.0.0
 no auto-summary
 network 10.95.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.95.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.95.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.95.2 255.255.255.255
exit
router eigrp 100
 network 10.95.1.0 0.0.0.3
 network 172.16.95.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.95.2.0 0.0.0.3
 network 10.95.3.0 0.0.0.3
 network 172.16.95.2 0.0.0.0
exit
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.95.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.95.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.95.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.95.2.0 0.0.0.3
 network 10.95.3.0 0.0.0.3
 network 172.16.95.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.95.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.95.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.95.2.0 0.0.0.3
 network 10.95.3.0 0.0.0.3
 network 172.16.95.4 0.0.0.0
exit
end
~~~

## Lab 096

**seed-metric — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
router eigrp 100
 no redistribute ospf 1
 redistribute ospf 1
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.96.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.96.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.96.1 255.255.255.255
exit
router eigrp 100
 network 10.96.1.0 0.0.0.3
 network 172.16.96.1 0.0.0.0
 no auto-summary
 network 10.96.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.96.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.96.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.96.2 255.255.255.255
exit
router eigrp 100
 network 10.96.1.0 0.0.0.3
 network 172.16.96.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.96.2.0 0.0.0.3
 network 10.96.3.0 0.0.0.3
 network 172.16.96.2 0.0.0.0
exit
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.96.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.96.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.96.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.96.2.0 0.0.0.3
 network 10.96.3.0 0.0.0.3
 network 172.16.96.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.96.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.96.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.96.2.0 0.0.0.3
 network 10.96.3.0 0.0.0.3
 network 172.16.96.4 0.0.0.0
exit
end
~~~

## Lab 097

**static-ospf — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.97.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.97.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.97.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.97.0.0 0.0.255.255 area 0
 network 172.16.97.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.97.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.97.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.97.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.97.0.0 0.0.255.255 area 0
 network 172.16.97.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.97.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.97.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.97.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.97.0.0 0.0.255.255 area 0
 network 172.16.97.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.97.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.97.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.97.0.0 0.0.255.255 area 0
 network 172.16.97.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip route 198.51.100.4 255.255.255.255 Null0
router ospf 1
 redistribute static subnets
exit
end
~~~

## Lab 098

**static-ospf — Troubleshooting**

Injected changes (diagnostic spoilers):

**R4:**
~~~cisco
router ospf 1
 no redistribute static subnets
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.98.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.98.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.98.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.98.0.0 0.0.255.255 area 0
 network 172.16.98.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.98.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.98.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.98.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.98.0.0 0.0.255.255 area 0
 network 172.16.98.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.98.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.98.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.98.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.98.0.0 0.0.255.255 area 0
 network 172.16.98.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.98.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.98.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.98.0.0 0.0.255.255 area 0
 network 172.16.98.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip route 198.51.100.4 255.255.255.255 Null0
router ospf 1
 redistribute static subnets
exit
end
~~~

## Lab 099

**administrative-distance — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.99.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.99.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.99.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.99.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.99.0.0 0.0.255.255 area 0
 network 172.16.99.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip route 172.16.99.4 255.255.255.255 10.99.1.2 200
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.99.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.99.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.99.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.99.0.0 0.0.255.255 area 0
 network 172.16.99.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.99.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.99.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.99.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.99.0.0 0.0.255.255 area 0
 network 172.16.99.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.99.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.99.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.99.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.99.0.0 0.0.255.255 area 0
 network 172.16.99.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 100

**administrative-distance — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no ip route 172.16.100.4 255.255.255.255 10.100.1.2 200
ip route 172.16.100.4 255.255.255.255 10.100.1.2 1
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.100.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.100.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.100.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.100.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.100.0.0 0.0.255.255 area 0
 network 172.16.100.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip route 172.16.100.4 255.255.255.255 10.100.1.2 200
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.100.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.100.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.100.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.100.0.0 0.0.255.255 area 0
 network 172.16.100.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.100.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.100.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.100.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.100.0.0 0.0.255.255 area 0
 network 172.16.100.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.100.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.100.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.100.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.100.0.0 0.0.255.255 area 0
 network 172.16.100.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 101

**pbr — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.101.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.101.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.101.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.101.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.101.0.0 0.0.255.255 area 0
 network 172.16.101.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
access-list 10 permit 10.101.5.0 0.0.0.3
route-map PBR permit 10
 match ip address 10
 set ip next-hop 10.101.2.2
exit
interface Gi0/2
 ip policy route-map PBR
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.101.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.101.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.101.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.101.0.0 0.0.255.255 area 0
 network 172.16.101.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.101.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.101.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.101.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.101.0.0 0.0.255.255 area 0
 network 172.16.101.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.101.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.101.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.101.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.101.0.0 0.0.255.255 area 0
 network 172.16.101.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 102

**pbr — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/2
 no ip policy route-map PBR
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.102.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.102.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.102.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.102.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.102.0.0 0.0.255.255 area 0
 network 172.16.102.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
access-list 10 permit 10.102.5.0 0.0.0.3
route-map PBR permit 10
 match ip address 10
 set ip next-hop 10.102.2.2
exit
interface Gi0/2
 ip policy route-map PBR
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.102.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.102.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.102.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.102.0.0 0.0.255.255 area 0
 network 172.16.102.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.102.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.102.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.102.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.102.0.0 0.0.255.255 area 0
 network 172.16.102.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.102.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.102.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.102.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.102.0.0 0.0.255.255 area 0
 network 172.16.102.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 103

**filter — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.103.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.103.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.103.1 255.255.255.255
exit
router eigrp 100
 network 10.103.1.0 0.0.0.3
 network 172.16.103.1 0.0.0.0
 no auto-summary
 network 10.103.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.103.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.103.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.103.2 255.255.255.255
exit
router eigrp 100
 network 10.103.1.0 0.0.0.3
 network 172.16.103.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.103.2.0 0.0.0.3
 network 10.103.3.0 0.0.0.3
 network 172.16.103.2 0.0.0.0
exit
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500
exit
router ospf 1
 redistribute eigrp 100 subnets
exit
ip prefix-list EXPORT seq 10 permit 172.16.103.1/32
route-map ONLY-R1 permit 10
 match ip address prefix-list EXPORT
exit
router ospf 1
 redistribute eigrp 100 subnets route-map ONLY-R1
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.103.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.103.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.103.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.103.2.0 0.0.0.3
 network 10.103.3.0 0.0.0.3
 network 172.16.103.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.103.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.103.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.103.2.0 0.0.0.3
 network 10.103.3.0 0.0.0.3
 network 172.16.103.4 0.0.0.0
exit
end
~~~

## Lab 104

**filter — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
no ip prefix-list EXPORT seq 10
ip prefix-list EXPORT seq 10 deny 0.0.0.0/0 le 32
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.104.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.104.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.104.1 255.255.255.255
exit
router eigrp 100
 network 10.104.1.0 0.0.0.3
 network 172.16.104.1 0.0.0.0
 no auto-summary
 network 10.104.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.104.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.104.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.104.2 255.255.255.255
exit
router eigrp 100
 network 10.104.1.0 0.0.0.3
 network 172.16.104.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.104.2.0 0.0.0.3
 network 10.104.3.0 0.0.0.3
 network 172.16.104.2 0.0.0.0
exit
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500
exit
router ospf 1
 redistribute eigrp 100 subnets
exit
ip prefix-list EXPORT seq 10 permit 172.16.104.1/32
route-map ONLY-R1 permit 10
 match ip address prefix-list EXPORT
exit
router ospf 1
 redistribute eigrp 100 subnets route-map ONLY-R1
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.104.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.104.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.104.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.104.2.0 0.0.0.3
 network 10.104.3.0 0.0.0.3
 network 172.16.104.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.104.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.104.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.104.2.0 0.0.0.3
 network 10.104.3.0 0.0.0.3
 network 172.16.104.4 0.0.0.0
exit
end
~~~

## Lab 105

**route-source-analysis — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.105.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.105.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.105.1 255.255.255.255
exit
router eigrp 100
 network 10.105.1.0 0.0.0.3
 network 172.16.105.1 0.0.0.0
 no auto-summary
 network 10.105.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.105.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.105.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.105.2 255.255.255.255
exit
router eigrp 100
 network 10.105.1.0 0.0.0.3
 network 172.16.105.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.105.2.0 0.0.0.3
 network 10.105.3.0 0.0.0.3
 network 172.16.105.2 0.0.0.0
exit
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500
exit
router ospf 1
 redistribute eigrp 100 subnets
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.105.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.105.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.105.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.105.2.0 0.0.0.3
 network 10.105.3.0 0.0.0.3
 network 172.16.105.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.105.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.105.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.105.2.0 0.0.0.3
 network 10.105.3.0 0.0.0.3
 network 172.16.105.4 0.0.0.0
exit
end
~~~
