# C02-OSPF-BGP - instructor reference

Restore default OSPF hello on R2 Gi0/1 (no ip ospf hello-interval). Reinstate next-hop-self on R3's iBGP neighbor. Re-add R4 network statement. R2 should learn default from R3. The default may mask a broken next-hop policy, so explicitly inspect the BGP next hop, not just ping.

## Configuration additions (after baseline)

### R1

```cisco
router ospf 1
 router-id 1.1.1.1
 network 10.202.1.0 0.0.0.3 area 0
 network 10.202.4.0 0.0.0.3 area 0
 network 172.16.202.1 0.0.0.0 area 0
 passive-interface Loopback0
 passive-interface Gi0/1
exit
router bgp 65000
 neighbor 172.16.202.3 remote-as 65000
 neighbor 172.16.202.3 update-source Loopback0
exit
```

### R2

```cisco
router ospf 1
 router-id 2.2.2.2
 network 10.202.1.0 0.0.0.3 area 0
 network 10.202.2.0 0.0.0.3 area 0
 network 172.16.202.2 0.0.0.0 area 0
 passive-interface Loopback0
exit
```

### R3

```cisco
router ospf 1
 router-id 3.3.3.3
 network 10.202.2.0 0.0.0.3 area 0
 network 172.16.202.3 0.0.0.0 area 0
 passive-interface Loopback0
exit
router bgp 65000
 neighbor 172.16.202.1 remote-as 65000
 neighbor 172.16.202.1 update-source Loopback0
 neighbor 172.16.202.1 next-hop-self
 neighbor 10.202.3.2 remote-as 65100
exit
router bgp 65000
 network 10.202.4.0 mask 255.255.255.252
exit
router ospf 1
 default-information originate always
exit
```

### R4

```cisco
router bgp 65100
 neighbor 10.202.3.1 remote-as 65000
 network 172.16.202.4 mask 255.255.255.255
exit
```

These are intended configurations, not observed live results. Confirm actual CLI and forwarding on your image.
