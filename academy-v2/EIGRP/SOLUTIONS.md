# Instructor references — EIGRP

These are offline-generated intended configurations; feature-dependent commands require live verification.

## Lab 046

**classic-neighbors — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.46.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.46.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.46.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.46.1 255.255.255.255
exit
router eigrp 100
 network 10.46.0.0 0.0.255.255
 network 172.16.46.0 0.0.0.255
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
 ip address 10.46.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.46.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.46.2 255.255.255.255
exit
router eigrp 100
 network 10.46.0.0 0.0.255.255
 network 172.16.46.0 0.0.0.255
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
 ip address 10.46.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.46.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.46.3 255.255.255.255
exit
router eigrp 100
 network 10.46.0.0 0.0.255.255
 network 172.16.46.0 0.0.0.255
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
 ip address 10.46.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.46.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.46.4 255.255.255.255
exit
router eigrp 100
 network 10.46.0.0 0.0.255.255
 network 172.16.46.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 047

**classic-neighbors — Troubleshooting**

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
 ip address 10.47.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.47.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.47.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.47.1 255.255.255.255
exit
router eigrp 100
 network 10.47.0.0 0.0.255.255
 network 172.16.47.0 0.0.0.255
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
 ip address 10.47.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.47.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.47.2 255.255.255.255
exit
router eigrp 100
 network 10.47.0.0 0.0.255.255
 network 172.16.47.0 0.0.0.255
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
 ip address 10.47.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.47.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.47.3 255.255.255.255
exit
router eigrp 100
 network 10.47.0.0 0.0.255.255
 network 172.16.47.0 0.0.0.255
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
 ip address 10.47.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.47.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.47.4 255.255.255.255
exit
router eigrp 100
 network 10.47.0.0 0.0.255.255
 network 172.16.47.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 048

**stub — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.48.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.48.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.48.1 255.255.255.255
exit
router eigrp 100
 network 10.48.0.0 0.0.255.255
 network 172.16.48.0 0.0.0.255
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
 ip address 10.48.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.48.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.48.2 255.255.255.255
exit
router eigrp 100
 network 10.48.0.0 0.0.255.255
 network 172.16.48.0 0.0.0.255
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
 ip address 10.48.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.48.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.48.3 255.255.255.255
exit
router eigrp 100
 network 10.48.0.0 0.0.255.255
 network 172.16.48.0 0.0.0.255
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
 ip address 10.48.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.48.4 255.255.255.255
exit
router eigrp 100
 network 10.48.0.0 0.0.255.255
 network 172.16.48.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
router eigrp 100
 eigrp stub connected summary
exit
end
~~~

## Lab 049

**stub — Troubleshooting**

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
 ip address 10.49.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.49.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.49.1 255.255.255.255
exit
router eigrp 100
 network 10.49.0.0 0.0.255.255
 network 172.16.49.0 0.0.0.255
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
 ip address 10.49.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.49.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.49.2 255.255.255.255
exit
router eigrp 100
 network 10.49.0.0 0.0.255.255
 network 172.16.49.0 0.0.0.255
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
 ip address 10.49.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.49.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.49.3 255.255.255.255
exit
router eigrp 100
 network 10.49.0.0 0.0.255.255
 network 172.16.49.0 0.0.0.255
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
 ip address 10.49.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.49.4 255.255.255.255
exit
router eigrp 100
 network 10.49.0.0 0.0.255.255
 network 172.16.49.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
router eigrp 100
 eigrp stub connected summary
exit
end
~~~

## Lab 050

**metrics — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.50.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.50.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.50.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.50.1 255.255.255.255
exit
router eigrp 100
 network 10.50.0.0 0.0.255.255
 network 172.16.50.0 0.0.0.255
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
 ip address 10.50.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.50.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.50.2 255.255.255.255
exit
router eigrp 100
 network 10.50.0.0 0.0.255.255
 network 172.16.50.0 0.0.0.255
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
 ip address 10.50.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.50.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.50.3 255.255.255.255
exit
router eigrp 100
 network 10.50.0.0 0.0.255.255
 network 172.16.50.0 0.0.0.255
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
 ip address 10.50.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.50.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.50.4 255.255.255.255
exit
router eigrp 100
 network 10.50.0.0 0.0.255.255
 network 172.16.50.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 051

**metrics — Troubleshooting**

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
 ip address 10.51.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.51.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.51.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.51.1 255.255.255.255
exit
router eigrp 100
 network 10.51.0.0 0.0.255.255
 network 172.16.51.0 0.0.0.255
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
 ip address 10.51.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.51.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.51.2 255.255.255.255
exit
router eigrp 100
 network 10.51.0.0 0.0.255.255
 network 172.16.51.0 0.0.0.255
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
 ip address 10.51.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.51.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.51.3 255.255.255.255
exit
router eigrp 100
 network 10.51.0.0 0.0.255.255
 network 172.16.51.0 0.0.0.255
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
 ip address 10.51.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.51.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.51.4 255.255.255.255
exit
router eigrp 100
 network 10.51.0.0 0.0.255.255
 network 172.16.51.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 052

**variance — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.52.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.52.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.52.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.52.1 255.255.255.255
exit
router eigrp 100
 network 10.52.0.0 0.0.255.255
 network 172.16.52.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
router eigrp 100
 variance 2
 maximum-paths 4
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.52.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.52.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.52.2 255.255.255.255
exit
router eigrp 100
 network 10.52.0.0 0.0.255.255
 network 172.16.52.0 0.0.0.255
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
 ip address 10.52.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.52.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.52.3 255.255.255.255
exit
router eigrp 100
 network 10.52.0.0 0.0.255.255
 network 172.16.52.0 0.0.0.255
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
 ip address 10.52.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.52.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.52.4 255.255.255.255
exit
router eigrp 100
 network 10.52.0.0 0.0.255.255
 network 172.16.52.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 053

**variance — Troubleshooting**

Injected changes (diagnostic spoilers):

**R1:**
~~~cisco
router eigrp 100
 variance 1
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.53.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.53.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.53.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.53.1 255.255.255.255
exit
router eigrp 100
 network 10.53.0.0 0.0.255.255
 network 172.16.53.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
router eigrp 100
 variance 2
 maximum-paths 4
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.53.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.53.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.53.2 255.255.255.255
exit
router eigrp 100
 network 10.53.0.0 0.0.255.255
 network 172.16.53.0 0.0.0.255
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
 ip address 10.53.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.53.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.53.3 255.255.255.255
exit
router eigrp 100
 network 10.53.0.0 0.0.255.255
 network 172.16.53.0 0.0.0.255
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
 ip address 10.53.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.53.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.53.4 255.255.255.255
exit
router eigrp 100
 network 10.53.0.0 0.0.255.255
 network 172.16.53.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 054

**k-values — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.54.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.54.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.54.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.54.1 255.255.255.255
exit
router eigrp 100
 network 10.54.0.0 0.0.255.255
 network 172.16.54.0 0.0.0.255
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
 ip address 10.54.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.54.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.54.2 255.255.255.255
exit
router eigrp 100
 network 10.54.0.0 0.0.255.255
 network 172.16.54.0 0.0.0.255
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
 ip address 10.54.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.54.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.54.3 255.255.255.255
exit
router eigrp 100
 network 10.54.0.0 0.0.255.255
 network 172.16.54.0 0.0.0.255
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
 ip address 10.54.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.54.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.54.4 255.255.255.255
exit
router eigrp 100
 network 10.54.0.0 0.0.255.255
 network 172.16.54.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 055

**k-values — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
router eigrp 100
 metric weights 0 1 1 1 0 0
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.55.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.55.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.55.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.55.1 255.255.255.255
exit
router eigrp 100
 network 10.55.0.0 0.0.255.255
 network 172.16.55.0 0.0.0.255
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
 ip address 10.55.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.55.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.55.2 255.255.255.255
exit
router eigrp 100
 network 10.55.0.0 0.0.255.255
 network 172.16.55.0 0.0.0.255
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
 ip address 10.55.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.55.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.55.3 255.255.255.255
exit
router eigrp 100
 network 10.55.0.0 0.0.255.255
 network 172.16.55.0 0.0.0.255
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
 ip address 10.55.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.55.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.55.4 255.255.255.255
exit
router eigrp 100
 network 10.55.0.0 0.0.255.255
 network 172.16.55.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 056

**authentication — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.56.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.56.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.56.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.56.1 255.255.255.255
exit
router eigrp 100
 network 10.56.0.0 0.0.255.255
 network 172.16.56.0 0.0.0.255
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

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.56.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.56.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.56.2 255.255.255.255
exit
router eigrp 100
 network 10.56.0.0 0.0.255.255
 network 172.16.56.0 0.0.0.255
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
 ip address 10.56.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.56.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.56.3 255.255.255.255
exit
router eigrp 100
 network 10.56.0.0 0.0.255.255
 network 172.16.56.0 0.0.0.255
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
 ip address 10.56.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.56.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.56.4 255.255.255.255
exit
router eigrp 100
 network 10.56.0.0 0.0.255.255
 network 172.16.56.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 057

**authentication — Troubleshooting**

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
 ip address 10.57.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.57.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.57.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.57.1 255.255.255.255
exit
router eigrp 100
 network 10.57.0.0 0.0.255.255
 network 172.16.57.0 0.0.0.255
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

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.57.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.57.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.57.2 255.255.255.255
exit
router eigrp 100
 network 10.57.0.0 0.0.255.255
 network 172.16.57.0 0.0.0.255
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
 ip address 10.57.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.57.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.57.3 255.255.255.255
exit
router eigrp 100
 network 10.57.0.0 0.0.255.255
 network 172.16.57.0 0.0.0.255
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
 ip address 10.57.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.57.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.57.4 255.255.255.255
exit
router eigrp 100
 network 10.57.0.0 0.0.255.255
 network 172.16.57.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 058

**named-mode — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.58.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.58.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.58.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.58.1 255.255.255.255
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.58.0.0 0.0.255.255
  network 172.16.58.0 0.0.0.255
 exit-address-family
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.58.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.58.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.58.2 255.255.255.255
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.58.0.0 0.0.255.255
  network 172.16.58.0 0.0.0.255
 exit-address-family
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.58.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.58.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.58.3 255.255.255.255
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.58.0.0 0.0.255.255
  network 172.16.58.0 0.0.0.255
 exit-address-family
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.58.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.58.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.58.4 255.255.255.255
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.58.0.0 0.0.255.255
  network 172.16.58.0 0.0.0.255
 exit-address-family
exit
end
~~~

## Lab 059

**named-mode — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  af-interface Gi0/0
   passive-interface
  exit-af-interface
 exit-address-family
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.59.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.59.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.59.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.59.1 255.255.255.255
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.59.0.0 0.0.255.255
  network 172.16.59.0 0.0.0.255
 exit-address-family
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.59.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.59.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.59.2 255.255.255.255
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.59.0.0 0.0.255.255
  network 172.16.59.0 0.0.0.255
 exit-address-family
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.59.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.59.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.59.3 255.255.255.255
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.59.0.0 0.0.255.255
  network 172.16.59.0 0.0.0.255
 exit-address-family
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.59.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.59.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.59.4 255.255.255.255
exit
router eigrp ACADEMY
 address-family ipv4 unicast autonomous-system 100
  network 10.59.0.0 0.0.255.255
  network 172.16.59.0 0.0.0.255
 exit-address-family
exit
end
~~~

## Lab 060

**summary — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.60.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.60.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.60.1 255.255.255.255
exit
router eigrp 100
 network 10.60.0.0 0.0.255.255
 network 172.16.60.0 0.0.0.255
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
 ip address 10.60.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.60.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.60.2 255.255.255.255
exit
router eigrp 100
 network 10.60.0.0 0.0.255.255
 network 172.16.60.0 0.0.0.255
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
 ip address 10.60.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.60.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.60.3 255.255.255.255
exit
router eigrp 100
 network 10.60.0.0 0.0.255.255
 network 172.16.60.0 0.0.0.255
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
 ip address 10.60.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.60.4 255.255.255.255
exit
router eigrp 100
 network 10.60.0.0 0.0.255.255
 network 172.16.60.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
interface Loopback10
 ip address 198.51.100.1 255.255.255.128
exit
interface Loopback11
 ip address 198.51.100.129 255.255.255.128
exit
router eigrp 100
 network 198.51.100.0 0.0.0.255
exit
interface Gi0/0
 ip summary-address eigrp 100 198.51.100.0 255.255.255.0
exit
end
~~~

## Lab 061

**summary — Troubleshooting**

Injected changes (diagnostic spoilers):

**R4:**
~~~cisco
interface Gi0/0
 no ip summary-address eigrp 100 198.51.100.0 255.255.255.0
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.61.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.61.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.61.1 255.255.255.255
exit
router eigrp 100
 network 10.61.0.0 0.0.255.255
 network 172.16.61.0 0.0.0.255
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
 ip address 10.61.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.61.2.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.61.2 255.255.255.255
exit
router eigrp 100
 network 10.61.0.0 0.0.255.255
 network 172.16.61.0 0.0.0.255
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
 ip address 10.61.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.61.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.61.3 255.255.255.255
exit
router eigrp 100
 network 10.61.0.0 0.0.255.255
 network 172.16.61.0 0.0.0.255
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
 ip address 10.61.3.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.61.4 255.255.255.255
exit
router eigrp 100
 network 10.61.0.0 0.0.255.255
 network 172.16.61.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
interface Loopback10
 ip address 198.51.100.1 255.255.255.128
exit
interface Loopback11
 ip address 198.51.100.129 255.255.255.128
exit
router eigrp 100
 network 198.51.100.0 0.0.0.255
exit
interface Gi0/0
 ip summary-address eigrp 100 198.51.100.0 255.255.255.0
exit
end
~~~

## Lab 062

**ipv6 — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.62.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.62.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.62.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.62.1 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router eigrp 100
 eigrp router-id 1.1.1.1
 no shutdown
exit
interface Loopback0
 ipv6 address 2001:db8:62:100::1/128
 ipv6 eigrp 100
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:62:1::1/64
 ipv6 eigrp 100
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:62:2::1/64
 ipv6 eigrp 100
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.62.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.62.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.62.2 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router eigrp 100
 eigrp router-id 2.2.2.2
 no shutdown
exit
interface Loopback0
 ipv6 address 2001:db8:62:100::2/128
 ipv6 eigrp 100
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:62:1::2/64
 ipv6 eigrp 100
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:62:3::1/64
 ipv6 eigrp 100
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.62.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.62.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.62.3 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router eigrp 100
 eigrp router-id 3.3.3.3
 no shutdown
exit
interface Loopback0
 ipv6 address 2001:db8:62:100::3/128
 ipv6 eigrp 100
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:62:2::2/64
 ipv6 eigrp 100
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:62:4::1/64
 ipv6 eigrp 100
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.62.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.62.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.62.4 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router eigrp 100
 eigrp router-id 4.4.4.4
 no shutdown
exit
interface Loopback0
 ipv6 address 2001:db8:62:100::4/128
 ipv6 eigrp 100
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:62:3::2/64
 ipv6 eigrp 100
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:62:4::2/64
 ipv6 eigrp 100
exit
end
~~~

## Lab 063

**ipv6 — Troubleshooting**

Injected changes (diagnostic spoilers):

**R2:**
~~~cisco
interface Gi0/0
 no ipv6 eigrp 100
exit
~~~

Restore the intended configuration below; remove incorrect commands explicitly or rebuild from a clean node. Pasting a reference does not automatically undo every incorrect command.

### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.63.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.63.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.63.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.63.1 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router eigrp 100
 eigrp router-id 1.1.1.1
 no shutdown
exit
interface Loopback0
 ipv6 address 2001:db8:63:100::1/128
 ipv6 eigrp 100
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:63:1::1/64
 ipv6 eigrp 100
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:63:2::1/64
 ipv6 eigrp 100
exit
end
~~~

### R2

~~~cisco
hostname R2
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.63.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.63.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.63.2 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router eigrp 100
 eigrp router-id 2.2.2.2
 no shutdown
exit
interface Loopback0
 ipv6 address 2001:db8:63:100::2/128
 ipv6 eigrp 100
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:63:1::2/64
 ipv6 eigrp 100
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:63:3::1/64
 ipv6 eigrp 100
exit
end
~~~

### R3

~~~cisco
hostname R3
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.63.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.63.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.63.3 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router eigrp 100
 eigrp router-id 3.3.3.3
 no shutdown
exit
interface Loopback0
 ipv6 address 2001:db8:63:100::3/128
 ipv6 eigrp 100
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:63:2::2/64
 ipv6 eigrp 100
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:63:4::1/64
 ipv6 eigrp 100
exit
end
~~~

### R4

~~~cisco
hostname R4
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.63.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.63.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.63.4 255.255.255.255
exit
ipv6 unicast-routing
ipv6 router eigrp 100
 eigrp router-id 4.4.4.4
 no shutdown
exit
interface Loopback0
 ipv6 address 2001:db8:63:100::4/128
 ipv6 eigrp 100
exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:63:3::2/64
 ipv6 eigrp 100
exit
interface GigabitEthernet0/1
 ipv6 address 2001:db8:63:4::2/64
 ipv6 eigrp 100
exit
end
~~~

## Lab 064

**successor-failover — Configuration**


### R1

~~~cisco
hostname R1
no ip domain-lookup
interface GigabitEthernet0/0
 ip address 10.64.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.64.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.64.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.64.1 255.255.255.255
exit
router eigrp 100
 network 10.64.0.0 0.0.255.255
 network 172.16.64.0 0.0.0.255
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
 ip address 10.64.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.64.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.64.2 255.255.255.255
exit
router eigrp 100
 network 10.64.0.0 0.0.255.255
 network 172.16.64.0 0.0.0.255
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
 ip address 10.64.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.64.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.64.3 255.255.255.255
exit
router eigrp 100
 network 10.64.0.0 0.0.255.255
 network 172.16.64.0 0.0.0.255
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
 ip address 10.64.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.64.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.64.4 255.255.255.255
exit
router eigrp 100
 network 10.64.0.0 0.0.255.255
 network 172.16.64.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~

## Lab 065

**successor-failover — Troubleshooting**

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
 ip address 10.65.1.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.65.2.1 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/2
 ip address 10.65.5.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.65.1 255.255.255.255
exit
router eigrp 100
 network 10.65.0.0 0.0.255.255
 network 172.16.65.0 0.0.0.255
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
 ip address 10.65.1.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.65.3.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.65.2 255.255.255.255
exit
router eigrp 100
 network 10.65.0.0 0.0.255.255
 network 172.16.65.0 0.0.0.255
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
 ip address 10.65.2.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.65.4.1 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.65.3 255.255.255.255
exit
router eigrp 100
 network 10.65.0.0 0.0.255.255
 network 172.16.65.0 0.0.0.255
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
 ip address 10.65.3.2 255.255.255.252
 no shutdown
exit
interface GigabitEthernet0/1
 ip address 10.65.4.2 255.255.255.252
 no shutdown
exit
interface Loopback0
 ip address 172.16.65.4 255.255.255.255
exit
router eigrp 100
 network 10.65.0.0 0.0.255.255
 network 172.16.65.0 0.0.0.255
 passive-interface Loopback0
 no auto-summary
exit
end
~~~
