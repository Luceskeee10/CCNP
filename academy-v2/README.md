# CCNP EVE-NG Academy 2.0

**230 new English practice exercises**, organized by technology. Use these as the primary practice track; the previous 111 chapter-based labs remain available for review. The older wireless chapters are optional enrichment rather than ENCOR v1.2 objectives.

## Start here

1. Open the [lab catalog](LAB-CATALOG.md), use the blueprint IDs and select a task.
2. Download the corresponding module ZIP below; import it using EVE-NG **Import lab** without extracting it.
3. Open the selected UNL, verify startup-configs, start nodes and apply the VPCS addressing shown in the task. Stop other labs.
4. Complete the task without looking at the module's SOLUTIONS.md. Record evidence and update [progress.csv](progress.csv).
5. Repeat with unfamiliar faults and the timed exam track.

| Module | Tasks | Import ZIP |
|---|---:|---|
| Layer 2 | 20 | [Layer2.zip](Layer2.zip) |
| OSPF | 25 | [OSPF.zip](OSPF.zip) |
| EIGRP | 20 | [EIGRP.zip](EIGRP.zip) |
| BGP | 25 | [BGP.zip](BGP.zip) |
| Redistribution | 15 | [Redistribution.zip](Redistribution.zip) |
| VPN | 20 | [VPN.zip](VPN.zip) |
| IP services | 15 | [IP-Services.zip](IP-Services.zip) |
| Security | 20 | [Security.zip](Security.zip) |
| Assurance | 15 | [Assurance.zip](Assurance.zip) |
| Automation | 15 | [Automation.zip](Automation.zip) |
| Exam simulation | 30 | [Exam-Simulation.zip](Exam-Simulation.zip) |
| Capstone | 10 | [Capstone.zip](Capstone.zip) |

Each exercise has a pre-wired UNL, IP plan, diagram, task, restrictions, acceptance criteria and separate instructor reference. **121** variants contain injected CLI changes; these include 30 timed replay variants with different addresses and 10 integrated capstone tasks. Replay variants deliberately reuse skills; they are not 30 entirely new fault mechanisms. Feature-dependent and guided scenarios are labeled; a supplied topology is not equivalent to an emulated feature.

## Image profile

- IOSv: `vios-router`
- IOSvL2: `viosl2-switch`
- IOS-XE: `c8000v-17.06.03` (specific programmable labs)
- VPCS: built-in; apply IP commands manually
- CSR1000v 17.03.05 is an optional IOS-XE substitute using the csr1000vng template; verify interface naming and CLI.

Regenerate with `python tools/academy_v2.py --router-image vios-router --switch-image viosl2-switch --xe-image c8000v-17.06.03`. All labs have at most four network devices; some guided tasks require an external Linux client or Cisco sandbox. Never connect to production networks. Credentials in examples are lab-only and intentionally public; replace before use outside the isolated exercise.

## Blueprint and quality

- [Coverage and remaining gaps](BLUEPRINT.md)
- [Additional guided exercises](SUPPLEMENT.md)
- [Validation guide](VALIDATION.md)
- [Legacy chapter track](../eve-ng/LAB-CATALOG.md)

These original tasks are not Cisco exam questions. No live EVE-NG boot or packet-forwarding tests have been performed; structural validation confirms file integrity only. Commands may need adjustments for your installed IOS versions. Do not treat this project as a complete guarantee of exam readiness.
