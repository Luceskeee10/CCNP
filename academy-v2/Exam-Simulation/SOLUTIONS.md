# Instructor references — Exam-Simulation

These are offline-generated intended configurations; feature-dependent commands require live verification.

## Lab 191

**rstp-root — Exam**

Injected changes (diagnostic spoilers):

**SW3:**
~~~cisco
spanning-tree vlan 10 priority 0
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

## Lab 192

**portfast-bpduguard — Exam**

Injected changes (diagnostic spoilers):

**SW1:**
~~~cisco
interface Gi0/3
 spanning-tree bpduguard disable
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
spanning-tree mode rapid-pvst
spanning-tree vlan 20 priority 4096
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
interface Gi0/2
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
end
~~~

## Lab 193

**root-guard — Exam**

Injected changes (diagnostic spoilers):

**SW1:**
~~~cisco
interface Gi0/2
 spanning-tree guard none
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
interface Gi0/2
 spanning-tree guard root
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

## Lab 194

**mst-region — Exam**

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

## Lab 195

**lacp-active — Exam**

Injected changes (diagnostic spoilers):

**SW2:**
~~~cisco
interface Port-channel1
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

## Lab 196

**single-area — Exam**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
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
 ip address 10.196.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.196.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.196.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.196.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.196.0.0 0.0.255.255 area 0
 network 172.16.196.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.196.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.196.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.196.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.196.0.0 0.0.255.255 area 0
 network 172.16.196.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.196.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.196.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.196.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.196.0.0 0.0.255.255 area 0
 network 172.16.196.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.196.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.196.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.196.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.196.0.0 0.0.255.255 area 0
 network 172.16.196.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 197

**passive-interface — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router ospf 1
 passive-interface Gi0/0
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.197.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.197.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.197.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.197.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.197.0.0 0.0.255.255 area 0
 network 172.16.197.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router ospf 1
 passive-interface Gi0/2
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.197.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.197.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.197.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.197.0.0 0.0.255.255 area 0
 network 172.16.197.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.197.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.197.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.197.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.197.0.0 0.0.255.255 area 0
 network 172.16.197.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.197.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.197.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.197.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.197.0.0 0.0.255.255 area 0
 network 172.16.197.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 198

**cost — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/0
 ip ospf cost 300
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.198.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.198.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.198.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.198.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.198.0.0 0.0.255.255 area 0
 network 172.16.198.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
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
 ip address 10.198.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.198.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.198.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.198.0.0 0.0.255.255 area 0
 network 172.16.198.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.198.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.198.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.198.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.198.0.0 0.0.255.255 area 0
 network 172.16.198.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.198.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.198.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.198.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.198.0.0 0.0.255.255 area 0
 network 172.16.198.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 199

**point-to-point — Exam**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
interface Gi0/0
 ip ospf network broadcast
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.199.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.199.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.199.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.199.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.199.0.0 0.0.255.255 area 0
 network 172.16.199.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip ospf network point-to-point
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.199.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.199.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.199.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.199.0.0 0.0.255.255 area 0
 network 172.16.199.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip ospf network point-to-point
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.199.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.199.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.199.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.199.0.0 0.0.255.255 area 0
 network 172.16.199.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.199.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.199.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.199.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.199.0.0 0.0.255.255 area 0
 network 172.16.199.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 200

**multi-area — Exam**

Injected changes (diagnostic spoilers):

**R4:**
~~~cisco
interface Gi0/0
 ip ospf 1 area 20
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.200.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.200.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.200.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.200.0.0 0.0.255.255 area 0
 network 172.16.200.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.200.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.200.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.200.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.200.0.0 0.0.255.255 area 0
 network 172.16.200.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.200.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.200.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.200.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.200.0.0 0.0.255.255 area 0
 network 172.16.200.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/1
 ip ospf 1 area 10
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.200.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.200.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.200.0.0 0.0.255.255 area 0
 network 172.16.200.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/0
 ip ospf 1 area 10
exit
interface Loopback0
 ip ospf 1 area 10
exit
end
~~~

## Lab 201

**classic-neighbors — Exam**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
router eigrp 100
 passive-interface Gi0/0
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.201.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.201.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.201.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.201.1 255.255.255.255
exit
router eigrp 100
 network 10.201.0.0 0.0.255.255
 network 172.16.201.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.201.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.201.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.201.2 255.255.255.255
exit
router eigrp 100
 network 10.201.0.0 0.0.255.255
 network 172.16.201.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.201.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.201.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.201.3 255.255.255.255
exit
router eigrp 100
 network 10.201.0.0 0.0.255.255
 network 172.16.201.0 0.0.0.255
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
 ip address 10.201.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.201.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.201.4 255.255.255.255
exit
router eigrp 100
 network 10.201.0.0 0.0.255.255
 network 172.16.201.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 202

**stub — Exam**

Injected changes (diagnostic spoilers):

**R4:**
~~~cisco
router eigrp 100
 no eigrp stub
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.202.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.202.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.202.1 255.255.255.255
exit
router eigrp 100
 network 10.202.0.0 0.0.255.255
 network 172.16.202.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.202.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.202.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.202.2 255.255.255.255
exit
router eigrp 100
 network 10.202.0.0 0.0.255.255
 network 172.16.202.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.202.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.202.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.202.3 255.255.255.255
exit
router eigrp 100
 network 10.202.0.0 0.0.255.255
 network 172.16.202.0 0.0.0.255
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
 ip address 10.202.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.202.4 255.255.255.255
exit
router eigrp 100
 network 10.202.0.0 0.0.255.255
 network 172.16.202.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
router eigrp 100
 eigrp stub connected summary
exit
end
~~~

## Lab 203

**metrics — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/0
 delay 100
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.203.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.203.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.203.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.203.1 255.255.255.255
exit
router eigrp 100
 network 10.203.0.0 0.0.255.255
 network 172.16.203.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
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
 ip address 10.203.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.203.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.203.2 255.255.255.255
exit
router eigrp 100
 network 10.203.0.0 0.0.255.255
 network 172.16.203.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.203.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.203.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.203.3 255.255.255.255
exit
router eigrp 100
 network 10.203.0.0 0.0.255.255
 network 172.16.203.0 0.0.0.255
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
 ip address 10.203.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.203.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.203.4 255.255.255.255
exit
router eigrp 100
 network 10.203.0.0 0.0.255.255
 network 172.16.203.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 204

**ebgp — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 no neighbor 10.204.1.2
 neighbor 10.204.1.2 remote-as 64999
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.204.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.204.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.204.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.204.1 255.255.255.255
exit
router bgp 65001
 network 172.16.204.1 mask 255.255.255.255
 neighbor 10.204.1.2 remote-as 65002
 neighbor 10.204.2.2 remote-as 65003
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.204.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.204.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.204.2 255.255.255.255
exit
router bgp 65002
 network 172.16.204.2 mask 255.255.255.255
 neighbor 10.204.1.1 remote-as 65001
 neighbor 10.204.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.204.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.204.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.204.3 255.255.255.255
exit
router bgp 65003
 network 172.16.204.3 mask 255.255.255.255
 neighbor 10.204.2.1 remote-as 65001
 neighbor 10.204.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.204.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.204.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.204.4 255.255.255.255
exit
router bgp 65004
 network 172.16.204.4 mask 255.255.255.255
 neighbor 10.204.3.1 remote-as 65002
 neighbor 10.204.4.1 remote-as 65003
exit
end
~~~

## Lab 205

**ibgp — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65000
 no neighbor 172.16.205.2 update-source Loopback0
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.205.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.205.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.205.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.205.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.205.0.0 0.0.255.255 area 0
 network 172.16.205.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.205.1 mask 255.255.255.255
 neighbor 172.16.205.2 remote-as 65000
 neighbor 172.16.205.2 update-source Loopback0
 neighbor 172.16.205.3 remote-as 65000
 neighbor 172.16.205.3 update-source Loopback0
 neighbor 172.16.205.4 remote-as 65000
 neighbor 172.16.205.4 update-source Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.205.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.205.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.205.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.205.0.0 0.0.255.255 area 0
 network 172.16.205.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.205.2 mask 255.255.255.255
 neighbor 172.16.205.1 remote-as 65000
 neighbor 172.16.205.1 update-source Loopback0
 neighbor 172.16.205.3 remote-as 65000
 neighbor 172.16.205.3 update-source Loopback0
 neighbor 172.16.205.4 remote-as 65000
 neighbor 172.16.205.4 update-source Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.205.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.205.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.205.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.205.0.0 0.0.255.255 area 0
 network 172.16.205.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.205.3 mask 255.255.255.255
 neighbor 172.16.205.1 remote-as 65000
 neighbor 172.16.205.1 update-source Loopback0
 neighbor 172.16.205.2 remote-as 65000
 neighbor 172.16.205.2 update-source Loopback0
 neighbor 172.16.205.4 remote-as 65000
 neighbor 172.16.205.4 update-source Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.205.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.205.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.205.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.205.0.0 0.0.255.255 area 0
 network 172.16.205.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 network 172.16.205.4 mask 255.255.255.255
 neighbor 172.16.205.1 remote-as 65000
 neighbor 172.16.205.1 update-source Loopback0
 neighbor 172.16.205.2 remote-as 65000
 neighbor 172.16.205.2 update-source Loopback0
 neighbor 172.16.205.3 remote-as 65000
 neighbor 172.16.205.3 update-source Loopback0
exit
interface Loopback10
 ip address 198.51.100.4 255.255.255.255
exit
router bgp 65000
 network 198.51.100.4 mask 255.255.255.255
exit
end
~~~

## Lab 206

**route-reflector — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65000
 no neighbor 172.16.206.2 route-reflector-client
exit
router bgp 65000
 no neighbor 172.16.206.3 route-reflector-client
exit
router bgp 65000
 no neighbor 172.16.206.4 route-reflector-client
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.206.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.206.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.206.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.206.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.206.0.0 0.0.255.255 area 0
 network 172.16.206.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.206.2 remote-as 65000
 neighbor 172.16.206.2 update-source Loopback0
 neighbor 172.16.206.2 route-reflector-client
 neighbor 172.16.206.3 remote-as 65000
 neighbor 172.16.206.3 update-source Loopback0
 neighbor 172.16.206.3 route-reflector-client
 neighbor 172.16.206.4 remote-as 65000
 neighbor 172.16.206.4 update-source Loopback0
 neighbor 172.16.206.4 route-reflector-client
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.206.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.206.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.206.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.206.0.0 0.0.255.255 area 0
 network 172.16.206.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.206.1 remote-as 65000
 neighbor 172.16.206.1 update-source Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.206.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.206.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.206.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.206.0.0 0.0.255.255 area 0
 network 172.16.206.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.206.1 remote-as 65000
 neighbor 172.16.206.1 update-source Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.206.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.206.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.206.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.206.0.0 0.0.255.255 area 0
 network 172.16.206.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Loopback10
 ip address 198.51.100.4 255.255.255.255
exit
router bgp 65000
 neighbor 172.16.206.1 remote-as 65000
 neighbor 172.16.206.1 update-source Loopback0
 network 198.51.100.4 mask 255.255.255.255
exit
end
~~~

## Lab 207

**localpref — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router bgp 65001
 no neighbor 10.207.1.2 route-map POLICY in
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.207.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.207.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.207.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.207.1 255.255.255.255
exit
router bgp 65001
 network 172.16.207.1 mask 255.255.255.255
 neighbor 10.207.1.2 remote-as 65002
 neighbor 10.207.2.2 remote-as 65003
exit
route-map POLICY permit 10
 set local-preference 200
exit
router bgp 65001
 neighbor 10.207.1.2 route-map POLICY in
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.207.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.207.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.207.2 255.255.255.255
exit
router bgp 65002
 network 172.16.207.2 mask 255.255.255.255
 neighbor 10.207.1.1 remote-as 65001
 neighbor 10.207.3.2 remote-as 65004
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.207.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.207.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.207.3 255.255.255.255
exit
router bgp 65003
 network 172.16.207.3 mask 255.255.255.255
 neighbor 10.207.2.1 remote-as 65001
 neighbor 10.207.4.2 remote-as 65004
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.207.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.207.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.207.4 255.255.255.255
exit
router bgp 65004
 network 172.16.207.4 mask 255.255.255.255
 neighbor 10.207.3.1 remote-as 65002
 neighbor 10.207.4.1 remote-as 65003
exit
end
~~~

## Lab 208

**mutual — Exam**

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
 ip address 10.208.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.208.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.208.1 255.255.255.255
exit
router eigrp 100
 network 10.208.1.0 0.0.0.3
 network 172.16.208.1 0.0.0.0
 no auto-summary
 network 10.208.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.208.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.208.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.208.2 255.255.255.255
exit
router eigrp 100
 network 10.208.1.0 0.0.0.3
 network 172.16.208.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.208.2.0 0.0.0.3
 network 10.208.3.0 0.0.0.3
 network 172.16.208.2 0.0.0.0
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
 ip address 10.208.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.208.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.208.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.208.2.0 0.0.0.3
 network 10.208.3.0 0.0.0.3
 network 172.16.208.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.208.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.208.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.208.2.0 0.0.0.3
 network 10.208.3.0 0.0.0.3
 network 172.16.208.4 0.0.0.0
exit
end
~~~

## Lab 209

**tags — Exam**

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
 ip address 10.209.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.209.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.209.1 255.255.255.255
exit
router eigrp 100
 network 10.209.1.0 0.0.0.3
 network 172.16.209.1 0.0.0.0
 no auto-summary
 network 10.209.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.209.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.209.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.209.2 255.255.255.255
exit
router eigrp 100
 network 10.209.1.0 0.0.0.3
 network 172.16.209.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.209.2.0 0.0.0.3
 network 10.209.3.0 0.0.0.3
 network 172.16.209.2 0.0.0.0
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
 ip address 10.209.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.209.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.209.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.209.2.0 0.0.0.3
 network 10.209.3.0 0.0.0.3
 network 172.16.209.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.209.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.209.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.209.2.0 0.0.0.3
 network 10.209.3.0 0.0.0.3
 network 172.16.209.4 0.0.0.0
exit
end
~~~

## Lab 210

**seed-metric — Exam**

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
 ip address 10.210.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.210.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.210.1 255.255.255.255
exit
router eigrp 100
 network 10.210.1.0 0.0.0.3
 network 172.16.210.1 0.0.0.0
 no auto-summary
 network 10.210.4.0 0.0.0.3
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.210.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.210.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.210.2 255.255.255.255
exit
router eigrp 100
 network 10.210.1.0 0.0.0.3
 network 172.16.210.2 0.0.0.0
 no auto-summary
exit
router ospf 1
 router-id 2.2.2.2
 network 10.210.2.0 0.0.0.3
 network 10.210.3.0 0.0.0.3
 network 172.16.210.2 0.0.0.0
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
 ip address 10.210.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.210.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.210.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.210.2.0 0.0.0.3
 network 10.210.3.0 0.0.0.3
 network 172.16.210.3 0.0.0.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.210.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.210.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.210.2.0 0.0.0.3
 network 10.210.3.0 0.0.0.3
 network 172.16.210.4 0.0.0.0
exit
end
~~~

## Lab 211

**gre — Exam**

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
 ip address 10.211.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.211.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.211.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.211.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.211.0.0 0.0.255.255 area 0
 network 172.16.211.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.211.4
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.211.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.211.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.211.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.211.0.0 0.0.255.255 area 0
 network 172.16.211.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.211.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.211.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.211.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.211.0.0 0.0.255.255 area 0
 network 172.16.211.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.211.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.211.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.211.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.211.0.0 0.0.255.255 area 0
 network 172.16.211.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.2 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.211.1
exit
end
~~~

## Lab 212

**gre-overlay — Exam**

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
 ip address 10.212.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.212.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.212.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.212.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.212.0.0 0.0.255.255 area 0
 network 172.16.212.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.212.4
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
 ip address 10.212.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.212.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.212.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.212.0.0 0.0.255.255 area 0
 network 172.16.212.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.212.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.212.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.212.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.212.0.0 0.0.255.255 area 0
 network 172.16.212.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.212.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.212.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.212.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.212.0.0 0.0.255.255 area 0
 network 172.16.212.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Tunnel0
 ip address 192.0.2.2 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.212.1
exit
interface Loopback10
 ip address 198.51.100.4 255.255.255.255
exit
ip route 198.51.100.1 255.255.255.255 192.0.2.1
end
~~~

## Lab 213

**vrf-lite — Exam**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
interface Gi0/0
 no ip vrf forwarding BLUE
 ip address 10.213.1.2 255.255.255.252
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.213.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.213.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.213.1 255.255.255.255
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
 ip address 10.213.1.1 255.255.255.252
 no shutdown
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.213.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.213.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.213.2 255.255.255.255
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
 ip address 10.213.1.2 255.255.255.252
 no shutdown
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.213.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.213.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.213.3 255.255.255.255
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.213.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.213.4 255.255.255.255
exit
end
~~~

## Lab 214

**static-nat — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/0
 no ip nat outside
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.214.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.214.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.214.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.214.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.214.0.0 0.0.255.255 area 0
 network 172.16.214.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip nat inside
exit
interface Gi0/0
 ip nat outside
exit
ip nat inside source static 10.214.5.2 198.51.100.10
router ospf 1
 redistribute static subnets
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.214.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.214.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.214.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.214.0.0 0.0.255.255 area 0
 network 172.16.214.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip route 198.51.100.10 255.255.255.255 10.214.1.1
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.214.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.214.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.214.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.214.0.0 0.0.255.255 area 0
 network 172.16.214.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.214.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.214.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.214.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.214.0.0 0.0.255.255 area 0
 network 172.16.214.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 215

**pat — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no ip nat inside source list 1 interface Gi0/0 overload
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.215.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.215.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.215.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.215.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.215.0.0 0.0.255.255 area 0
 network 172.16.215.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip nat inside
exit
interface Gi0/0
 ip nat outside
exit
access-list 1 permit 10.215.5.0 0.0.0.3
ip nat inside source list 1 interface Gi0/0 overload
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.215.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.215.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.215.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.215.0.0 0.0.255.255 area 0
 network 172.16.215.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.215.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.215.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.215.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.215.0.0 0.0.255.255 area 0
 network 172.16.215.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.215.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.215.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.215.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.215.0.0 0.0.255.255 area 0
 network 172.16.215.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 216

**extended-acl — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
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
 ip address 10.216.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.216.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.216.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.216.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.216.0.0 0.0.255.255 area 0
 network 172.16.216.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip access-list extended LAB
 deny icmp any host 172.16.216.4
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
 ip address 10.216.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.216.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.216.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.216.0.0 0.0.255.255 area 0
 network 172.16.216.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.216.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.216.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.216.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.216.0.0 0.0.255.255 area 0
 network 172.16.216.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.216.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.216.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.216.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.216.0.0 0.0.255.255 area 0
 network 172.16.216.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 217

**standard-acl — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
ip access-list standard LAB
 5 deny any
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.217.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.217.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.217.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.217.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.217.0.0 0.0.255.255 area 0
 network 172.16.217.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip access-list standard LAB
 permit 10.217.5.0 0.0.0.3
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
 ip address 10.217.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.217.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.217.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.217.0.0 0.0.255.255 area 0
 network 172.16.217.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.217.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.217.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.217.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.217.0.0 0.0.255.255 area 0
 network 172.16.217.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.217.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.217.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.217.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.217.0.0 0.0.255.255 area 0
 network 172.16.217.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 218

**ip-sla — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no ip sla schedule 1
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.218.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.218.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.218.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.218.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.218.0.0 0.0.255.255 area 0
 network 172.16.218.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip sla 1
 icmp-echo 172.16.218.4
 frequency 5
exit
ip sla schedule 1 life forever start-time now
track 1 ip sla 1 reachability
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.218.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.218.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.218.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.218.0.0 0.0.255.255 area 0
 network 172.16.218.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.218.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.218.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.218.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.218.0.0 0.0.255.255 area 0
 network 172.16.218.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.218.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.218.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.218.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.218.0.0 0.0.255.255 area 0
 network 172.16.218.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 219

**logging — Exam**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no logging buffered
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.219.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.219.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.219.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.219.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.219.0.0 0.0.255.255 area 0
 network 172.16.219.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
service timestamps log datetime msec
logging buffered 16384 informational
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.219.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.219.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.219.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.219.0.0 0.0.255.255 area 0
 network 172.16.219.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.219.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.219.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.219.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.219.0.0 0.0.255.255 area 0
 network 172.16.219.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.219.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.219.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.219.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.219.0.0 0.0.255.255 area 0
 network 172.16.219.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 220

**restconf — Exam**

Injected changes (diagnostic spoilers):

**XE1:**
~~~cisco
no restconf
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### XE1

~~~cisco
hostname XE1
no ip domain-lookup
interface GigabitEthernet1
 ip address 10.220.1.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.220.1 255.255.255.255
exit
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

### XE2

~~~cisco
hostname XE2
no ip domain-lookup
interface GigabitEthernet1
 ip address 10.220.1.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.220.2 255.255.255.255
exit
end
~~~
