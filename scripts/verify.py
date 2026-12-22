"""Offline release checks for the 1974 register and chassis studies."""
import json, re, zipfile, hashlib, subprocess, sys
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree
from extract import ROOT, PET, DIGEST

def run(*args):
    subprocess.run(args, cwd=ROOT, check=True)

assert hashlib.sha256(PET.read_bytes()).hexdigest()==DIGEST
run(sys.executable, "scripts/tracker.py", "--check")
run("node", "scripts/test-tracker.cjs")
for path in [ROOT/"README.md",ROOT/"bom/README.md",*list((ROOT/"cad").glob("*.md")),*list((ROOT/"docs").glob("*.md"))]:
    for link in re.findall(r"\]\(([^)]+)\)",path.read_text(encoding="utf-8")):
        if not link.startswith(("http:", "https:")):
            target=(path.parent/unquote(link.split("#")[0])).resolve()
            assert target.is_relative_to(ROOT) and target.exists(),(path,link)
parts=json.loads((ROOT/"cad/manifest.json").read_text())
step=(ROOT/"cad/center.step").read_text()
with zipfile.ZipFile(ROOT/"cad/center.FCStd") as z:
    assert z.testzip() is None
    doc=ElementTree.fromstring(z.read("Document.xml"))
    names={obj.get("name") for obj in doc.findall("./Objects/Object")}
    for a in parts:
        assert a["key"] in names and f"PRODUCT('{a['key']}  {a['name']}'" in step
        assert a["volume_mm3"]>0
    assert len(parts)==13 and len({a["row"] for a in parts})==10
    for a in parts:
        if a["key"].endswith("L"):
            mate=next(b for b in parts if b["key"]==a["key"][:-1]+"R")
            assert abs(a["volume_mm3"]-mate["volume_mm3"])<0.01
from math import dist
front=json.loads((ROOT/"cad/front-manifest.json").read_text())
checks=json.loads((ROOT/"cad/front-checks.json").read_text())
assert len(front)==16 and len({o["key"] for o in front})==16
assert len(checks)==9
for a in checks:
    assert abs(dist(a["start"],a["end"])-a["mm"])<1e-6
assert {a["key"]:a["mm"] for a in checks}==dict(A_L=895,A_R=895,B_L=473,B_R=473,
    Cross_h=726,Fender_a=1277,Lamps_b=776,Front_d=1074,Opening_c=1380)
with zipfile.ZipFile(ROOT/"cad/front.FCStd") as z:
    assert z.testzip() is None
    doc=ElementTree.fromstring(z.read("Document.xml"))
    names={obj.get("name") for obj in doc.findall("./Objects/Object")}
    for a in front:
        assert a["key"] in names and a["volume_mm3"]>0
        if a["key"].endswith("L"):
            mate=next(b for b in front if b["key"]==a["key"][:-1]+"R")
            assert abs(a["volume_mm3"]-mate["volume_mm3"])<.02
for path,assembly in [("front",front),("chassis",parts+front)]:
    body=(ROOT/"cad"/(path+".step")).read_text()
    for a in assembly:
        assert body.count(f"PRODUCT('{a['key']}  {a['name']}'")==1,(path,a["key"])
print("Source, index, links, both native documents, 29 STEP products, mirror pairs and 9 references passed.")
