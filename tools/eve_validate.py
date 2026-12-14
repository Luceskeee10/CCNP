"""Offline structural verification of EVE-NG deliverables (not a live boot test)."""

import base64
import xml.etree.ElementTree as E
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "eve-ng"
count = 0
for p in root.rglob("*.unl"):
    r = E.parse(p).getroot()
    ns = r.findall("./topology/nodes/node")
    nets = {n.attrib["id"] for n in r.findall("./topology/networks/network")}
    cs = {
        c.attrib["id"]: base64.b64decode(c.text, validate=True).decode()
        for c in r.findall("./objects/configs/config")
    }
    assert len({n.attrib["id"] for n in ns}) == len(ns), p
    assert sum(n.attrib["type"] == "qemu" for n in ns) <= 7, p
    uses = {k: 0 for k in nets}
    for n in ns:
        ins = n.findall("interface")
        assert len({i.attrib["id"] for i in ins}) == len(ins), p
        for i in ins:
            uses[i.attrib["network_id"]] += 1
            if n.attrib["type"] == "qemu":
                assert int(i.attrib["id"]) < int(n.attrib["ethernet"]), p
        if n.attrib["type"] == "qemu":
            assert (
                n.attrib["id"] in cs
                and "hostname " + n.attrib["name"] in cs[n.attrib["id"]]
            ), p
            assert n.attrib["image"].startswith(n.attrib["template"] + "-"), p
    assert all(v == 2 for v in uses.values()), p
    count += 1
for track in ("ENCOR", "ENARSI"):
    p = root / f"Legacy-{track}.zip"
    expected = {
        file.relative_to(root).as_posix() for file in (root / track).rglob("*.unl")
    }
    with zipfile.ZipFile(p) as z:
        assert (
            expected
            and set(z.namelist()) == expected
            and len(z.namelist()) == len(expected)
        ), p
        assert z.testzip() is None
        for n in z.namelist():
            assert z.read(n) == (root / n).read_bytes()
        print(p.name, len(z.namelist()), "verified")
print(count, "UNLs validated offline")
