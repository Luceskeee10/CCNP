# Instructor references — OSPF

These are offline-generated intended configurations; feature-dependent commands require live verification.

## Lab 021

**single-area — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.21.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.21.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.21.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.21.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.21.0.0 0.0.255.255 area 0
 network 172.16.21.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.21.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.21.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.21.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.21.0.0 0.0.255.255 area 0
 network 172.16.21.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.21.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.21.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.21.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.21.0.0 0.0.255.255 area 0
 network 172.16.21.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.21.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.21.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.21.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.21.0.0 0.0.255.255 area 0
 network 172.16.21.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 022

**single-area — Troubleshooting**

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
 ip address 10.22.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.22.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.22.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.22.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.22.0.0 0.0.255.255 area 0
 network 172.16.22.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.22.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.22.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.22.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.22.0.0 0.0.255.255 area 0
 network 172.16.22.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.22.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.22.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.22.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.22.0.0 0.0.255.255 area 0
 network 172.16.22.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.22.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.22.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.22.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.22.0.0 0.0.255.255 area 0
 network 172.16.22.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 023

**passive-interface — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.23.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.23.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.23.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.23.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.23.0.0 0.0.255.255 area 0
 network 172.16.23.0 0.0.0.255 area 0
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
 ip address 10.23.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.23.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.23.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.23.0.0 0.0.255.255 area 0
 network 172.16.23.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.23.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.23.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.23.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.23.0.0 0.0.255.255 area 0
 network 172.16.23.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.23.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.23.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.23.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.23.0.0 0.0.255.255 area 0
 network 172.16.23.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 024

**passive-interface — Troubleshooting**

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
 ip address 10.24.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.24.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.24.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.24.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.24.0.0 0.0.255.255 area 0
 network 172.16.24.0 0.0.0.255 area 0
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
 ip address 10.24.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.24.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.24.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.24.0.0 0.0.255.255 area 0
 network 172.16.24.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.24.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.24.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.24.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.24.0.0 0.0.255.255 area 0
 network 172.16.24.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.24.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.24.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.24.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.24.0.0 0.0.255.255 area 0
 network 172.16.24.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 025

**cost — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.25.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.25.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.25.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.25.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.25.0.0 0.0.255.255 area 0
 network 172.16.25.0 0.0.0.255 area 0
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
 ip address 10.25.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.25.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.25.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.25.0.0 0.0.255.255 area 0
 network 172.16.25.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.25.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.25.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.25.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.25.0.0 0.0.255.255 area 0
 network 172.16.25.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.25.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.25.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.25.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.25.0.0 0.0.255.255 area 0
 network 172.16.25.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 026

**cost — Troubleshooting**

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
 ip address 10.26.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.26.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.26.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.26.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.26.0.0 0.0.255.255 area 0
 network 172.16.26.0 0.0.0.255 area 0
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
 ip address 10.26.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.26.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.26.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.26.0.0 0.0.255.255 area 0
 network 172.16.26.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.26.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.26.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.26.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.26.0.0 0.0.255.255 area 0
 network 172.16.26.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.26.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.26.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.26.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.26.0.0 0.0.255.255 area 0
 network 172.16.26.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 027

**point-to-point — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.27.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.27.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.27.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.27.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.27.0.0 0.0.255.255 area 0
 network 172.16.27.0 0.0.0.255 area 0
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
 ip address 10.27.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.27.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.27.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.27.0.0 0.0.255.255 area 0
 network 172.16.27.0 0.0.0.255 area 0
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
 ip address 10.27.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.27.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.27.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.27.0.0 0.0.255.255 area 0
 network 172.16.27.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.27.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.27.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.27.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.27.0.0 0.0.255.255 area 0
 network 172.16.27.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 028

**point-to-point — Troubleshooting**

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
 ip address 10.28.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.28.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.28.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.28.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.28.0.0 0.0.255.255 area 0
 network 172.16.28.0 0.0.0.255 area 0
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
 ip address 10.28.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.28.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.28.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.28.0.0 0.0.255.255 area 0
 network 172.16.28.0 0.0.0.255 area 0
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
 ip address 10.28.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.28.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.28.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.28.0.0 0.0.255.255 area 0
 network 172.16.28.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.28.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.28.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.28.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.28.0.0 0.0.255.255 area 0
 network 172.16.28.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 029

**multi-area — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.29.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.29.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.29.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.29.0.0 0.0.255.255 area 0
 network 172.16.29.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.29.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.29.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.29.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.29.0.0 0.0.255.255 area 0
 network 172.16.29.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.29.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.29.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.29.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.29.0.0 0.0.255.255 area 0
 network 172.16.29.0 0.0.0.255 area 0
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
 ip address 10.29.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.29.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.29.0.0 0.0.255.255 area 0
 network 172.16.29.0 0.0.0.255 area 0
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

## Lab 030

**multi-area — Troubleshooting**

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
 ip address 10.30.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.30.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.30.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.30.0.0 0.0.255.255 area 0
 network 172.16.30.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.30.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.30.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.30.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.30.0.0 0.0.255.255 area 0
 network 172.16.30.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.30.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.30.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.30.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.30.0.0 0.0.255.255 area 0
 network 172.16.30.0 0.0.0.255 area 0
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
 ip address 10.30.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.30.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.30.0.0 0.0.255.255 area 0
 network 172.16.30.0 0.0.0.255 area 0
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

## Lab 031

**stub-area — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.31.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.31.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.31.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.31.0.0 0.0.255.255 area 0
 network 172.16.31.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.31.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.31.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.31.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.31.0.0 0.0.255.255 area 0
 network 172.16.31.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.31.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.31.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.31.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.31.0.0 0.0.255.255 area 0
 network 172.16.31.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/1
 ip ospf 1 area 10
exit
router ospf 1
 area 10 stub
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.31.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.31.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.31.0.0 0.0.255.255 area 0
 network 172.16.31.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/0
 ip ospf 1 area 10
exit
interface Loopback0
 ip ospf 1 area 10
exit
router ospf 1
 area 10 stub
exit
end
~~~

## Lab 032

**stub-area — Troubleshooting**

Injected changes (diagnostic spoilers):

**R4:**
~~~cisco
router ospf 1
 no area 10 stub
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.32.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.32.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.32.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.32.0.0 0.0.255.255 area 0
 network 172.16.32.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.32.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.32.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.32.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.32.0.0 0.0.255.255 area 0
 network 172.16.32.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.32.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.32.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.32.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.32.0.0 0.0.255.255 area 0
 network 172.16.32.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/1
 ip ospf 1 area 10
exit
router ospf 1
 area 10 stub
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.32.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.32.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.32.0.0 0.0.255.255 area 0
 network 172.16.32.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/0
 ip ospf 1 area 10
exit
interface Loopback0
 ip ospf 1 area 10
exit
router ospf 1
 area 10 stub
exit
end
~~~

## Lab 033

**nssa — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.33.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.33.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.33.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.33.0.0 0.0.255.255 area 0
 network 172.16.33.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.33.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.33.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.33.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.33.0.0 0.0.255.255 area 0
 network 172.16.33.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.33.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.33.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.33.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.33.0.0 0.0.255.255 area 0
 network 172.16.33.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/1
 ip ospf 1 area 10
exit
router ospf 1
 area 10 nssa
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.33.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.33.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.33.0.0 0.0.255.255 area 0
 network 172.16.33.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/0
 ip ospf 1 area 10
exit
interface Loopback0
 ip ospf 1 area 10
exit
router ospf 1
 area 10 nssa
exit
ip route 198.51.100.4 255.255.255.255 Null0
router ospf 1
 redistribute static subnets
exit
end
~~~

## Lab 034

**nssa — Troubleshooting**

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
 ip address 10.34.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.34.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.34.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.34.0.0 0.0.255.255 area 0
 network 172.16.34.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.34.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.34.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.34.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.34.0.0 0.0.255.255 area 0
 network 172.16.34.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.34.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.34.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.34.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.34.0.0 0.0.255.255 area 0
 network 172.16.34.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/1
 ip ospf 1 area 10
exit
router ospf 1
 area 10 nssa
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.34.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.34.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.34.0.0 0.0.255.255 area 0
 network 172.16.34.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/0
 ip ospf 1 area 10
exit
interface Loopback0
 ip ospf 1 area 10
exit
router ospf 1
 area 10 nssa
exit
ip route 198.51.100.4 255.255.255.255 Null0
router ospf 1
 redistribute static subnets
exit
end
~~~

## Lab 035

**authentication — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.35.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.35.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.35.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.35.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.35.0.0 0.0.255.255 area 0
 network 172.16.35.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 LAB-ONLY
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.35.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.35.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.35.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.35.0.0 0.0.255.255 area 0
 network 172.16.35.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 LAB-ONLY
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.35.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.35.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.35.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.35.0.0 0.0.255.255 area 0
 network 172.16.35.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.35.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.35.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.35.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.35.0.0 0.0.255.255 area 0
 network 172.16.35.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 036

**authentication — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
interface Gi0/0
 ip ospf message-digest-key 1 md5 WRONG-LAB
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.36.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.36.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.36.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.36.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.36.0.0 0.0.255.255 area 0
 network 172.16.36.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 LAB-ONLY
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.36.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.36.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.36.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.36.0.0 0.0.255.255 area 0
 network 172.16.36.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip ospf authentication message-digest
 ip ospf message-digest-key 1 md5 LAB-ONLY
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.36.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.36.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.36.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.36.0.0 0.0.255.255 area 0
 network 172.16.36.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.36.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.36.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.36.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.36.0.0 0.0.255.255 area 0
 network 172.16.36.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 037

**mtu — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.37.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.37.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.37.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.37.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.37.0.0 0.0.255.255 area 0
 network 172.16.37.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip mtu 1400
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.37.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.37.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.37.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.37.0.0 0.0.255.255 area 0
 network 172.16.37.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip mtu 1400
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.37.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.37.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.37.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.37.0.0 0.0.255.255 area 0
 network 172.16.37.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.37.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.37.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.37.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.37.0.0 0.0.255.255 area 0
 network 172.16.37.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 038

**mtu — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
interface Gi0/0
 ip mtu 1300
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.38.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.38.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.38.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.38.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.38.0.0 0.0.255.255 area 0
 network 172.16.38.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip mtu 1400
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.38.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.38.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.38.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.38.0.0 0.0.255.255 area 0
 network 172.16.38.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface Gi0/0
 ip mtu 1400
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.38.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.38.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.38.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.38.0.0 0.0.255.255 area 0
 network 172.16.38.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.38.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.38.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.38.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.38.0.0 0.0.255.255 area 0
 network 172.16.38.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 039

**ospfv3 — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.39.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.39.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.39.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.39.1 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 1.1.1.1
exit
interface Loopback0
 ipv6 address 2001:db8:39:100::1/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:39:1::1/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:39:2::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.39.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.39.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.39.2 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 2.2.2.2
exit
interface Loopback0
 ipv6 address 2001:db8:39:100::2/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:39:1::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:39:3::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.39.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.39.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.39.3 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 3.3.3.3
exit
interface Loopback0
 ipv6 address 2001:db8:39:100::3/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:39:2::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:39:4::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.39.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.39.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.39.4 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 4.4.4.4
exit
interface Loopback0
 ipv6 address 2001:db8:39:100::4/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:39:3::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:39:4::2/64
 ipv6 ospf 10 area 0
exit
end
~~~

## Lab 040

**ospfv3 — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
interface Gi0/0
 no ipv6 ospf 10 area 0
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.40.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.40.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.40.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.40.1 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 1.1.1.1
exit
interface Loopback0
 ipv6 address 2001:db8:40:100::1/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:40:1::1/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:40:2::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.40.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.40.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.40.2 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 2.2.2.2
exit
interface Loopback0
 ipv6 address 2001:db8:40:100::2/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:40:1::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:40:3::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.40.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.40.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.40.3 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 3.3.3.3
exit
interface Loopback0
 ipv6 address 2001:db8:40:100::3/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:40:2::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:40:4::1/64
 ipv6 ospf 10 area 0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.40.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.40.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.40.4 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router ospf 10
 router-id 4.4.4.4
exit
interface Loopback0
 ipv6 address 2001:db8:40:100::4/128
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:40:3::2/64
 ipv6 ospf 10 area 0
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:40:4::2/64
 ipv6 ospf 10 area 0
exit
end
~~~

## Lab 041

**summarization — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.41.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.41.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.41.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.41.0.0 0.0.255.255 area 0
 network 172.16.41.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.41.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.41.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.41.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.41.0.0 0.0.255.255 area 0
 network 172.16.41.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.41.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.41.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.41.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.41.0.0 0.0.255.255 area 0
 network 172.16.41.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/1
 ip ospf 1 area 10
exit
router ospf 1
 area 10 range 198.51.100.0 255.255.255.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.41.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.41.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.41.0.0 0.0.255.255 area 0
 network 172.16.41.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/0
 ip ospf 1 area 10
exit
interface Loopback0
 ip ospf 1 area 10
exit
interface Loopback10
 ip address 198.51.100.1 255.255.255.128
 ip ospf 1 area 10
 ip ospf network point-to-point
exit
interface Loopback11
 ip address 198.51.100.129 255.255.255.128
 ip ospf 1 area 10
 ip ospf network point-to-point
exit
end
~~~

## Lab 042

**summarization — Troubleshooting**

Injected changes (diagnostic spoilers):

**R3:**
~~~cisco
router ospf 1
 no area 10 range 198.51.100.0 255.255.255.0
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.42.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.42.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.42.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.42.0.0 0.0.255.255 area 0
 network 172.16.42.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.42.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.42.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.42.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.42.0.0 0.0.255.255 area 0
 network 172.16.42.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.42.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.42.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.42.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.42.0.0 0.0.255.255 area 0
 network 172.16.42.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/1
 ip ospf 1 area 10
exit
router ospf 1
 area 10 range 198.51.100.0 255.255.255.0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.42.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.42.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.42.0.0 0.0.255.255 area 0
 network 172.16.42.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
interface GigabitEthernet0/0
 ip ospf 1 area 10
exit
interface Loopback0
 ip ospf 1 area 10
exit
interface Loopback10
 ip address 198.51.100.1 255.255.255.128
 ip ospf 1 area 10
 ip ospf network point-to-point
exit
interface Loopback11
 ip address 198.51.100.129 255.255.255.128
 ip ospf 1 area 10
 ip ospf network point-to-point
exit
end
~~~

## Lab 043

**router-id — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.43.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.43.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.43.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.43.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.43.0.0 0.0.255.255 area 0
 network 172.16.43.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.43.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.43.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.43.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.43.0.0 0.0.255.255 area 0
 network 172.16.43.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.43.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.43.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.43.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.43.0.0 0.0.255.255 area 0
 network 172.16.43.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.43.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.43.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.43.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.43.0.0 0.0.255.255 area 0
 network 172.16.43.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 044

**router-id — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
router ospf 1
 router-id 1.1.1.1
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.44.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.44.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.44.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.44.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.44.0.0 0.0.255.255 area 0
 network 172.16.44.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.44.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.44.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.44.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.44.0.0 0.0.255.255 area 0
 network 172.16.44.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.44.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.44.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.44.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.44.0.0 0.0.255.255 area 0
 network 172.16.44.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.44.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.44.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.44.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.44.0.0 0.0.255.255 area 0
 network 172.16.44.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 045

**dr-bdr — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.45.1 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.45.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.45.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 192.168.45.0 0.0.0.255 area 0
exit
interface Gi0/0
 ip ospf priority 100
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 192.168.45.2 255.255.255.0
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.45.5.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.45.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 192.168.45.0 0.0.0.255 area 0
exit
interface Gi0/0
 ip ospf priority 50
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
