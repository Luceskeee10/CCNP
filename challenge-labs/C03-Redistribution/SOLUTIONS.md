# C03-Redistribution - instructor reference

R4 Gi0/0: no ip ospf dead-interval. R2 restore redistribute ospf 1 metric 10000 100 255 1 1500 route-map OSPF-TO-EIGRP under EIGRP 100. Set tag 100 again under EIGRP-TO-OSPF permit 20. Check both directions; do not remove the deny sequences.

## Configuration additions (after baseline)

### R1

```cisco
router eigrp 100
 eigrp router-id 1.1.1.1
 network 10.203.1.0 0.0.0.3
 network 10.203.4.0 0.0.0.3
 network 172.16.203.1 0.0.0.0
 no auto-summary
 passive-interface Loopback0
 passive-interface Gi0/1
exit
```

### R2

```cisco
route-map EIGRP-TO-OSPF deny 10
 match tag 200
exit
route-map EIGRP-TO-OSPF permit 20
 set tag 100
exit
route-map OSPF-TO-EIGRP deny 10
 match tag 100
exit
route-map OSPF-TO-EIGRP permit 20
 set tag 200
exit
router eigrp 100
 eigrp router-id 2.2.2.2
 network 10.203.1.0 0.0.0.3
 network 172.16.203.2 0.0.0.0
 no auto-summary
 passive-interface Loopback0
 redistribute ospf 1 metric 10000 100 255 1 1500 route-map OSPF-TO-EIGRP
exit
router ospf 1
 router-id 2.2.2.2
 network 10.203.2.0 0.0.0.3 area 0
 passive-interface Loopback0
 redistribute eigrp 100 subnets route-map EIGRP-TO-OSPF
exit
```

### R3

```cisco
router ospf 1
 router-id 3.3.3.3
 network 10.203.2.0 0.0.0.3 area 0
 network 10.203.3.0 0.0.0.3 area 0
 network 172.16.203.3 0.0.0.0 area 0
 passive-interface Loopback0
exit
```

### R4

```cisco
router ospf 1
 router-id 4.4.4.4
 network 10.203.3.0 0.0.0.3 area 0
 network 172.16.203.4 0.0.0.0 area 0
 passive-interface Loopback0
exit
```

These are intended configurations, not observed live results. Confirm actual CLI and forwarding on your image.
