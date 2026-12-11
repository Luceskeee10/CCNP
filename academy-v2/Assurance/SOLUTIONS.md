# Instructor references — Assurance

These are offline-generated intended configurations; feature-dependent commands require live verification.

## Lab 161

**ip-sla — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.161.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.161.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.161.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.161.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.161.0.0 0.0.255.255 area 0
 network 172.16.161.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip sla 1
 icmp-echo 172.16.161.4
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
 ip address 10.161.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.161.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.161.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.161.0.0 0.0.255.255 area 0
 network 172.16.161.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.161.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.161.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.161.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.161.0.0 0.0.255.255 area 0
 network 172.16.161.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.161.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.161.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.161.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.161.0.0 0.0.255.255 area 0
 network 172.16.161.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 162

**ip-sla — Troubleshooting**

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
 ip address 10.162.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.162.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.162.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.162.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.162.0.0 0.0.255.255 area 0
 network 172.16.162.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip sla 1
 icmp-echo 172.16.162.4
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
 ip address 10.162.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.162.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.162.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.162.0.0 0.0.255.255 area 0
 network 172.16.162.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.162.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.162.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.162.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.162.0.0 0.0.255.255 area 0
 network 172.16.162.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.162.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.162.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.162.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.162.0.0 0.0.255.255 area 0
 network 172.16.162.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 163

**logging — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.163.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.163.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.163.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.163.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.163.0.0 0.0.255.255 area 0
 network 172.16.163.0 0.0.0.255 area 0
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
 ip address 10.163.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.163.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.163.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.163.0.0 0.0.255.255 area 0
 network 172.16.163.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.163.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.163.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.163.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.163.0.0 0.0.255.255 area 0
 network 172.16.163.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.163.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.163.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.163.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.163.0.0 0.0.255.255 area 0
 network 172.16.163.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 164

**logging — Troubleshooting**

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
 ip address 10.164.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.164.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.164.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.164.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.164.0.0 0.0.255.255 area 0
 network 172.16.164.0 0.0.0.255 area 0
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
 ip address 10.164.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.164.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.164.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.164.0.0 0.0.255.255 area 0
 network 172.16.164.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.164.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.164.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.164.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.164.0.0 0.0.255.255 area 0
 network 172.16.164.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.164.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.164.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.164.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.164.0.0 0.0.255.255 area 0
 network 172.16.164.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 165

**snmpv3 — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.165.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.165.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.165.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.165.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.165.0.0 0.0.255.255 area 0
 network 172.16.165.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
snmp-server group LAB v3 priv
snmp-server view LABVIEW iso included
snmp-server group LAB v3 priv read LABVIEW
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.165.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.165.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.165.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.165.0.0 0.0.255.255 area 0
 network 172.16.165.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.165.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.165.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.165.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.165.0.0 0.0.255.255 area 0
 network 172.16.165.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.165.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.165.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.165.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.165.0.0 0.0.255.255 area 0
 network 172.16.165.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 166

**snmpv3 — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no snmp-server group LAB v3 priv
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.166.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.166.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.166.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.166.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.166.0.0 0.0.255.255 area 0
 network 172.16.166.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
snmp-server group LAB v3 priv
snmp-server view LABVIEW iso included
snmp-server group LAB v3 priv read LABVIEW
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.166.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.166.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.166.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.166.0.0 0.0.255.255 area 0
 network 172.16.166.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.166.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.166.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.166.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.166.0.0 0.0.255.255 area 0
 network 172.16.166.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.166.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.166.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.166.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.166.0.0 0.0.255.255 area 0
 network 172.16.166.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 167

**flexible-netflow — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.167.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.167.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.167.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.167.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.167.0.0 0.0.255.255 area 0
 network 172.16.167.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
flow record LAB-REC
 match ipv4 source address
 match ipv4 destination address
 collect counter bytes long
 collect counter packets long
exit
flow monitor LAB-MON
 record LAB-REC
 cache timeout active 60
exit
interface Gi0/2
 ip flow monitor LAB-MON input
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.167.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.167.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.167.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.167.0.0 0.0.255.255 area 0
 network 172.16.167.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.167.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.167.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.167.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.167.0.0 0.0.255.255 area 0
 network 172.16.167.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.167.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.167.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.167.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.167.0.0 0.0.255.255 area 0
 network 172.16.167.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 168

**flexible-netflow — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
interface Gi0/2
 no ip flow monitor LAB-MON input
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.168.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.168.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.168.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.168.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.168.0.0 0.0.255.255 area 0
 network 172.16.168.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
flow record LAB-REC
 match ipv4 source address
 match ipv4 destination address
 collect counter bytes long
 collect counter packets long
exit
flow monitor LAB-MON
 record LAB-REC
 cache timeout active 60
exit
interface Gi0/2
 ip flow monitor LAB-MON input
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.168.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.168.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.168.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.168.0.0 0.0.255.255 area 0
 network 172.16.168.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.168.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.168.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.168.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.168.0.0 0.0.255.255 area 0
 network 172.16.168.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.168.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.168.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.168.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.168.0.0 0.0.255.255 area 0
 network 172.16.168.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 169

**conditional-debug — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.169.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.169.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.169.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.169.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.169.0.0 0.0.255.255 area 0
 network 172.16.169.0 0.0.0.255 area 0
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
 ip address 10.169.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.169.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.169.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.169.0.0 0.0.255.255 area 0
 network 172.16.169.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.169.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.169.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.169.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.169.0.0 0.0.255.255 area 0
 network 172.16.169.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.169.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.169.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.169.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.169.0.0 0.0.255.255 area 0
 network 172.16.169.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 170

**conditional-debug — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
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
 ip address 10.170.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.170.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.170.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.170.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.170.0.0 0.0.255.255 area 0
 network 172.16.170.0 0.0.0.255 area 0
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
 ip address 10.170.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.170.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.170.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.170.0.0 0.0.255.255 area 0
 network 172.16.170.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.170.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.170.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.170.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.170.0.0 0.0.255.255 area 0
 network 172.16.170.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.170.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.170.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.170.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.170.0.0 0.0.255.255 area 0
 network 172.16.170.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 171

**span-rspan-erspan — Configuration**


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

## Lab 172

**span-rspan-erspan — Guided Analysis**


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

## Lab 173

**catalyst-center — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.173.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.173.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.173.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.173.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.173.0.0 0.0.255.255 area 0
 network 172.16.173.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.173.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.173.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.173.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.173.0.0 0.0.255.255 area 0
 network 172.16.173.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.173.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.173.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.173.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.173.0.0 0.0.255.255 area 0
 network 172.16.173.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.173.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.173.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.173.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.173.0.0 0.0.255.255 area 0
 network 172.16.173.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 174

**catalyst-center — Guided Analysis**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.174.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.174.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.174.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.174.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.174.0.0 0.0.255.255 area 0
 network 172.16.174.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.174.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.174.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.174.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.174.0.0 0.0.255.255 area 0
 network 172.16.174.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.174.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.174.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.174.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.174.0.0 0.0.255.255 area 0
 network 172.16.174.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.174.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.174.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.174.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.174.0.0 0.0.255.255 area 0
 network 172.16.174.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 175

**sla-jitter-design — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.175.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.175.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.175.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.175.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.175.0.0 0.0.255.255 area 0
 network 172.16.175.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
ip sla 1
 icmp-echo 172.16.175.4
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
 ip address 10.175.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.175.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.175.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.175.0.0 0.0.255.255 area 0
 network 172.16.175.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.175.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.175.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.175.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.175.0.0 0.0.255.255 area 0
 network 172.16.175.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.175.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.175.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.175.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.175.0.0 0.0.255.255 area 0
 network 172.16.175.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~
