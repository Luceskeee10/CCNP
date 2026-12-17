# C04-Assurance-ACL - instructor reference

R1 re-enable ip sla schedule 7 life forever start-time now. On R4 remove outbound binding (no ip access-group SERVICE-PROTECT out), restore inbound binding. In named ACL reinsert sequence 10 permit icmp host 172.16.204.1 host 172.16.204.4 echo. Keep deny sequence and final permit. Verify counters and track transitions.

## Configuration additions (after baseline)

### R1

```cisco
router ospf 1
 router-id 1.1.1.1
 network 10.204.1.0 0.0.0.3 area 0
 network 10.204.4.0 0.0.0.3 area 0
 network 172.16.204.1 0.0.0.0 area 0
 passive-interface Loopback0
 passive-interface Gi0/1
exit
ip sla 7
 icmp-echo 172.16.204.4 source-interface Loopback0
 frequency 10
exit
ip sla schedule 7 life forever start-time now
track 7 ip sla 7 reachability
```

### R2

```cisco
router ospf 1
 router-id 2.2.2.2
 network 10.204.1.0 0.0.0.3 area 0
 network 10.204.2.0 0.0.0.3 area 0
 network 172.16.204.2 0.0.0.0 area 0
 passive-interface Loopback0
exit
```

### R3

```cisco
router ospf 1
 router-id 3.3.3.3
 network 10.204.2.0 0.0.0.3 area 0
 network 10.204.3.0 0.0.0.3 area 0
 network 172.16.204.3 0.0.0.0 area 0
 passive-interface Loopback0
exit
```

### R4

```cisco
router ospf 1
 router-id 4.4.4.4
 network 10.204.3.0 0.0.0.3 area 0
 network 172.16.204.4 0.0.0.0 area 0
 passive-interface Loopback0
exit
ip access-list extended SERVICE-PROTECT
 permit icmp host 172.16.204.1 host 172.16.204.4 echo
 deny ip 10.204.4.0 0.0.0.3 host 172.16.204.4
 permit ip any any
exit
interface Gi0/0
 ip access-group SERVICE-PROTECT in
exit
```

These are intended configurations, not observed live results. Confirm actual CLI and forwarding on your image.
