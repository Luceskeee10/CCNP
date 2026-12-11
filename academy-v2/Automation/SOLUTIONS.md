# Instructor references — Automation

These are offline-generated intended configurations; feature-dependent commands require live verification.

## Lab 176

**restconf — Configuration**


### XE1

~~~cisco
hostname XE1
no ip domain-lookup
interface GigabitEthernet1
 ip address 10.176.1.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.176.1 255.255.255.255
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
 ip address 10.176.1.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.176.2 255.255.255.255
exit
end
~~~

## Lab 177

**restconf — Troubleshooting**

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
 ip address 10.177.1.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.177.1 255.255.255.255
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
 ip address 10.177.1.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.177.2 255.255.255.255
exit
end
~~~

## Lab 178

**netconf — Configuration**


### XE1

~~~cisco
hostname XE1
no ip domain-lookup
interface GigabitEthernet1
 ip address 10.178.1.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.178.1 255.255.255.255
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
 ip address 10.178.1.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.178.2 255.255.255.255
exit
end
~~~

## Lab 179

**netconf — Troubleshooting**

Injected changes (diagnostic spoilers):

**XE1:**
~~~cisco
no netconf-yang
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### XE1

~~~cisco
hostname XE1
no ip domain-lookup
interface GigabitEthernet1
 ip address 10.179.1.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.179.1 255.255.255.255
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
 ip address 10.179.1.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.179.2 255.255.255.255
exit
end
~~~

## Lab 180

**json — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.180.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.180.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.180.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.180.1 255.255.255.255
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.180.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.180.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.180.2 255.255.255.255
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.180.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.180.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.180.3 255.255.255.255
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.180.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.180.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.180.4 255.255.255.255
exit
end
~~~

## Lab 181

**json — Guided Analysis**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.181.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.181.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.181.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.181.1 255.255.255.255
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.181.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.181.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.181.2 255.255.255.255
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.181.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.181.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.181.3 255.255.255.255
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.181.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.181.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.181.4 255.255.255.255
exit
end
~~~

## Lab 182

**python — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.182.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.182.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.182.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.182.1 255.255.255.255
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.182.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.182.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.182.2 255.255.255.255
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.182.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.182.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.182.3 255.255.255.255
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.182.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.182.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.182.4 255.255.255.255
exit
end
~~~

## Lab 183

**python — Guided Analysis**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.183.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.183.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.183.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.183.1 255.255.255.255
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.183.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.183.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.183.2 255.255.255.255
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.183.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.183.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.183.3 255.255.255.255
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.183.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.183.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.183.4 255.255.255.255
exit
end
~~~

## Lab 184

**eem — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.184.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.184.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.184.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.184.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.184.0.0 0.0.255.255 area 0
 network 172.16.184.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
service timestamps log datetime msec
logging buffered 16384 informational
event manager applet LAB-CHECK
 event none
 action 1.0 syslog msg "LAB-CHECK completed"
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.184.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.184.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.184.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.184.0.0 0.0.255.255 area 0
 network 172.16.184.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.184.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.184.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.184.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.184.0.0 0.0.255.255 area 0
 network 172.16.184.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.184.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.184.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.184.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.184.0.0 0.0.255.255 area 0
 network 172.16.184.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 185

**eem — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
no event manager applet LAB-CHECK
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.185.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.185.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.185.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.185.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.185.0.0 0.0.255.255 area 0
 network 172.16.185.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
service timestamps log datetime msec
logging buffered 16384 informational
event manager applet LAB-CHECK
 event none
 action 1.0 syslog msg "LAB-CHECK completed"
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.185.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.185.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.185.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.185.0.0 0.0.255.255 area 0
 network 172.16.185.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.185.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.185.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.185.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.185.0.0 0.0.255.255 area 0
 network 172.16.185.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.185.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.185.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.185.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.185.0.0 0.0.255.255 area 0
 network 172.16.185.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 186

**ansible — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.186.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.186.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.186.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.186.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.186.0.0 0.0.255.255 area 0
 network 172.16.186.0 0.0.0.255 area 0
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
 ip address 10.186.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.186.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.186.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.186.0.0 0.0.255.255 area 0
 network 172.16.186.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.186.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.186.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.186.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.186.0.0 0.0.255.255 area 0
 network 172.16.186.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.186.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.186.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.186.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.186.0.0 0.0.255.255 area 0
 network 172.16.186.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 187

**ansible — Guided Analysis**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.187.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.187.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.187.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.187.1 255.255.255.255
exit
router ospf 1
 router-id 1.1.1.1
 network 10.187.0.0 0.0.255.255 area 0
 network 172.16.187.0 0.0.0.255 area 0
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
 ip address 10.187.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.187.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.187.2 255.255.255.255
exit
router ospf 1
 router-id 2.2.2.2
 network 10.187.0.0 0.0.255.255 area 0
 network 172.16.187.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.187.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.187.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.187.3 255.255.255.255
exit
router ospf 1
 router-id 3.3.3.3
 network 10.187.0.0 0.0.255.255 area 0
 network 172.16.187.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.187.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.187.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.187.4 255.255.255.255
exit
router ospf 1
 router-id 4.4.4.4
 network 10.187.0.0 0.0.255.255 area 0
 network 172.16.187.0 0.0.0.255 area 0
 passive-interface Loopback0
exit
end
~~~

## Lab 188

**controller-api — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.188.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.188.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.188.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.188.1 255.255.255.255
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.188.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.188.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.188.2 255.255.255.255
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.188.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.188.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.188.3 255.255.255.255
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.188.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.188.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.188.4 255.255.255.255
exit
end
~~~

## Lab 189

**controller-api — Guided Analysis**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.189.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.189.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.189.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.189.1 255.255.255.255
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.189.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.189.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.189.2 255.255.255.255
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.189.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.189.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.189.3 255.255.255.255
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.189.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.189.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.189.4 255.255.255.255
exit
end
~~~

## Lab 190

**yang-model — Configuration**


### XE1

~~~cisco
hostname XE1
no ip domain-lookup
interface GigabitEthernet1
 ip address 10.190.1.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.190.1 255.255.255.255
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
 ip address 10.190.1.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.190.2 255.255.255.255
exit
end
~~~
