# Validation and live acceptance

Run `python tools/academy_v2_validate.py` to verify manifests, UNL structure, interface links, template/image names, startup configuration encoding, ZIP contents and Markdown references. The validator does not parse Cisco CLI semantics or start Cisco software.

First verify one lab of each template on your local EVE-NG:
1. Import Layer2, OSPF and Automation ZIPs. Open one configuration lab of each separately.
2. Start nodes individually; verify show version, show interfaces and startup-config. Apply VPCS IPs manually.
3. Complete requirements, record outputs, save, then try troubleshooting variant.
4. Report exact lab ID, image version, failing command and show output in the progress tracker. Some startup overlays rely on IOS processing sequential configuration statements; verify actual operational state.
5. After correcting a fault, remove the incorrect command explicitly; pasting intended configuration alone may not remove it.

The project uses original exercises, not actual exam questions. No live test was performed in the authoring environment.
