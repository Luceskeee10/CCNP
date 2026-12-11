# Instructor references — IP-Services

These are offline-generated intended configurations; feature-dependent commands require live verification.

## Lab 126

**static-nat — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.126.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.126.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.126.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.126.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.126.0.0 0.0.255.255 area 0
 network 172.16.126.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip nat inside
exit
interface Gi0/0
 ip nat outside
exit
ip nat inside source static 10.126.5.2 198.51.100.10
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
 ip address 10.126.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.126.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.126.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.126.0.0 0.0.255.255 area 0
 network 172.16.126.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip route 198.51.100.10 255.255.255.255 10.126.1.1
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.126.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.126.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.126.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.126.0.0 0.0.255.255 area 0
 network 172.16.126.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.126.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.126.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.126.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.126.0.0 0.0.255.255 area 0
 network 172.16.126.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 127

**static-nat — Troubleshooting**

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
 ip address 10.127.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.127.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.127.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.127.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.127.0.0 0.0.255.255 area 0
 network 172.16.127.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip nat inside
exit
interface Gi0/0
 ip nat outside
exit
ip nat inside source static 10.127.5.2 198.51.100.10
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
 ip address 10.127.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.127.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.127.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.127.0.0 0.0.255.255 area 0
 network 172.16.127.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip route 198.51.100.10 255.255.255.255 10.127.1.1
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.127.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.127.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.127.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.127.0.0 0.0.255.255 area 0
 network 172.16.127.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.127.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.127.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.127.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.127.0.0 0.0.255.255 area 0
 network 172.16.127.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 128

**pat — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.128.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.128.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.128.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.128.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.128.0.0 0.0.255.255 area 0
 network 172.16.128.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip nat inside
exit
interface Gi0/0
 ip nat outside
exit
access-list 1 permit 10.128.5.0 0.0.0.3
ip nat inside source list 1 interface Gi0/0 overload
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.128.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.128.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.128.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.128.0.0 0.0.255.255 area 0
 network 172.16.128.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.128.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.128.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.128.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.128.0.0 0.0.255.255 area 0
 network 172.16.128.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.128.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.128.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.128.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.128.0.0 0.0.255.255 area 0
 network 172.16.128.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 129

**pat — Troubleshooting**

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
 ip address 10.129.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.129.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.129.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.129.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.129.0.0 0.0.255.255 area 0
 network 172.16.129.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip nat inside
exit
interface Gi0/0
 ip nat outside
exit
access-list 1 permit 10.129.5.0 0.0.0.3
ip nat inside source list 1 interface Gi0/0 overload
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.129.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.129.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.129.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.129.0.0 0.0.255.255 area 0
 network 172.16.129.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.129.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.129.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.129.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.129.0.0 0.0.255.255 area 0
 network 172.16.129.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.129.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.129.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.129.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.129.0.0 0.0.255.255 area 0
 network 172.16.129.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 130

**hsrp — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.130.1 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.130.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.130.1 255.255.255.255
exit
interface Gi0/0
 standby 10 ip 192.168.130.254
 standby 10 priority 110
 standby 10 preempt
exit
ip route 172.16.130.2 255.255.255.255 10.130.5.2
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.130.2 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.130.5.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.130.2 255.255.255.255
exit
interface Gi0/0
 standby 10 ip 192.168.130.254
 standby 10 priority 100
 standby 10 preempt
exit
ip route 172.16.130.1 255.255.255.255 10.130.5.1
end
~~~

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
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/1
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/2
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/3
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
end
~~~

## Lab 131

**hsrp — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/0
 standby 10 priority 90
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.131.1 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.131.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.131.1 255.255.255.255
exit
interface Gi0/0
 standby 10 ip 192.168.131.254
 standby 10 priority 110
 standby 10 preempt
exit
ip route 172.16.131.2 255.255.255.255 10.131.5.2
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.131.2 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.131.5.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.131.2 255.255.255.255
exit
interface Gi0/0
 standby 10 ip 192.168.131.254
 standby 10 priority 100
 standby 10 preempt
exit
ip route 172.16.131.1 255.255.255.255 10.131.5.1
end
~~~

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
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/1
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/2
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/3
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
end
~~~

## Lab 132

**vrrp — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.132.1 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.132.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.132.1 255.255.255.255
exit
interface Gi0/0
 vrrp 10 ip 192.168.132.254
 vrrp 10 priority 110
 vrrp 10 preempt
exit
ip route 172.16.132.2 255.255.255.255 10.132.5.2
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.132.2 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.132.5.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.132.2 255.255.255.255
exit
interface Gi0/0
 vrrp 10 ip 192.168.132.254
 vrrp 10 priority 100
 vrrp 10 preempt
exit
ip route 172.16.132.1 255.255.255.255 10.132.5.1
end
~~~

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
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/1
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/2
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/3
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
end
~~~

## Lab 133

**vrrp — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/0
 vrrp 10 priority 90
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.133.1 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.133.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.133.1 255.255.255.255
exit
interface Gi0/0
 vrrp 10 ip 192.168.133.254
 vrrp 10 priority 110
 vrrp 10 preempt
exit
ip route 172.16.133.2 255.255.255.255 10.133.5.2
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.133.2 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.133.5.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.133.2 255.255.255.255
exit
interface Gi0/0
 vrrp 10 ip 192.168.133.254
 vrrp 10 priority 100
 vrrp 10 preempt
exit
ip route 172.16.133.1 255.255.255.255 10.133.5.1
end
~~~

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
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/1
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/2
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/3
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
end
~~~

## Lab 134

**dhcp-server — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.134.1 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.134.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.134.1 255.255.255.255
exit
ip dhcp excluded-address 192.168.134.1 192.168.134.20
ip dhcp pool LAB
 network 192.168.134.0 255.255.255.0
 default-router 192.168.134.1
 dns-server 192.0.2.53
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.134.2 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.134.5.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.134.2 255.255.255.255
exit
end
~~~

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
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/1
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/2
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/3
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
end
~~~

## Lab 135

**dhcp-server — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no service dhcp
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.135.1 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.135.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.135.1 255.255.255.255
exit
ip dhcp excluded-address 192.168.135.1 192.168.135.20
ip dhcp pool LAB
 network 192.168.135.0 255.255.255.0
 default-router 192.168.135.1
 dns-server 192.0.2.53
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.135.2 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.135.5.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.135.2 255.255.255.255
exit
end
~~~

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
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/1
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/2
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
interface GigabitEthernet0/3
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
exit
end
~~~

## Lab 136

**dhcp-relay — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.136.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.136.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.136.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.136.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.136.0.0 0.0.255.255 area 0
 network 172.16.136.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip helper-address 172.16.136.4
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.136.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.136.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.136.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.136.0.0 0.0.255.255 area 0
 network 172.16.136.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.136.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.136.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.136.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.136.0.0 0.0.255.255 area 0
 network 172.16.136.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.136.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.136.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.136.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.136.0.0 0.0.255.255 area 0
 network 172.16.136.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip dhcp pool REMOTE
 network 10.136.5.0 255.255.255.252
 default-router 10.136.5.1
exit
ip dhcp excluded-address 10.136.5.1
end
~~~

## Lab 137

**dhcp-relay — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/2
 no ip helper-address 172.16.137.4
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.137.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.137.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.137.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.137.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.137.0.0 0.0.255.255 area 0
 network 172.16.137.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip helper-address 172.16.137.4
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.137.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.137.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.137.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.137.0.0 0.0.255.255 area 0
 network 172.16.137.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.137.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.137.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.137.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.137.0.0 0.0.255.255 area 0
 network 172.16.137.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.137.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.137.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.137.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.137.0.0 0.0.255.255 area 0
 network 172.16.137.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip dhcp pool REMOTE
 network 10.137.5.0 255.255.255.252
 default-router 10.137.5.1
exit
ip dhcp excluded-address 10.137.5.1
end
~~~

## Lab 138

**ntp — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.138.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.138.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.138.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.138.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.138.0.0 0.0.255.255 area 0
 network 172.16.138.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ntp server 172.16.138.4
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.138.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.138.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.138.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.138.0.0 0.0.255.255 area 0
 network 172.16.138.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.138.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.138.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.138.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.138.0.0 0.0.255.255 area 0
 network 172.16.138.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.138.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.138.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.138.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.138.0.0 0.0.255.255 area 0
 network 172.16.138.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ntp master 3
end
~~~

## Lab 139

**ntp — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no ntp server 172.16.139.4
ntp server 192.0.2.99
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.139.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.139.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.139.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.139.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.139.0.0 0.0.255.255 area 0
 network 172.16.139.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ntp server 172.16.139.4
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.139.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.139.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.139.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.139.0.0 0.0.255.255 area 0
 network 172.16.139.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.139.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.139.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.139.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.139.0.0 0.0.255.255 area 0
 network 172.16.139.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.139.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.139.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.139.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.139.0.0 0.0.255.255 area 0
 network 172.16.139.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ntp master 3
end
~~~

## Lab 140

**ptp-interpretation — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.140.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.140.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.140.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.140.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.140.0.0 0.0.255.255 area 0
 network 172.16.140.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ntp server 172.16.140.4
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.140.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.140.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.140.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.140.0.0 0.0.255.255 area 0
 network 172.16.140.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.140.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.140.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.140.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.140.0.0 0.0.255.255 area 0
 network 172.16.140.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.140.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.140.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.140.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.140.0.0 0.0.255.255 area 0
 network 172.16.140.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ntp master 3
end
~~~
