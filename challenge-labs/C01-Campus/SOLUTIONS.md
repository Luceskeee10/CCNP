# C01-Campus - instructor reference

SW1 Gi0/1 is shut: no shutdown. SW3 has priority 0 for VLAN10: restore default with spanning-tree vlan 10 priority 32768. SW3 Gi0/2 is in VLAN20: switchport access vlan 10. Verify both bundled links and host forwarding.

## Configuration additions (after baseline)

### SW1

```cisco
spanning-tree mode rapid-pvst
spanning-tree vlan 10 priority 4096
interface GigabitEthernet0/0
 channel-group 1 mode active
 no shutdown
exit
interface GigabitEthernet0/1
 channel-group 1 mode active
 no shutdown
exit
interface Port-channel1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 10,20
exit
```

### SW2

```cisco
spanning-tree mode rapid-pvst
spanning-tree vlan 20 priority 4096
interface GigabitEthernet0/0
 channel-group 1 mode active
 no shutdown
exit
interface GigabitEthernet0/1
 channel-group 1 mode active
 no shutdown
exit
interface Port-channel1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk allowed vlan 10,20
exit
```

### SW3

```cisco
spanning-tree mode rapid-pvst
```

These are intended configurations, not observed live results. Confirm actual CLI and forwarding on your image.
