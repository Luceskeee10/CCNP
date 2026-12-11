# Image Compatibility

- **IOSvL2:** suitable for traditional switching (STP, MST, trunks, EtherChannel). Feature support varies by release; check with `?` first.
- **IOSv / CSR1000v / C8000v:** suitable for many Layer 3 labs; performance and feature licensing vary.
- **IOL/IOU:** only use if you have legitimate access; interface layout and supported commands may differ.
- **Built-in Ethernet Switch:** not a full IOSvL2 replacement for STP/MST/LACP troubleshooting.
- **Wireless:** ordinary IOSv nodes cannot emulate RF or actual AP roaming; use the simulation/analysis worksheet with hardware or a suitable WLC lab environment.
- **SD-Access/SD-WAN:** ordinary IOSv topologies demonstrate at most the underlay, not a complete fabric. Use Cisco labs or sandboxes.
- **Ansible/REST:** the local Python example works without a Cisco image; SSH network automation requires reachable network devices.
