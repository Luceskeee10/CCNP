# EVE-NG installation and import

1. Check image folders through SSH: `ls /opt/unetlab/addons/qemu`.
2. Every QEMU image must be directly inside its folder, named `virtioa.qcow2`.
3. Expected folder names: vios-router and viosl2-switch. For different names, regenerate using Python 3.9+:
   ```powershell
   python tools/eve_build.py --router-image vios-YOUR-VERSION --switch-image viosl2-YOUR-VERSION
   ```
4. Import the ZIP using the EVE-NG web file manager. The ZIP contains only UNL files; instructions are in the repository.
5. Open one lab. Check template/image and start nodes individually. Verify Startup-configs and boot flag; if the image does not load the startup configuration, use configs/VARIANT/DEVICE.txt via CLI: enable, configure terminal, paste, end, write memory.
6. For each VPCS host, paste the commands from configs/VPCS/PCx.txt.
7. Use the interface mapping; IOSv/IOSvL2 typically use Gi0/0 through Gi0/3, Gi1/0 and so on.
8. Stop nodes after use. Never modify a production network or connect these labs to a physical LAN for DHCP or routing experiments.

## Troubleshooting

- Node fails to start: verify image folder, filename, QEMU template and RAM; run `/opt/unetlab/wrappers/unl_wrapper -a fixpermissions`.
- CSR 17.x: use template csr1000vng, not csr1000v.
- CLI configuration fails: check show version, show ip interface brief and available commands using ?. Feature support varies by image.
- If results differ from expectations: record the exact version and command; adjust the configuration or image profile.

References: https://www.eve-ng.net/index.php/documentation/qemu-image-namings/ ; https://www.eve-ng.net/index.php/lab-library/ ; https://www.eve-ng.net/index.php/documentation/howtos/howto-add-cisco-vios-from-virl/
