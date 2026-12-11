# Instructor references — VPN

These are offline-generated intended configurations; feature-dependent commands require live verification.

## Lab 106

**gre — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.106.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.106.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.106.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.106.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.106.0.0 0.0.255.255 area 0
 network 172.16.106.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.106.4
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.106.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.106.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.106.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.106.0.0 0.0.255.255 area 0
 network 172.16.106.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.106.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.106.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.106.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.106.0.0 0.0.255.255 area 0
 network 172.16.106.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.106.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.106.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.106.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.106.0.0 0.0.255.255 area 0
 network 172.16.106.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.2 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.106.1
exit
end
~~~

## Lab 107

**gre — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Tunnel0
 tunnel destination 192.0.2.99
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.107.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.107.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.107.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.107.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.107.0.0 0.0.255.255 area 0
 network 172.16.107.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.107.4
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.107.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.107.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.107.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.107.0.0 0.0.255.255 area 0
 network 172.16.107.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.107.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.107.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.107.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.107.0.0 0.0.255.255 area 0
 network 172.16.107.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.107.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.107.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.107.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.107.0.0 0.0.255.255 area 0
 network 172.16.107.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.2 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.107.1
exit
end
~~~

## Lab 108

**gre-overlay — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.108.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.108.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.108.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.108.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.108.0.0 0.0.255.255 area 0
 network 172.16.108.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.108.4
exit
interface Loopback10
 ip address 198.51.100.1 255.255.255.255
exit
ip route 198.51.100.4 255.255.255.255 192.0.2.2
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.108.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.108.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.108.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.108.0.0 0.0.255.255 area 0
 network 172.16.108.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.108.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.108.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.108.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.108.0.0 0.0.255.255 area 0
 network 172.16.108.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.108.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.108.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.108.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.108.0.0 0.0.255.255 area 0
 network 172.16.108.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.2 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.108.1
exit
interface Loopback10
 ip address 198.51.100.4 255.255.255.255
exit
ip route 198.51.100.1 255.255.255.255 192.0.2.1
end
~~~

## Lab 109

**gre-overlay — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no ip route 198.51.100.4 255.255.255.255 192.0.2.2
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.109.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.109.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.109.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.109.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.109.0.0 0.0.255.255 area 0
 network 172.16.109.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.109.4
exit
interface Loopback10
 ip address 198.51.100.1 255.255.255.255
exit
ip route 198.51.100.4 255.255.255.255 192.0.2.2
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.109.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.109.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.109.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.109.0.0 0.0.255.255 area 0
 network 172.16.109.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.109.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.109.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.109.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.109.0.0 0.0.255.255 area 0
 network 172.16.109.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.109.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.109.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.109.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.109.0.0 0.0.255.255 area 0
 network 172.16.109.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.2 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.109.1
exit
interface Loopback10
 ip address 198.51.100.4 255.255.255.255
exit
ip route 198.51.100.1 255.255.255.255 192.0.2.1
end
~~~

## Lab 110

**vrf-lite — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.110.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.110.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.110.1 255.255.255.255
exit
ip vrf BLUE
 rd 65000:10
exit
ip vrf RED
 rd 65000:20
exit
interface Loopback10
 ip vrf forwarding BLUE
 ip address 192.0.2.1 255.255.255.255
exit
interface Loopback20
 ip vrf forwarding RED
 ip address 192.0.2.1 255.255.255.255
exit
interface Gi0/0
 ip vrf forwarding BLUE
 ip address 10.110.1.1 255.255.255.252
 no shutdown
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.110.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.110.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.110.2 255.255.255.255
exit
ip vrf BLUE
 rd 65000:10
exit
ip vrf RED
 rd 65000:20
exit
interface Loopback10
 ip vrf forwarding BLUE
 ip address 192.0.2.1 255.255.255.255
exit
interface Loopback20
 ip vrf forwarding RED
 ip address 192.0.2.1 255.255.255.255
exit
interface Gi0/0
 ip vrf forwarding BLUE
 ip address 10.110.1.2 255.255.255.252
 no shutdown
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.110.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.110.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.110.3 255.255.255.255
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.110.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.110.4 255.255.255.255
exit
end
~~~

## Lab 111

**vrf-lite — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
interface Gi0/0
 no ip vrf forwarding BLUE
 ip address 10.111.1.2 255.255.255.252
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.111.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.111.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.111.1 255.255.255.255
exit
ip vrf BLUE
 rd 65000:10
exit
ip vrf RED
 rd 65000:20
exit
interface Loopback10
 ip vrf forwarding BLUE
 ip address 192.0.2.1 255.255.255.255
exit
interface Loopback20
 ip vrf forwarding RED
 ip address 192.0.2.1 255.255.255.255
exit
interface Gi0/0
 ip vrf forwarding BLUE
 ip address 10.111.1.1 255.255.255.252
 no shutdown
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.111.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.111.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.111.2 255.255.255.255
exit
ip vrf BLUE
 rd 65000:10
exit
ip vrf RED
 rd 65000:20
exit
interface Loopback10
 ip vrf forwarding BLUE
 ip address 192.0.2.1 255.255.255.255
exit
interface Loopback20
 ip vrf forwarding RED
 ip address 192.0.2.1 255.255.255.255
exit
interface Gi0/0
 ip vrf forwarding BLUE
 ip address 10.111.1.2 255.255.255.252
 no shutdown
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.111.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.111.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.111.3 255.255.255.255
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.111.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.111.4 255.255.255.255
exit
end
~~~

## Lab 112

**dmvpn-registration — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.112.1.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.112.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.112.0.0 0.0.255.255 area 0
 network 172.16.112.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map multicast dynamic
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.112.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.112.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.112.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.112.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.112.0.0 0.0.255.255 area 0
 network 172.16.112.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.112.2.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.112.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.112.0.0 0.0.255.255 area 0
 network 172.16.112.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.3 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map 192.0.2.1 172.16.112.1
 ip nhrp map multicast 172.16.112.1
 ip nhrp nhs 192.0.2.1
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.112.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.112.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.112.0.0 0.0.255.255 area 0
 network 172.16.112.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.4 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map 192.0.2.1 172.16.112.1
 ip nhrp map multicast 172.16.112.1
 ip nhrp nhs 192.0.2.1
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

## Lab 113

**dmvpn-registration — Troubleshooting**

Injected changes (diagnostic spoilers):

**R3:**
~~~cisco
interface Tunnel0
 tunnel key 200
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.113.1.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.113.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.113.0.0 0.0.255.255 area 0
 network 172.16.113.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map multicast dynamic
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.113.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.113.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.113.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.113.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.113.0.0 0.0.255.255 area 0
 network 172.16.113.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.113.2.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.113.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.113.0.0 0.0.255.255 area 0
 network 172.16.113.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.3 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map 192.0.2.1 172.16.113.1
 ip nhrp map multicast 172.16.113.1
 ip nhrp nhs 192.0.2.1
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.113.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.113.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.113.0.0 0.0.255.255 area 0
 network 172.16.113.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.4 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map 192.0.2.1 172.16.113.1
 ip nhrp map multicast 172.16.113.1
 ip nhrp nhs 192.0.2.1
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

## Lab 114

**dmvpn-spoke — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.114.1.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.114.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.114.0.0 0.0.255.255 area 0
 network 172.16.114.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map multicast dynamic
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.114.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.114.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.114.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.114.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.114.0.0 0.0.255.255 area 0
 network 172.16.114.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.114.2.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.114.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.114.0.0 0.0.255.255 area 0
 network 172.16.114.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.3 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map 192.0.2.1 172.16.114.1
 ip nhrp map multicast 172.16.114.1
 ip nhrp nhs 192.0.2.1
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.114.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.114.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.114.0.0 0.0.255.255 area 0
 network 172.16.114.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.4 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map 192.0.2.1 172.16.114.1
 ip nhrp map multicast 172.16.114.1
 ip nhrp nhs 192.0.2.1
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

## Lab 115

**dmvpn-spoke — Troubleshooting**

Injected changes (diagnostic spoilers):

**R4:**
~~~cisco
interface Tunnel0
 no ip nhrp nhs 192.0.2.1
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.115.1.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.115.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.115.0.0 0.0.255.255 area 0
 network 172.16.115.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map multicast dynamic
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.115.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.115.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.115.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.115.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.115.0.0 0.0.255.255 area 0
 network 172.16.115.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.115.2.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.115.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.115.0.0 0.0.255.255 area 0
 network 172.16.115.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.3 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map 192.0.2.1 172.16.115.1
 ip nhrp map multicast 172.16.115.1
 ip nhrp nhs 192.0.2.1
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.115.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.115.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.115.0.0 0.0.255.255 area 0
 network 172.16.115.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.4 255.255.255.0
 ip nhrp network-id 100
 ip nhrp map 192.0.2.1 172.16.115.1
 ip nhrp map multicast 172.16.115.1
 ip nhrp nhs 192.0.2.1
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
exit
end
~~~

## Lab 116

**gre-ipsec — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.116.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.116.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.116.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.116.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.116.0.0 0.0.255.255 area 0
 network 172.16.116.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.116.4
exit
crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 14
exit
crypto isakmp key LAB-ONLY-PSK address 172.16.116.4
crypto ipsec transform-set LAB-SET esp-aes esp-sha-hmac
 mode transport
exit
crypto ipsec profile LAB-IPSEC
 set transform-set LAB-SET
exit
interface Tunnel0
 tunnel protection ipsec profile LAB-IPSEC
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.116.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.116.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.116.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.116.0.0 0.0.255.255 area 0
 network 172.16.116.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.116.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.116.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.116.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.116.0.0 0.0.255.255 area 0
 network 172.16.116.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.116.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.116.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.116.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.116.0.0 0.0.255.255 area 0
 network 172.16.116.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.2 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.116.1
exit
crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 14
exit
crypto isakmp key LAB-ONLY-PSK address 172.16.116.1
crypto ipsec transform-set LAB-SET esp-aes esp-sha-hmac
 mode transport
exit
crypto ipsec profile LAB-IPSEC
 set transform-set LAB-SET
exit
interface Tunnel0
 tunnel protection ipsec profile LAB-IPSEC
exit
end
~~~

## Lab 117

**gre-ipsec — Troubleshooting**

Injected changes (diagnostic spoilers):

**R4:**
~~~cisco
interface Tunnel0
 no tunnel protection ipsec profile LAB-IPSEC
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.117.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.117.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.117.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.117.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.117.0.0 0.0.255.255 area 0
 network 172.16.117.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.117.4
exit
crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 14
exit
crypto isakmp key LAB-ONLY-PSK address 172.16.117.4
crypto ipsec transform-set LAB-SET esp-aes esp-sha-hmac
 mode transport
exit
crypto ipsec profile LAB-IPSEC
 set transform-set LAB-SET
exit
interface Tunnel0
 tunnel protection ipsec profile LAB-IPSEC
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.117.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.117.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.117.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.117.0.0 0.0.255.255 area 0
 network 172.16.117.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.117.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.117.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.117.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.117.0.0 0.0.255.255 area 0
 network 172.16.117.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.117.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.117.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.117.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.117.0.0 0.0.255.255 area 0
 network 172.16.117.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.2 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.117.1
exit
crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 14
exit
crypto isakmp key LAB-ONLY-PSK address 172.16.117.1
crypto ipsec transform-set LAB-SET esp-aes esp-sha-hmac
 mode transport
exit
crypto ipsec profile LAB-IPSEC
 set transform-set LAB-SET
exit
interface Tunnel0
 tunnel protection ipsec profile LAB-IPSEC
exit
end
~~~

## Lab 118

**mpls-ldp — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.118.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.118.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.118.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.118.0.0 0.0.255.255 area 0
 network 172.16.118.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.118.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.118.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.118.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.118.0.0 0.0.255.255 area 0
 network 172.16.118.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.118.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.118.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.118.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.118.0.0 0.0.255.255 area 0
 network 172.16.118.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.118.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.118.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.118.0.0 0.0.255.255 area 0
 network 172.16.118.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
end
~~~

## Lab 119

**mpls-ldp — Troubleshooting**

Injected changes (diagnostic spoilers):

**R3:**
~~~cisco
interface Gi0/0
 no mpls ip
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.119.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.119.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.119.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.119.0.0 0.0.255.255 area 0
 network 172.16.119.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.119.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.119.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.119.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.119.0.0 0.0.255.255 area 0
 network 172.16.119.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.119.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.119.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.119.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.119.0.0 0.0.255.255 area 0
 network 172.16.119.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.119.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.119.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.119.0.0 0.0.255.255 area 0
 network 172.16.119.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
end
~~~

## Lab 120

**mpls-label-path — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.120.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.120.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.120.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.120.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.120.0.0 0.0.255.255 area 0
 network 172.16.120.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.120.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.120.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.120.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.120.0.0 0.0.255.255 area 0
 network 172.16.120.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.120.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.120.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.120.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.120.0.0 0.0.255.255 area 0
 network 172.16.120.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.120.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.120.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.120.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.120.0.0 0.0.255.255 area 0
 network 172.16.120.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

## Lab 121

**mpls-label-path — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/0
 shutdown
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.121.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.121.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.121.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.121.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.121.0.0 0.0.255.255 area 0
 network 172.16.121.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.121.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.121.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.121.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.121.0.0 0.0.255.255 area 0
 network 172.16.121.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.121.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.121.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.121.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.121.0.0 0.0.255.255 area 0
 network 172.16.121.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.121.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.121.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.121.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.121.0.0 0.0.255.255 area 0
 network 172.16.121.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
mpls label protocol ldp
mpls ldp router-id Loopback0 force
interface GigabitEthernet0/0
 mpls ip
exit
interface GigabitEthernet0/1
 mpls ip
exit
end
~~~

## Lab 122

**mpls-vpn-design — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.122.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.122.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.122.1 255.255.255.255
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.122.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.122.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.122.2 255.255.255.255
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.122.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.122.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.122.3 255.255.255.255
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.122.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.122.4 255.255.255.255
exit
end
~~~

## Lab 123

**mpls-vpn-design — Guided Analysis**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.123.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.123.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.123.1 255.255.255.255
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.123.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.123.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.123.2 255.255.255.255
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.123.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.123.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.123.3 255.255.255.255
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.123.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.123.4 255.255.255.255
exit
end
~~~

## Lab 124

**vxlan-lisp-design — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.124.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.124.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.124.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.124.0.0 0.0.255.255 area 0
 network 172.16.124.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.124.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.124.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.124.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.124.0.0 0.0.255.255 area 0
 network 172.16.124.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.124.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.124.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.124.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.124.0.0 0.0.255.255 area 0
 network 172.16.124.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.124.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.124.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.124.0.0 0.0.255.255 area 0
 network 172.16.124.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 125

**gre — Guided Analysis**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.125.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.125.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.125.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.125.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.125.0.0 0.0.255.255 area 0
 network 172.16.125.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.125.4
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.125.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.125.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.125.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.125.0.0 0.0.255.255 area 0
 network 172.16.125.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.125.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.125.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.125.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.125.0.0 0.0.255.255 area 0
 network 172.16.125.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.125.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.125.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.125.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.125.0.0 0.0.255.255 area 0
 network 172.16.125.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.2 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.125.1
exit
end
~~~
