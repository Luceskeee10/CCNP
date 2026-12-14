# ENCOR 15 · Model-driven management

[Cisco objectives](../../validation/SOURCES.md) · 4.6 / 6.1–6.3

Open **ENCOR-15-Troubleshooting**. The last maintenance window broke acceptance. Capture the first failing check. Isolate causes and retest after each individual change. Preserve unrelated services.

[Diagram](README.md) · [Port map and PC setup](IP-Addressing.md)

## Service order

On XE1 enable NETCONF/YANG and RESTCONF over HTTPS, local HTTP authentication and SSH-only VTY 0–4. Use academy.test and labadmin with privilege 15 and lab password LAB-ONLY-PASS.

## Acceptance tests

Complete RSA setup. Check show platform software yang-management process and show ip http server status. From a connected management host verify NETCONF hello on TCP 830 and HTTP 200 on GET /restconf/data/ietf-interfaces:interfaces with Accept application/yang-data+json.

Optional C8000V pair. Use the Python exercise in the setup guide to parse the response. A management client needs a route to XE1.
