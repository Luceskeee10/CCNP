"""Offline checks only. Run from repository root without -O."""

import base64
import re
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
ids = set()
for track, count in [("ENCOR", 22), ("ENARSI", 12)]:
    path = Path(track)
    seen = set()
    configs = 0
    for p in path.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", p.read_text()):
            assert (p.parent / link).is_file(), (p, link)
    with zipfile.ZipFile("eve-ng/CCNP-" + track + "-EVE.zip") as archive:
        assert archive.testzip() is None
        for file in archive.namelist():
            root = ET.fromstring(archive.read(file))
            name = root.get("name")
            assert file == f"Practice-{track}/{name}.unl"
            prefix, num, mode = name.split("-", 2)
            d = path / ("Chapter-" + num)
            assert name in (d / (mode + ".md")).read_text()
            ET.parse(d / "Topology.svg")
            assert prefix == track and name not in seen
            seen.add(name)
            counts = Counter()
            for item in [root, *root.findall(".//node[@uuid]")]:
                key = item.get("uuid") or item.get("id")
                assert key and key not in ids
                ids.add(key)
            for n in root.findall(".//node"):
                ports = set()
                for interface in n.findall("interface"):
                    i = int(interface.get("id"))
                    assert i not in ports
                    ports.add(i)
                    expected = {"vpcs": "eth0", "c8000v": f"Gi{i + 1}"}.get(
                        n.get("template"), f"Gi0/{i}"
                    )
                    assert interface.get("name") == expected
                    counts[interface.get("network_id")] += 1
                if n.get("type") == "vpcs":
                    continue
                assert max(ports) < int(n.get("ethernet")) and n.get("config") == "1"
                payload = root.find(".//config[@id='{}']".format(n.get("id")))
                s = base64.b64decode(payload.text, validate=True).decode()
                assert s.startswith("hostname " + n.get("name") + "\n") and s.endswith(
                    "end\n"
                )
                configs += 1
            assert counts == Counter(
                {e.get("id"): 2 for e in root.findall(".//network")}
            )
    for i in range(1, count + 1):
        for mode in ("Configuration", "Troubleshooting"):
            assert f"{track}-{i:02}-{mode}" in seen
    assert len(seen) == 2 * count + 1
    print(track, len(seen), "UNLs,", configs, "embedded Cisco configs checked")
