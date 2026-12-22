"""Offline release checks for the 1974 register and R01 model."""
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
for path in [ROOT/"README.md",ROOT/"bom/README.md",ROOT/"cad/README.md",*list((ROOT/"docs").glob("*.md"))]:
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
print("Pinned source, register, links, FreeCAD archive, named STEP products and paired volumes passed.")
