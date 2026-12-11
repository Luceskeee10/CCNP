"""Validate the generated files offline; never claims device runtime validity."""
from pathlib import Path
import base64, json, re, zipfile, xml.etree.ElementTree as X
from collections import Counter
root=Path(__file__).resolve().parents[1]/'academy-v2'
m=json.loads((root/'manifest.json').read_text())
assert len(m)==230 and len({x['id'] for x in m})==230
paths={x['path'] for x in m}
assert paths=={str(p.relative_to(root)) for p in root.rglob('*.unl')}
for item in m:
    p=root/item['path'];r=X.parse(p).getroot();nodes=r.findall('./topology/nodes/node')
    nets={n.attrib['id']:0 for n in r.findall('./topology/networks/network')}
    cs={c.attrib['id']:base64.b64decode(c.text,validate=True).decode() for c in r.findall('./objects/configs/config')}
    assert len({n.attrib['id'] for n in nodes})==len(nodes)
    assert sum(n.attrib['type']=='qemu' for n in nodes)<=7
    for n in nodes:
        ints=n.findall('interface');assert len({i.attrib['id'] for i in ints})==len(ints)
        for i in ints:
            nets[i.attrib['network_id']]+=1
            if n.attrib['type']=='qemu':assert int(i.attrib['id'])<int(n.attrib['ethernet'])
        if n.attrib['type']=='qemu':
            assert n.attrib['image'].startswith(n.attrib['template']+'-')
            assert cs[n.attrib['id']].startswith('hostname '+n.attrib['name']+'\n')
    assert all(v==2 for v in nets.values()),p
    doc=p.with_suffix('.md');assert doc.exists()
    assert str(item['id']).zfill(3) in doc.read_text()
    assert f"## Lab {item['id']:03d}" in (p.parent/'SOLUTIONS.md').read_text()
seen=set()
for z in root.glob('*.zip'):
    with zipfile.ZipFile(z) as f:
        assert f.testzip() is None
        for path in f.namelist():
            assert f.read(path)==(root/path).read_bytes();seen.add(path)
assert seen==paths
for p in root.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        if '://' not in link and not link.startswith('#'):assert (p.parent/link.split('#')[0]).exists(),(p,link)
print('230 labs, all ZIPs, local links and embedded config structures validated offline')
print(Counter(x['mode'] for x in m))
