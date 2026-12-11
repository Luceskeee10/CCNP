# Instructor references — Security

These are offline-generated intended configurations; feature-dependent commands require live verification.

## Lab 141

**extended-acl — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.141.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.141.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.141.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.141.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.141.0.0 0.0.255.255 area 0
 network 172.16.141.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip access-list extended LAB
 deny icmp any host 172.16.141.4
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
 ip address 10.141.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.141.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.141.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.141.0.0 0.0.255.255 area 0
 network 172.16.141.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.141.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.141.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.141.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.141.0.0 0.0.255.255 area 0
 network 172.16.141.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.141.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.141.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.141.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.141.0.0 0.0.255.255 area 0
 network 172.16.141.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 142

**extended-acl — Troubleshooting**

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
 ip address 10.142.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.142.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.142.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.142.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.142.0.0 0.0.255.255 area 0
 network 172.16.142.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip access-list extended LAB
 deny icmp any host 172.16.142.4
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
 ip address 10.142.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.142.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.142.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.142.0.0 0.0.255.255 area 0
 network 172.16.142.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.142.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.142.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.142.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.142.0.0 0.0.255.255 area 0
 network 172.16.142.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.142.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.142.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.142.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.142.0.0 0.0.255.255 area 0
 network 172.16.142.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 143

**standard-acl — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.143.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.143.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.143.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.143.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.143.0.0 0.0.255.255 area 0
 network 172.16.143.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip access-list standard LAB
 permit 10.143.5.0 0.0.0.3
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
 ip address 10.143.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.143.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.143.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.143.0.0 0.0.255.255 area 0
 network 172.16.143.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.143.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.143.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.143.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.143.0.0 0.0.255.255 area 0
 network 172.16.143.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.143.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.143.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.143.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.143.0.0 0.0.255.255 area 0
 network 172.16.143.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 144

**standard-acl — Troubleshooting**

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
 ip address 10.144.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.144.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.144.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.144.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.144.0.0 0.0.255.255 area 0
 network 172.16.144.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip access-list standard LAB
 permit 10.144.5.0 0.0.0.3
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
 ip address 10.144.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.144.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.144.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.144.0.0 0.0.255.255 area 0
 network 172.16.144.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.144.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.144.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.144.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.144.0.0 0.0.255.255 area 0
 network 172.16.144.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.144.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.144.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.144.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.144.0.0 0.0.255.255 area 0
 network 172.16.144.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 145

**ssh-local — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.145.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.145.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.145.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.145.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.145.0.0 0.0.255.255 area 0
 network 172.16.145.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip domain-name academy.test
username labadmin privilege 15 secret LAB-ONLY-PASS
ip ssh version 2
line vty 0 4
 login local
 transport input ssh
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.145.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.145.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.145.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.145.0.0 0.0.255.255 area 0
 network 172.16.145.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.145.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.145.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.145.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.145.0.0 0.0.255.255 area 0
 network 172.16.145.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.145.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.145.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.145.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.145.0.0 0.0.255.255 area 0
 network 172.16.145.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 146

**ssh-local — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
line vty 0 4
 transport input telnet
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.146.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.146.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.146.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.146.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.146.0.0 0.0.255.255 area 0
 network 172.16.146.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip domain-name academy.test
username labadmin privilege 15 secret LAB-ONLY-PASS
ip ssh version 2
line vty 0 4
 login local
 transport input ssh
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.146.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.146.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.146.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.146.0.0 0.0.255.255 area 0
 network 172.16.146.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.146.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.146.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.146.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.146.0.0 0.0.255.255 area 0
 network 172.16.146.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.146.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.146.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.146.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.146.0.0 0.0.255.255 area 0
 network 172.16.146.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 147

**aaa-local — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.147.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.147.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.147.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.147.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.147.0.0 0.0.255.255 area 0
 network 172.16.147.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip domain-name academy.test
username labadmin privilege 15 secret LAB-ONLY-PASS
ip ssh version 2
line vty 0 4
 login local
 transport input ssh
exit
aaa new-model
aaa authentication login LAB local
aaa authorization exec LAB local
line vty 0 4
 login authentication LAB
 authorization exec LAB
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.147.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.147.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.147.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.147.0.0 0.0.255.255 area 0
 network 172.16.147.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.147.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.147.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.147.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.147.0.0 0.0.255.255 area 0
 network 172.16.147.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.147.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.147.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.147.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.147.0.0 0.0.255.255 area 0
 network 172.16.147.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 148

**aaa-local — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
line vty 0 4
 no login authentication LAB
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.148.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.148.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.148.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.148.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.148.0.0 0.0.255.255 area 0
 network 172.16.148.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip domain-name academy.test
username labadmin privilege 15 secret LAB-ONLY-PASS
ip ssh version 2
line vty 0 4
 login local
 transport input ssh
exit
aaa new-model
aaa authentication login LAB local
aaa authorization exec LAB local
line vty 0 4
 login authentication LAB
 authorization exec LAB
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.148.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.148.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.148.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.148.0.0 0.0.255.255 area 0
 network 172.16.148.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.148.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.148.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.148.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.148.0.0 0.0.255.255 area 0
 network 172.16.148.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.148.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.148.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.148.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.148.0.0 0.0.255.255 area 0
 network 172.16.148.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 149

**urpf — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.149.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.149.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.149.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.149.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.149.0.0 0.0.255.255 area 0
 network 172.16.149.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip verify unicast source reachable-via rx
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.149.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.149.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.149.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.149.0.0 0.0.255.255 area 0
 network 172.16.149.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.149.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.149.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.149.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.149.0.0 0.0.255.255 area 0
 network 172.16.149.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.149.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.149.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.149.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.149.0.0 0.0.255.255 area 0
 network 172.16.149.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 150

**urpf — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/2
 no ip verify unicast source reachable-via rx
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.150.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.150.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.150.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.150.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.150.0.0 0.0.255.255 area 0
 network 172.16.150.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/2
 ip verify unicast source reachable-via rx
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.150.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.150.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.150.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.150.0.0 0.0.255.255 area 0
 network 172.16.150.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.150.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.150.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.150.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.150.0.0 0.0.255.255 area 0
 network 172.16.150.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.150.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.150.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.150.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.150.0.0 0.0.255.255 area 0
 network 172.16.150.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 151

**ipv6-acl — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.151.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.151.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.151.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.151.1 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 1.1.1.1
exit
interface Loopback0
 ipv6 address 2001:db8:151:100::1/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:151:1::1/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:151:2::1/64
 ipv6 ospf 10 area 0
exit
ipv6 access-list LAB6
 deny icmp any host 2001:db8:151:100::1 echo-request
 permit ipv6 any any
exit
interface Gi0/0
 ipv6 traffic-filter LAB6 in
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.151.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.151.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.151.2 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 2.2.2.2
exit
interface Loopback0
 ipv6 address 2001:db8:151:100::2/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:151:1::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:151:3::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.151.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.151.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.151.3 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 3.3.3.3
exit
interface Loopback0
 ipv6 address 2001:db8:151:100::3/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:151:2::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:151:4::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.151.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.151.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.151.4 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 4.4.4.4
exit
interface Loopback0
 ipv6 address 2001:db8:151:100::4/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:151:3::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:151:4::2/64
 ipv6 ospf 10 area 0
exit
end
~~~

## Lab 152

**ipv6-acl — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/0
 no ipv6 traffic-filter LAB6 in
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.152.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.152.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.152.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.152.1 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 1.1.1.1
exit
interface Loopback0
 ipv6 address 2001:db8:152:100::1/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:152:1::1/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:152:2::1/64
 ipv6 ospf 10 area 0
exit
ipv6 access-list LAB6
 deny icmp any host 2001:db8:152:100::1 echo-request
 permit ipv6 any any
exit
interface Gi0/0
 ipv6 traffic-filter LAB6 in
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.152.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.152.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.152.2 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 2.2.2.2
exit
interface Loopback0
 ipv6 address 2001:db8:152:100::2/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:152:1::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:152:3::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.152.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.152.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.152.3 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 3.3.3.3
exit
interface Loopback0
 ipv6 address 2001:db8:152:100::3/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:152:2::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:152:4::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.152.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.152.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.152.4 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 4.4.4.4
exit
interface Loopback0
 ipv6 address 2001:db8:152:100::4/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:152:3::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:152:4::2/64
 ipv6 ospf 10 area 0
exit
end
~~~

## Lab 153

**copp — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.153.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.153.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.153.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.153.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.153.0.0 0.0.255.255 area 0
 network 172.16.153.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip access-list extended CONTROL-SSH
 permit tcp any any eq 22
exit
class-map match-all SSH-CONTROL
 match access-group name CONTROL-SSH
exit
policy-map CP-POLICY
 class SSH-CONTROL
  police 64000 conform-action transmit exceed-action drop
 exit
exit
control-plane
 service-policy input CP-POLICY
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.153.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.153.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.153.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.153.0.0 0.0.255.255 area 0
 network 172.16.153.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.153.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.153.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.153.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.153.0.0 0.0.255.255 area 0
 network 172.16.153.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.153.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.153.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.153.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.153.0.0 0.0.255.255 area 0
 network 172.16.153.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 154

**copp — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
control-plane
 no service-policy input CP-POLICY
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.154.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.154.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.154.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.154.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.154.0.0 0.0.255.255 area 0
 network 172.16.154.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip access-list extended CONTROL-SSH
 permit tcp any any eq 22
exit
class-map match-all SSH-CONTROL
 match access-group name CONTROL-SSH
exit
policy-map CP-POLICY
 class SSH-CONTROL
  police 64000 conform-action transmit exceed-action drop
 exit
exit
control-plane
 service-policy input CP-POLICY
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.154.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.154.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.154.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.154.0.0 0.0.255.255 area 0
 network 172.16.154.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.154.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.154.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.154.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.154.0.0 0.0.255.255 area 0
 network 172.16.154.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.154.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.154.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.154.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.154.0.0 0.0.255.255 area 0
 network 172.16.154.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 155

**radius-tacacs — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.155.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.155.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.155.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.155.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.155.0.0 0.0.255.255 area 0
 network 172.16.155.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip domain-name academy.test
username labadmin privilege 15 secret LAB-ONLY-PASS
ip ssh version 2
line vty 0 4
 login local
 transport input ssh
exit
aaa new-model
aaa authentication login LAB local
aaa authorization exec LAB local
line vty 0 4
 login authentication LAB
 authorization exec LAB
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.155.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.155.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.155.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.155.0.0 0.0.255.255 area 0
 network 172.16.155.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.155.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.155.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.155.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.155.0.0 0.0.255.255 area 0
 network 172.16.155.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.155.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.155.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.155.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.155.0.0 0.0.255.255 area 0
 network 172.16.155.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 156

**radius-tacacs — Guided Analysis**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.156.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.156.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.156.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.156.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.156.0.0 0.0.255.255 area 0
 network 172.16.156.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip domain-name academy.test
username labadmin privilege 15 secret LAB-ONLY-PASS
ip ssh version 2
line vty 0 4
 login local
 transport input ssh
exit
aaa new-model
aaa authentication login LAB local
aaa authorization exec LAB local
line vty 0 4
 login authentication LAB
 authorization exec LAB
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.156.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.156.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.156.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.156.0.0 0.0.255.255 area 0
 network 172.16.156.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.156.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.156.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.156.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.156.0.0 0.0.255.255 area 0
 network 172.16.156.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.156.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.156.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.156.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.156.0.0 0.0.255.255 area 0
 network 172.16.156.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 157

**ipv6-first-hop — Configuration**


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

## Lab 158

**ipv6-first-hop — Guided Analysis**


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

## Lab 159

**trustsec-macsec — Configuration**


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

## Lab 160

**extended-acl — Guided Analysis**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.160.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.160.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.160.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.160.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.160.0.0 0.0.255.255 area 0
 network 172.16.160.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip access-list extended LAB
 deny icmp any host 172.16.160.4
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
 ip address 10.160.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.160.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.160.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.160.0.0 0.0.255.255 area 0
 network 172.16.160.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.160.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.160.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.160.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.160.0.0 0.0.255.255 area 0
 network 172.16.160.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.160.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.160.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.160.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.160.0.0 0.0.255.255 area 0
 network 172.16.160.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~
