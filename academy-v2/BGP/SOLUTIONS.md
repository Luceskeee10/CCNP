# Instructor references — BGP

These are offline-generated intended configurations; feature-dependent commands require live verification.

## Lab 066

**ebgp — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.66.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.66.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.66.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.66.1 255.255.255.255
exit
router bgp 65001
 network 172.16.66.1 mask 255.255.255.255
 neighbor 10.66.1.2 remote-as 65002
 neighbor 10.66.2.2 remote-as 65003
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.66.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.66.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.66.2 255.255.255.255
exit
router bgp 65002
 network 172.16.66.2 mask 255.255.255.255
 neighbor 10.66.1.1 remote-as 65001
 neighbor 10.66.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.66.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.66.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.66.3 255.255.255.255
exit
router bgp 65003
 network 172.16.66.3 mask 255.255.255.255
 neighbor 10.66.2.1 remote-as 65001
 neighbor 10.66.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.66.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.66.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.66.4 255.255.255.255
exit
router bgp 65004
 network 172.16.66.4 mask 255.255.255.255
 neighbor 10.66.3.1 remote-as 65002
 neighbor 10.66.4.1 remote-as 65003
exit
end
~~~

## Lab 067

**ebgp — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 no neighbor 10.67.1.2
 neighbor 10.67.1.2 remote-as 64999
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.67.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.67.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.67.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.67.1 255.255.255.255
exit
router bgp 65001
 network 172.16.67.1 mask 255.255.255.255
 neighbor 10.67.1.2 remote-as 65002
 neighbor 10.67.2.2 remote-as 65003
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.67.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.67.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.67.2 255.255.255.255
exit
router bgp 65002
 network 172.16.67.2 mask 255.255.255.255
 neighbor 10.67.1.1 remote-as 65001
 neighbor 10.67.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.67.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.67.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.67.3 255.255.255.255
exit
router bgp 65003
 network 172.16.67.3 mask 255.255.255.255
 neighbor 10.67.2.1 remote-as 65001
 neighbor 10.67.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.67.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.67.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.67.4 255.255.255.255
exit
router bgp 65004
 network 172.16.67.4 mask 255.255.255.255
 neighbor 10.67.3.1 remote-as 65002
 neighbor 10.67.4.1 remote-as 65003
exit
end
~~~

## Lab 068

**ibgp — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.68.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.68.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.68.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.68.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.68.0.0 0.0.255.255 area 0
 network 172.16.68.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.68.1 mask 255.255.255.255
 neighbor 172.16.68.2 remote-as 65000
 neighbor 172.16.68.2 update-source Loopback0
 neighbor 172.16.68.3 remote-as 65000
 neighbor 172.16.68.3 update-source Loopback0
 neighbor 172.16.68.4 remote-as 65000
 neighbor 172.16.68.4 update-source Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.68.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.68.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.68.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.68.0.0 0.0.255.255 area 0
 network 172.16.68.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.68.2 mask 255.255.255.255
 neighbor 172.16.68.1 remote-as 65000
 neighbor 172.16.68.1 update-source Loopback0
 neighbor 172.16.68.3 remote-as 65000
 neighbor 172.16.68.3 update-source Loopback0
 neighbor 172.16.68.4 remote-as 65000
 neighbor 172.16.68.4 update-source Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.68.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.68.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.68.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.68.0.0 0.0.255.255 area 0
 network 172.16.68.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.68.3 mask 255.255.255.255
 neighbor 172.16.68.1 remote-as 65000
 neighbor 172.16.68.1 update-source Loopback0
 neighbor 172.16.68.2 remote-as 65000
 neighbor 172.16.68.2 update-source Loopback0
 neighbor 172.16.68.4 remote-as 65000
 neighbor 172.16.68.4 update-source Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.68.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.68.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.68.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.68.0.0 0.0.255.255 area 0
 network 172.16.68.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.68.4 mask 255.255.255.255
 neighbor 172.16.68.1 remote-as 65000
 neighbor 172.16.68.1 update-source Loopback0
 neighbor 172.16.68.2 remote-as 65000
 neighbor 172.16.68.2 update-source Loopback0
 neighbor 172.16.68.3 remote-as 65000
 neighbor 172.16.68.3 update-source Loopback0
exit
interface Loopback10
 ip address 198.51.100.4 255.255.255.255
exit
router bgp 65000
 network 198.51.100.4 mask 255.255.255.255
exit
end
~~~

## Lab 069

**ibgp — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65000
 no neighbor 172.16.69.2 update-source Loopback0
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.69.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.69.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.69.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.69.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.69.0.0 0.0.255.255 area 0
 network 172.16.69.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.69.1 mask 255.255.255.255
 neighbor 172.16.69.2 remote-as 65000
 neighbor 172.16.69.2 update-source Loopback0
 neighbor 172.16.69.3 remote-as 65000
 neighbor 172.16.69.3 update-source Loopback0
 neighbor 172.16.69.4 remote-as 65000
 neighbor 172.16.69.4 update-source Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.69.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.69.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.69.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.69.0.0 0.0.255.255 area 0
 network 172.16.69.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.69.2 mask 255.255.255.255
 neighbor 172.16.69.1 remote-as 65000
 neighbor 172.16.69.1 update-source Loopback0
 neighbor 172.16.69.3 remote-as 65000
 neighbor 172.16.69.3 update-source Loopback0
 neighbor 172.16.69.4 remote-as 65000
 neighbor 172.16.69.4 update-source Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.69.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.69.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.69.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.69.0.0 0.0.255.255 area 0
 network 172.16.69.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.69.3 mask 255.255.255.255
 neighbor 172.16.69.1 remote-as 65000
 neighbor 172.16.69.1 update-source Loopback0
 neighbor 172.16.69.2 remote-as 65000
 neighbor 172.16.69.2 update-source Loopback0
 neighbor 172.16.69.4 remote-as 65000
 neighbor 172.16.69.4 update-source Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.69.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.69.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.69.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.69.0.0 0.0.255.255 area 0
 network 172.16.69.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.69.4 mask 255.255.255.255
 neighbor 172.16.69.1 remote-as 65000
 neighbor 172.16.69.1 update-source Loopback0
 neighbor 172.16.69.2 remote-as 65000
 neighbor 172.16.69.2 update-source Loopback0
 neighbor 172.16.69.3 remote-as 65000
 neighbor 172.16.69.3 update-source Loopback0
exit
interface Loopback10
 ip address 198.51.100.4 255.255.255.255
exit
router bgp 65000
 network 198.51.100.4 mask 255.255.255.255
exit
end
~~~

## Lab 070

**route-reflector — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.70.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.70.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.70.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.70.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.70.0.0 0.0.255.255 area 0
 network 172.16.70.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.70.2 remote-as 65000
 neighbor 172.16.70.2 update-source Loopback0
 neighbor 172.16.70.2 route-reflector-client
 neighbor 172.16.70.3 remote-as 65000
 neighbor 172.16.70.3 update-source Loopback0
 neighbor 172.16.70.3 route-reflector-client
 neighbor 172.16.70.4 remote-as 65000
 neighbor 172.16.70.4 update-source Loopback0
 neighbor 172.16.70.4 route-reflector-client
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.70.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.70.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.70.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.70.0.0 0.0.255.255 area 0
 network 172.16.70.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.70.1 remote-as 65000
 neighbor 172.16.70.1 update-source Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.70.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.70.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.70.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.70.0.0 0.0.255.255 area 0
 network 172.16.70.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.70.1 remote-as 65000
 neighbor 172.16.70.1 update-source Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.70.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.70.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.70.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.70.0.0 0.0.255.255 area 0
 network 172.16.70.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Loopback10
 ip address 198.51.100.4 255.255.255.255
exit
router bgp 65000
 neighbor 172.16.70.1 remote-as 65000
 neighbor 172.16.70.1 update-source Loopback0
 network 198.51.100.4 mask 255.255.255.255
exit
end
~~~

## Lab 071

**route-reflector — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65000
 no neighbor 172.16.71.2 route-reflector-client
exit
router bgp 65000
 no neighbor 172.16.71.3 route-reflector-client
exit
router bgp 65000
 no neighbor 172.16.71.4 route-reflector-client
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.71.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.71.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.71.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.71.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.71.0.0 0.0.255.255 area 0
 network 172.16.71.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.71.2 remote-as 65000
 neighbor 172.16.71.2 update-source Loopback0
 neighbor 172.16.71.2 route-reflector-client
 neighbor 172.16.71.3 remote-as 65000
 neighbor 172.16.71.3 update-source Loopback0
 neighbor 172.16.71.3 route-reflector-client
 neighbor 172.16.71.4 remote-as 65000
 neighbor 172.16.71.4 update-source Loopback0
 neighbor 172.16.71.4 route-reflector-client
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.71.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.71.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.71.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.71.0.0 0.0.255.255 area 0
 network 172.16.71.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.71.1 remote-as 65000
 neighbor 172.16.71.1 update-source Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.71.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.71.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.71.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.71.0.0 0.0.255.255 area 0
 network 172.16.71.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.71.1 remote-as 65000
 neighbor 172.16.71.1 update-source Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.71.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.71.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.71.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.71.0.0 0.0.255.255 area 0
 network 172.16.71.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Loopback10
 ip address 198.51.100.4 255.255.255.255
exit
router bgp 65000
 neighbor 172.16.71.1 remote-as 65000
 neighbor 172.16.71.1 update-source Loopback0
 network 198.51.100.4 mask 255.255.255.255
exit
end
~~~

## Lab 072

**localpref — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.72.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.72.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.72.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.72.1 255.255.255.255
exit
router bgp 65001
 network 172.16.72.1 mask 255.255.255.255
 neighbor 10.72.1.2 remote-as 65002
 neighbor 10.72.2.2 remote-as 65003
exit
route-map POLICY permit 10
 set local-preference 200
exit
router bgp 65001
 neighbor 10.72.1.2 route-map POLICY in
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.72.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.72.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.72.2 255.255.255.255
exit
router bgp 65002
 network 172.16.72.2 mask 255.255.255.255
 neighbor 10.72.1.1 remote-as 65001
 neighbor 10.72.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.72.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.72.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.72.3 255.255.255.255
exit
router bgp 65003
 network 172.16.72.3 mask 255.255.255.255
 neighbor 10.72.2.1 remote-as 65001
 neighbor 10.72.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.72.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.72.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.72.4 255.255.255.255
exit
router bgp 65004
 network 172.16.72.4 mask 255.255.255.255
 neighbor 10.72.3.1 remote-as 65002
 neighbor 10.72.4.1 remote-as 65003
exit
end
~~~

## Lab 073

**localpref — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 no neighbor 10.73.1.2 route-map POLICY in
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.73.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.73.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.73.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.73.1 255.255.255.255
exit
router bgp 65001
 network 172.16.73.1 mask 255.255.255.255
 neighbor 10.73.1.2 remote-as 65002
 neighbor 10.73.2.2 remote-as 65003
exit
route-map POLICY permit 10
 set local-preference 200
exit
router bgp 65001
 neighbor 10.73.1.2 route-map POLICY in
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.73.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.73.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.73.2 255.255.255.255
exit
router bgp 65002
 network 172.16.73.2 mask 255.255.255.255
 neighbor 10.73.1.1 remote-as 65001
 neighbor 10.73.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.73.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.73.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.73.3 255.255.255.255
exit
router bgp 65003
 network 172.16.73.3 mask 255.255.255.255
 neighbor 10.73.2.1 remote-as 65001
 neighbor 10.73.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.73.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.73.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.73.4 255.255.255.255
exit
router bgp 65004
 network 172.16.73.4 mask 255.255.255.255
 neighbor 10.73.3.1 remote-as 65002
 neighbor 10.73.4.1 remote-as 65003
exit
end
~~~

## Lab 074

**weight — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.74.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.74.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.74.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.74.1 255.255.255.255
exit
router bgp 65001
 network 172.16.74.1 mask 255.255.255.255
 neighbor 10.74.1.2 remote-as 65002
 neighbor 10.74.2.2 remote-as 65003
exit
route-map POLICY permit 10
 set weight 500
exit
router bgp 65001
 neighbor 10.74.1.2 route-map POLICY in
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.74.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.74.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.74.2 255.255.255.255
exit
router bgp 65002
 network 172.16.74.2 mask 255.255.255.255
 neighbor 10.74.1.1 remote-as 65001
 neighbor 10.74.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.74.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.74.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.74.3 255.255.255.255
exit
router bgp 65003
 network 172.16.74.3 mask 255.255.255.255
 neighbor 10.74.2.1 remote-as 65001
 neighbor 10.74.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.74.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.74.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.74.4 255.255.255.255
exit
router bgp 65004
 network 172.16.74.4 mask 255.255.255.255
 neighbor 10.74.3.1 remote-as 65002
 neighbor 10.74.4.1 remote-as 65003
exit
end
~~~

## Lab 075

**weight — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 no neighbor 10.75.1.2 route-map POLICY in
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.75.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.75.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.75.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.75.1 255.255.255.255
exit
router bgp 65001
 network 172.16.75.1 mask 255.255.255.255
 neighbor 10.75.1.2 remote-as 65002
 neighbor 10.75.2.2 remote-as 65003
exit
route-map POLICY permit 10
 set weight 500
exit
router bgp 65001
 neighbor 10.75.1.2 route-map POLICY in
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.75.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.75.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.75.2 255.255.255.255
exit
router bgp 65002
 network 172.16.75.2 mask 255.255.255.255
 neighbor 10.75.1.1 remote-as 65001
 neighbor 10.75.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.75.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.75.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.75.3 255.255.255.255
exit
router bgp 65003
 network 172.16.75.3 mask 255.255.255.255
 neighbor 10.75.2.1 remote-as 65001
 neighbor 10.75.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.75.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.75.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.75.4 255.255.255.255
exit
router bgp 65004
 network 172.16.75.4 mask 255.255.255.255
 neighbor 10.75.3.1 remote-as 65002
 neighbor 10.75.4.1 remote-as 65003
exit
end
~~~

## Lab 076

**med — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.76.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.76.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.76.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.76.1 255.255.255.255
exit
router bgp 65001
 network 172.16.76.1 mask 255.255.255.255
 neighbor 10.76.1.2 remote-as 65002
 neighbor 10.76.2.2 remote-as 65003
exit
route-map POLICY permit 10
 set metric 50
exit
router bgp 65001
 neighbor 10.76.1.2 route-map POLICY out
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.76.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.76.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.76.2 255.255.255.255
exit
router bgp 65002
 network 172.16.76.2 mask 255.255.255.255
 neighbor 10.76.1.1 remote-as 65001
 neighbor 10.76.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.76.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.76.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.76.3 255.255.255.255
exit
router bgp 65003
 network 172.16.76.3 mask 255.255.255.255
 neighbor 10.76.2.1 remote-as 65001
 neighbor 10.76.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.76.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.76.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.76.4 255.255.255.255
exit
router bgp 65004
 network 172.16.76.4 mask 255.255.255.255
 neighbor 10.76.3.1 remote-as 65002
 neighbor 10.76.4.1 remote-as 65003
exit
end
~~~

## Lab 077

**med — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 no neighbor 10.77.1.2 route-map POLICY out
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.77.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.77.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.77.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.77.1 255.255.255.255
exit
router bgp 65001
 network 172.16.77.1 mask 255.255.255.255
 neighbor 10.77.1.2 remote-as 65002
 neighbor 10.77.2.2 remote-as 65003
exit
route-map POLICY permit 10
 set metric 50
exit
router bgp 65001
 neighbor 10.77.1.2 route-map POLICY out
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.77.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.77.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.77.2 255.255.255.255
exit
router bgp 65002
 network 172.16.77.2 mask 255.255.255.255
 neighbor 10.77.1.1 remote-as 65001
 neighbor 10.77.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.77.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.77.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.77.3 255.255.255.255
exit
router bgp 65003
 network 172.16.77.3 mask 255.255.255.255
 neighbor 10.77.2.1 remote-as 65001
 neighbor 10.77.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.77.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.77.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.77.4 255.255.255.255
exit
router bgp 65004
 network 172.16.77.4 mask 255.255.255.255
 neighbor 10.77.3.1 remote-as 65002
 neighbor 10.77.4.1 remote-as 65003
exit
end
~~~

## Lab 078

**prepend — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.78.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.78.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.78.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.78.1 255.255.255.255
exit
router bgp 65001
 network 172.16.78.1 mask 255.255.255.255
 neighbor 10.78.1.2 remote-as 65002
 neighbor 10.78.2.2 remote-as 65003
exit
route-map POLICY permit 10
 set as-path prepend 65001 65001
exit
router bgp 65001
 neighbor 10.78.1.2 route-map POLICY out
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.78.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.78.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.78.2 255.255.255.255
exit
router bgp 65002
 network 172.16.78.2 mask 255.255.255.255
 neighbor 10.78.1.1 remote-as 65001
 neighbor 10.78.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.78.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.78.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.78.3 255.255.255.255
exit
router bgp 65003
 network 172.16.78.3 mask 255.255.255.255
 neighbor 10.78.2.1 remote-as 65001
 neighbor 10.78.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.78.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.78.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.78.4 255.255.255.255
exit
router bgp 65004
 network 172.16.78.4 mask 255.255.255.255
 neighbor 10.78.3.1 remote-as 65002
 neighbor 10.78.4.1 remote-as 65003
exit
end
~~~

## Lab 079

**prepend — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 no neighbor 10.79.1.2 route-map POLICY out
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.79.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.79.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.79.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.79.1 255.255.255.255
exit
router bgp 65001
 network 172.16.79.1 mask 255.255.255.255
 neighbor 10.79.1.2 remote-as 65002
 neighbor 10.79.2.2 remote-as 65003
exit
route-map POLICY permit 10
 set as-path prepend 65001 65001
exit
router bgp 65001
 neighbor 10.79.1.2 route-map POLICY out
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.79.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.79.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.79.2 255.255.255.255
exit
router bgp 65002
 network 172.16.79.2 mask 255.255.255.255
 neighbor 10.79.1.1 remote-as 65001
 neighbor 10.79.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.79.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.79.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.79.3 255.255.255.255
exit
router bgp 65003
 network 172.16.79.3 mask 255.255.255.255
 neighbor 10.79.2.1 remote-as 65001
 neighbor 10.79.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.79.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.79.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.79.4 255.255.255.255
exit
router bgp 65004
 network 172.16.79.4 mask 255.255.255.255
 neighbor 10.79.3.1 remote-as 65002
 neighbor 10.79.4.1 remote-as 65003
exit
end
~~~

## Lab 080

**community — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.80.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.80.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.80.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.80.1 255.255.255.255
exit
router bgp 65001
 network 172.16.80.1 mask 255.255.255.255
 neighbor 10.80.1.2 remote-as 65002
 neighbor 10.80.2.2 remote-as 65003
exit
route-map POLICY permit 10
 set community 65001:10 additive
exit
router bgp 65001
 neighbor 10.80.1.2 route-map POLICY out
 neighbor 10.80.1.2 send-community
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.80.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.80.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.80.2 255.255.255.255
exit
router bgp 65002
 network 172.16.80.2 mask 255.255.255.255
 neighbor 10.80.1.1 remote-as 65001
 neighbor 10.80.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.80.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.80.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.80.3 255.255.255.255
exit
router bgp 65003
 network 172.16.80.3 mask 255.255.255.255
 neighbor 10.80.2.1 remote-as 65001
 neighbor 10.80.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.80.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.80.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.80.4 255.255.255.255
exit
router bgp 65004
 network 172.16.80.4 mask 255.255.255.255
 neighbor 10.80.3.1 remote-as 65002
 neighbor 10.80.4.1 remote-as 65003
exit
end
~~~

## Lab 081

**community — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 no neighbor 10.81.1.2 route-map POLICY out
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.81.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.81.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.81.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.81.1 255.255.255.255
exit
router bgp 65001
 network 172.16.81.1 mask 255.255.255.255
 neighbor 10.81.1.2 remote-as 65002
 neighbor 10.81.2.2 remote-as 65003
exit
route-map POLICY permit 10
 set community 65001:10 additive
exit
router bgp 65001
 neighbor 10.81.1.2 route-map POLICY out
 neighbor 10.81.1.2 send-community
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.81.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.81.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.81.2 255.255.255.255
exit
router bgp 65002
 network 172.16.81.2 mask 255.255.255.255
 neighbor 10.81.1.1 remote-as 65001
 neighbor 10.81.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.81.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.81.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.81.3 255.255.255.255
exit
router bgp 65003
 network 172.16.81.3 mask 255.255.255.255
 neighbor 10.81.2.1 remote-as 65001
 neighbor 10.81.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.81.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.81.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.81.4 255.255.255.255
exit
router bgp 65004
 network 172.16.81.4 mask 255.255.255.255
 neighbor 10.81.3.1 remote-as 65002
 neighbor 10.81.4.1 remote-as 65003
exit
end
~~~

## Lab 082

**filter — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.82.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.82.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.82.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.82.1 255.255.255.255
exit
router bgp 65001
 network 172.16.82.1 mask 255.255.255.255
 neighbor 10.82.1.2 remote-as 65002
 neighbor 10.82.2.2 remote-as 65003
exit
ip prefix-list LAB seq 5 permit 172.16.82.4/32
route-map POLICY permit 10
 match ip address prefix-list LAB
exit
router bgp 65001
 neighbor 10.82.1.2 route-map POLICY in
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.82.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.82.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.82.2 255.255.255.255
exit
router bgp 65002
 network 172.16.82.2 mask 255.255.255.255
 neighbor 10.82.1.1 remote-as 65001
 neighbor 10.82.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.82.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.82.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.82.3 255.255.255.255
exit
router bgp 65003
 network 172.16.82.3 mask 255.255.255.255
 neighbor 10.82.2.1 remote-as 65001
 neighbor 10.82.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.82.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.82.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.82.4 255.255.255.255
exit
router bgp 65004
 network 172.16.82.4 mask 255.255.255.255
 neighbor 10.82.3.1 remote-as 65002
 neighbor 10.82.4.1 remote-as 65003
exit
end
~~~

## Lab 083

**filter — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 no neighbor 10.83.1.2 route-map POLICY in
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.83.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.83.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.83.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.83.1 255.255.255.255
exit
router bgp 65001
 network 172.16.83.1 mask 255.255.255.255
 neighbor 10.83.1.2 remote-as 65002
 neighbor 10.83.2.2 remote-as 65003
exit
ip prefix-list LAB seq 5 permit 172.16.83.4/32
route-map POLICY permit 10
 match ip address prefix-list LAB
exit
router bgp 65001
 neighbor 10.83.1.2 route-map POLICY in
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.83.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.83.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.83.2 255.255.255.255
exit
router bgp 65002
 network 172.16.83.2 mask 255.255.255.255
 neighbor 10.83.1.1 remote-as 65001
 neighbor 10.83.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.83.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.83.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.83.3 255.255.255.255
exit
router bgp 65003
 network 172.16.83.3 mask 255.255.255.255
 neighbor 10.83.2.1 remote-as 65001
 neighbor 10.83.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.83.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.83.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.83.4 255.255.255.255
exit
router bgp 65004
 network 172.16.83.4 mask 255.255.255.255
 neighbor 10.83.3.1 remote-as 65002
 neighbor 10.83.4.1 remote-as 65003
exit
end
~~~

## Lab 084

**authentication — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.84.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.84.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.84.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.84.1 255.255.255.255
exit
router bgp 65001
 network 172.16.84.1 mask 255.255.255.255
 neighbor 10.84.1.2 remote-as 65002
 neighbor 10.84.2.2 remote-as 65003
exit
router bgp 65001
 neighbor 10.84.1.2 password LAB-ONLY
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.84.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.84.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.84.2 255.255.255.255
exit
router bgp 65002
 network 172.16.84.2 mask 255.255.255.255
 neighbor 10.84.1.1 remote-as 65001
 neighbor 10.84.3.2 remote-as 65004
exit
router bgp 65002
 neighbor 10.84.1.1 password LAB-ONLY
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.84.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.84.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.84.3 255.255.255.255
exit
router bgp 65003
 network 172.16.84.3 mask 255.255.255.255
 neighbor 10.84.2.1 remote-as 65001
 neighbor 10.84.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.84.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.84.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.84.4 255.255.255.255
exit
router bgp 65004
 network 172.16.84.4 mask 255.255.255.255
 neighbor 10.84.3.1 remote-as 65002
 neighbor 10.84.4.1 remote-as 65003
exit
end
~~~

## Lab 085

**authentication — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 neighbor 10.85.1.2 password WRONG-LAB
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.85.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.85.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.85.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.85.1 255.255.255.255
exit
router bgp 65001
 network 172.16.85.1 mask 255.255.255.255
 neighbor 10.85.1.2 remote-as 65002
 neighbor 10.85.2.2 remote-as 65003
exit
router bgp 65001
 neighbor 10.85.1.2 password LAB-ONLY
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.85.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.85.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.85.2 255.255.255.255
exit
router bgp 65002
 network 172.16.85.2 mask 255.255.255.255
 neighbor 10.85.1.1 remote-as 65001
 neighbor 10.85.3.2 remote-as 65004
exit
router bgp 65002
 neighbor 10.85.1.1 password LAB-ONLY
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.85.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.85.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.85.3 255.255.255.255
exit
router bgp 65003
 network 172.16.85.3 mask 255.255.255.255
 neighbor 10.85.2.1 remote-as 65001
 neighbor 10.85.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.85.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.85.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.85.4 255.255.255.255
exit
router bgp 65004
 network 172.16.85.4 mask 255.255.255.255
 neighbor 10.85.3.1 remote-as 65002
 neighbor 10.85.4.1 remote-as 65003
exit
end
~~~

## Lab 086

**ebgp-multihop — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.86.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.86.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.86.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.86.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.86.0.0 0.0.255.255 area 0
 network 172.16.86.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65001
 neighbor 172.16.86.4 remote-as 65004
 neighbor 172.16.86.4 update-source Loopback0
 neighbor 172.16.86.4 ebgp-multihop 4
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.86.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.86.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.86.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.86.0.0 0.0.255.255 area 0
 network 172.16.86.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.86.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.86.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.86.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.86.0.0 0.0.255.255 area 0
 network 172.16.86.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.86.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.86.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.86.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.86.0.0 0.0.255.255 area 0
 network 172.16.86.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65004
 neighbor 172.16.86.1 remote-as 65001
 neighbor 172.16.86.1 update-source Loopback0
 neighbor 172.16.86.1 ebgp-multihop 4
exit
end
~~~

## Lab 087

**ebgp-multihop — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 no neighbor 172.16.87.4 ebgp-multihop
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.87.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.87.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.87.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.87.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.87.0.0 0.0.255.255 area 0
 network 172.16.87.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65001
 neighbor 172.16.87.4 remote-as 65004
 neighbor 172.16.87.4 update-source Loopback0
 neighbor 172.16.87.4 ebgp-multihop 4
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.87.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.87.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.87.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.87.0.0 0.0.255.255 area 0
 network 172.16.87.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.87.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.87.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.87.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.87.0.0 0.0.255.255 area 0
 network 172.16.87.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.87.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.87.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.87.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.87.0.0 0.0.255.255 area 0
 network 172.16.87.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65004
 neighbor 172.16.87.1 remote-as 65001
 neighbor 172.16.87.1 update-source Loopback0
 neighbor 172.16.87.1 ebgp-multihop 4
exit
end
~~~

## Lab 088

**timers — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.88.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.88.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.88.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.88.1 255.255.255.255
exit
router bgp 65001
 network 172.16.88.1 mask 255.255.255.255
 neighbor 10.88.1.2 remote-as 65002
 neighbor 10.88.2.2 remote-as 65003
exit
router bgp 65001
 neighbor 10.88.1.2 timers 10 30
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.88.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.88.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.88.2 255.255.255.255
exit
router bgp 65002
 network 172.16.88.2 mask 255.255.255.255
 neighbor 10.88.1.1 remote-as 65001
 neighbor 10.88.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.88.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.88.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.88.3 255.255.255.255
exit
router bgp 65003
 network 172.16.88.3 mask 255.255.255.255
 neighbor 10.88.2.1 remote-as 65001
 neighbor 10.88.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.88.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.88.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.88.4 255.255.255.255
exit
router bgp 65004
 network 172.16.88.4 mask 255.255.255.255
 neighbor 10.88.3.1 remote-as 65002
 neighbor 10.88.4.1 remote-as 65003
exit
end
~~~

## Lab 089

**timers — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 neighbor 10.89.1.2 shutdown
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.89.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.89.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.89.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.89.1 255.255.255.255
exit
router bgp 65001
 network 172.16.89.1 mask 255.255.255.255
 neighbor 10.89.1.2 remote-as 65002
 neighbor 10.89.2.2 remote-as 65003
exit
router bgp 65001
 neighbor 10.89.1.2 timers 10 30
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.89.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.89.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.89.2 255.255.255.255
exit
router bgp 65002
 network 172.16.89.2 mask 255.255.255.255
 neighbor 10.89.1.1 remote-as 65001
 neighbor 10.89.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.89.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.89.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.89.3 255.255.255.255
exit
router bgp 65003
 network 172.16.89.3 mask 255.255.255.255
 neighbor 10.89.2.1 remote-as 65001
 neighbor 10.89.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.89.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.89.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.89.4 255.255.255.255
exit
router bgp 65004
 network 172.16.89.4 mask 255.255.255.255
 neighbor 10.89.3.1 remote-as 65002
 neighbor 10.89.4.1 remote-as 65003
exit
end
~~~

## Lab 090

**next-hop-self — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.90.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.90.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.90.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.90.0.0 0.0.255.255 area 0
 network 172.16.90.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65001
 neighbor 10.90.1.2 remote-as 65002
 network 172.16.90.1 mask 255.255.255.255
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.90.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.90.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.90.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.90.0.0 0.0.255.255 area 0
 network 172.16.90.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65002
 neighbor 10.90.1.1 remote-as 65001
 neighbor 172.16.90.3 remote-as 65002
 neighbor 172.16.90.3 update-source Loopback0
 neighbor 172.16.90.3 next-hop-self
 neighbor 172.16.90.4 remote-as 65002
 neighbor 172.16.90.4 update-source Loopback0
 neighbor 172.16.90.4 next-hop-self
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.90.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.90.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.90.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.90.0.0 0.0.255.255 area 0
 network 172.16.90.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65002
 neighbor 172.16.90.2 remote-as 65002
 neighbor 172.16.90.2 update-source Loopback0
 neighbor 172.16.90.4 remote-as 65002
 neighbor 172.16.90.4 update-source Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.90.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.90.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.90.0.0 0.0.255.255 area 0
 network 172.16.90.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65002
 neighbor 172.16.90.2 remote-as 65002
 neighbor 172.16.90.2 update-source Loopback0
 neighbor 172.16.90.3 remote-as 65002
 neighbor 172.16.90.3 update-source Loopback0
exit
end
~~~
