# Instructor references — Capstone

These are offline-generated intended configurations; feature-dependent commands require live verification.

## Lab 221

**campus-root-trunks — Capstone**

Injected changes (diagnostic spoilers):

**SW3:**
~~~cisco
spanning-tree vlan 10 priority 0
interface range Gi0/0 - 1
 switchport trunk allowed vlan 20,30
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### SW1

~~~cisco
hostname SW1
no ip domain-lookup
vtp mode transparent
vlan 10
vlan 20
vlan 30
exit
interface GigabitEthernet0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/2
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/3
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
spanning-tree mode rapid-pvst
spanning-tree vlan 10 priority 4096
interface range Gi0/0 - 1
 channel-group 1 mode active
exit
interface Port-channel1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30
exit
end
~~~

### SW2

~~~cisco
hostname SW2
no ip domain-lookup
vtp mode transparent
vlan 10
vlan 20
vlan 30
exit
interface GigabitEthernet0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/2
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
spanning-tree mode rapid-pvst
spanning-tree vlan 20 priority 4096
interface range Gi0/0 - 1
 channel-group 1 mode active
exit
interface Port-channel1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30
exit
end
~~~

### SW3

~~~cisco
hostname SW3
no ip domain-lookup
vtp mode transparent
vlan 10
vlan 20
vlan 30
exit
interface GigabitEthernet0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/2
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
spanning-tree mode rapid-pvst
end
~~~

## Lab 222

**campus-mst-guard — Capstone**

Injected changes (diagnostic spoilers):

**SW3:**
~~~cisco
spanning-tree mst configuration
 revision 2
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### SW1

~~~cisco
hostname SW1
no ip domain-lookup
vtp mode transparent
vlan 10
vlan 20
vlan 30
exit
interface GigabitEthernet0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/2
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/3
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
spanning-tree mode mst
spanning-tree mst configuration
 name ACADEMY
 revision 1
 instance 1 vlan 10,20
 instance 2 vlan 30
exit
spanning-tree mst 1 priority 4096
interface Gi0/3
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
end
~~~

### SW2

~~~cisco
hostname SW2
no ip domain-lookup
vtp mode transparent
vlan 10
vlan 20
vlan 30
exit
interface GigabitEthernet0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/2
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
spanning-tree mode mst
spanning-tree mst configuration
 name ACADEMY
 revision 1
 instance 1 vlan 10,20
 instance 2 vlan 30
exit
spanning-tree mst 2 priority 4096
end
~~~

### SW3

~~~cisco
hostname SW3
no ip domain-lookup
vtp mode transparent
vlan 10
vlan 20
vlan 30
exit
interface GigabitEthernet0/0
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 no shutdown
exit
interface GigabitEthernet0/2
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
spanning-tree mode mst
spanning-tree mst configuration
 name ACADEMY
 revision 1
 instance 1 vlan 10,20
 instance 2 vlan 30
exit
end
~~~

## Lab 223

**ospf-cost-sla — Capstone**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no ip sla schedule 1
interface Gi0/0
 ip ospf hello-interval 30
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.223.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.223.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.223.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.223.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.223.0.0 0.0.255.255 area 0
 network 172.16.223.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip sla 1
 icmp-echo 172.16.223.4
 frequency 5
exit
ip sla schedule 1 life forever start-time now
track 1 ip sla 1 reachability
interface Gi0/0
 ip ospf cost 5
exit
interface Gi0/1
 ip ospf cost 200
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.223.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.223.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.223.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.223.0.0 0.0.255.255 area 0
 network 172.16.223.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.223.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.223.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.223.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.223.0.0 0.0.255.255 area 0
 network 172.16.223.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.223.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.223.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.223.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.223.0.0 0.0.255.255 area 0
 network 172.16.223.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 224

**routing-policy — Capstone**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/2
 no ip policy route-map PBR
exit
interface Gi0/0
 ip ospf hello-interval 30
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.224.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.224.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.224.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.224.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.224.0.0 0.0.255.255 area 0
 network 172.16.224.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
access-list 10 permit 10.224.5.0 0.0.0.3
route-map PBR permit 10
 match ip address 10
 set ip next-hop 10.224.2.2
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
 ip address 10.224.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.224.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.224.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.224.0.0 0.0.255.255 area 0
 network 172.16.224.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.224.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.224.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.224.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.224.0.0 0.0.255.255 area 0
 network 172.16.224.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.224.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.224.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.224.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.224.0.0 0.0.255.255 area 0
 network 172.16.224.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 225

**eigrp-auth-metrics — Capstone**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
key chain LAB
 key 1
  key-string WRONG-LAB
 exit
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.225.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.225.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.225.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.225.1 255.255.255.255
exit
router eigrp 100
 network 10.225.0.0 0.0.255.255
 network 172.16.225.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
key chain LAB
 key 1
  key-string LAB-ONLY
 exit
exit
interface Gi0/0
 ip authentication mode eigrp 100 md5
 ip authentication key-chain eigrp 100 LAB
exit
interface Gi0/0
 delay 1000
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.225.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.225.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.225.2 255.255.255.255
exit
router eigrp 100
 network 10.225.0.0 0.0.255.255
 network 172.16.225.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
key chain LAB
 key 1
  key-string LAB-ONLY
 exit
exit
interface Gi0/0
 ip authentication mode eigrp 100 md5
 ip authentication key-chain eigrp 100 LAB
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.225.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.225.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.225.3 255.255.255.255
exit
router eigrp 100
 network 10.225.0.0 0.0.255.255
 network 172.16.225.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.225.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.225.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.225.4 255.255.255.255
exit
router eigrp 100
 network 10.225.0.0 0.0.255.255
 network 172.16.225.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 226

**bgp-policy-auth — Capstone**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 neighbor 10.226.1.2 password WRONG-LAB
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.226.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.226.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.226.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.226.1 255.255.255.255
exit
router bgp 65001
 network 172.16.226.1 mask 255.255.255.255
 neighbor 10.226.1.2 remote-as 65002
 neighbor 10.226.2.2 remote-as 65003
exit
router bgp 65001
 neighbor 10.226.1.2 password LAB-ONLY
exit
route-map LOCAL permit 10
 set local-preference 200
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.226.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.226.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.226.2 255.255.255.255
exit
router bgp 65002
 network 172.16.226.2 mask 255.255.255.255
 neighbor 10.226.1.1 remote-as 65001
 neighbor 10.226.3.2 remote-as 65004
exit
router bgp 65002
 neighbor 10.226.1.1 password LAB-ONLY
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.226.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.226.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.226.3 255.255.255.255
exit
router bgp 65003
 network 172.16.226.3 mask 255.255.255.255
 neighbor 10.226.2.1 remote-as 65001
 neighbor 10.226.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.226.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.226.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.226.4 255.255.255.255
exit
router bgp 65004
 network 172.16.226.4 mask 255.255.255.255
 neighbor 10.226.3.1 remote-as 65002
 neighbor 10.226.4.1 remote-as 65003
exit
end
~~~

## Lab 227

**redistribution-tags — Capstone**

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
 ip address 10.227.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.227.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.227.1 255.255.255.255
exit
router eigrp 100
 network 10.227.1.0 0.0.0.3
 network 172.16.227.1 0.0.0.0
 no auto-summary
 network 10.227.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.227.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.227.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.227.2 255.255.255.255
exit
router eigrp 100
 network 10.227.1.0 0.0.0.3
 network 172.16.227.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.227.2.0 0.0.0.3
 network 10.227.3.0 0.0.0.3
 network 172.16.227.2 0.0.0.0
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
 ip address 10.227.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.227.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.227.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.227.2.0 0.0.0.3
 network 10.227.3.0 0.0.0.3
 network 172.16.227.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.227.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.227.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.227.2.0 0.0.0.3
 network 10.227.3.0 0.0.0.3
 network 172.16.227.4 0.0.0.0
exit
end
~~~

## Lab 228

**gre-underlay — Capstone**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Tunnel0
 tunnel destination 192.0.2.99
exit
interface Gi0/0
 ip ospf hello-interval 30
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.228.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.228.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.228.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.228.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.228.0.0 0.0.255.255 area 0
 network 172.16.228.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.228.4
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
 ip address 10.228.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.228.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.228.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.228.0.0 0.0.255.255 area 0
 network 172.16.228.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.228.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.228.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.228.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.228.0.0 0.0.255.255 area 0
 network 172.16.228.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.228.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.228.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.228.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.228.0.0 0.0.255.255 area 0
 network 172.16.228.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.2 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.228.1
exit
interface Loopback10
 ip address 198.51.100.4 255.255.255.255
exit
ip route 198.51.100.1 255.255.255.255 192.0.2.1
end
~~~

## Lab 229

**nat-routing — Capstone**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no ip nat inside source list 1 interface Gi0/0 overload
interface Gi0/0
 ip ospf hello-interval 30
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.229.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.229.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.229.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.229.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.229.0.0 0.0.255.255 area 0
 network 172.16.229.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip nat inside
exit
interface Gi0/0
 ip nat outside
exit
access-list 1 permit 10.229.5.0 0.0.0.3
ip nat inside source list 1 interface Gi0/0 overload
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.229.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.229.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.229.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.229.0.0 0.0.255.255 area 0
 network 172.16.229.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.229.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.229.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.229.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.229.0.0 0.0.255.255 area 0
 network 172.16.229.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.229.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.229.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.229.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.229.0.0 0.0.255.255 area 0
 network 172.16.229.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 230

**assurance-security — Capstone**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no ip sla schedule 1
ip access-list extended LAB
 5 deny ip any any
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.230.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.230.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.230.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.230.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.230.0.0 0.0.255.255 area 0
 network 172.16.230.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip sla 1
 icmp-echo 172.16.230.4
 frequency 5
exit
ip sla schedule 1 life forever start-time now
track 1 ip sla 1 reachability
ip access-list extended LAB
 permit ip any any
exit
interface Gi0/2
 ip access-group LAB in
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.230.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.230.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.230.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.230.0.0 0.0.255.255 area 0
 network 172.16.230.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.230.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.230.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.230.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.230.0.0 0.0.255.255 area 0
 network 172.16.230.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.230.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.230.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.230.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.230.0.0 0.0.255.255 area 0
 network 172.16.230.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~
