# EVE-NG installatie / import

1. Controleer de imagefolders via SSH: `ls /opt/unetlab/addons/qemu`.
2. Elke QEMU image moet direct in de map staan als `virtioa.qcow2`.
3. Verwachte namen: vios-router en viosl2-switch. Bij andere namen genereer opnieuw met Python 3.9+:
   ```powershell
   python tools/eve_build.py --router-image vios-JOUW-VERSIE --switch-image viosl2-JOUW-VERSIE
   ```
4. Importeer de ZIP vanuit de EVE-NG web file manager. De ZIP bevat alleen UNL's; de instructies staan in de repo.
5. Open één lab. Controleer template/image en start de nodes een voor een. Controleer Startup-configs/boot flag; als de image de startup-config niet laadt, gebruik configs/VARIANT/DEVICE.txt via CLI: enable, configure terminal, plak, end, write memory.
6. Voor iedere VPCS: plak de commando's uit configs/VPCS/PCx.txt.
7. Gebruik de poortmapping; IOSv/IOSvL2 gebruiken doorgaans Gi0/0 t/m Gi0/3 en Gi1/0 enz.
8. Stop nodes na gebruik. Verander nooit productie-netwerk of verbind de labs met een fysieke LAN voor DHCP- of routingproeven.

## Diagnose

- Node start niet: controleer imagefolder, bestandsnaam, QEMU template en RAM; voer `/opt/unetlab/wrappers/unl_wrapper -a fixpermissions` uit.
- CSR 17.x: template csr1000vng, niet csr1000v.
- CLI-config mislukt: controleer show version, show ip interface brief en de beschikbare commands met ?. Sommige features ontbreken per image.
- Bij een afwijkend resultaat: noteer welke exacte versie en het commando; pas de configuratie of het imageprofiel aan.

Bronnen: https://www.eve-ng.net/index.php/documentation/qemu-image-namings/ ; https://www.eve-ng.net/index.php/lab-library/ ; https://www.eve-ng.net/index.php/documentation/howtos/howto-add-cisco-vios-from-virl/
