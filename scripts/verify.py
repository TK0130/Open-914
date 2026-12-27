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
run(sys.executable, "cad/catalog/verify.py")
run(sys.executable, "cad/master/verify.py")
wheel = ROOT / "cad/front-bearings"
profiles = json.loads((wheel / "profiles.json").read_text())
for name, row, count in [("Inner", "P228-06", 21), ("Outer", "P228-10", 14),
                         ("Seal38", "P228-13", 0), ("Seal40", "P228-13", 0)]:
    audit = json.loads((wheel / (name + ".json")).read_text())
    assert audit["catalog_row"] == row and audit["step_and_native_checked"]
    assert len(audit["parts"]) == count + 3
    step = (wheel / (name + ".step")).read_text()
    with zipfile.ZipFile(wheel / (name + ".FCStd")) as doc:
        assert doc.testzip() is None
        body = ElementTree.fromstring(doc.read("Document.xml"))
        keys = {o.get("name") for o in body.findall("./Objects/Object")}
    assert keys == {name + p["key"] for p in audit["parts"]}
    for part in audit["parts"]:
        assert part["volume_mm3"] > 0
        assert step.count(f"PRODUCT('{name} {part['key']}'") == 1
    if count:
        assert audit["roller_count"] == count
        assert sum(p["key"].startswith("Roller") for p in audit["parts"]) == count
        distances = audit["distances_mm"]
        assert max(distances["cone"], distances["cup"]) < 1e-5
        assert min(distances["cage"], distances["neighbor"]) > .02
        picks = profiles[name]["drawing_samples_z_r_error_mm"]
        assert len(picks) == 30 and max(p[-1] for p in picks) < .01
    else:
        assert audit["alternative"] and audit["dimensions_mm"]["nominal_contact"] == int(name[-2:])
print("Front wheel studies passed for two bearings and two alternative seal profiles.")
for path in [ROOT/"README.md",ROOT/"cad/catalog/README.md",ROOT/"cad/catalog/index.md",ROOT/"bom/README.md",ROOT/"bom/outstanding.md",ROOT/"cad/fenders/README.md",ROOT/"cad/discs/README.md",ROOT/"cad/master/README.md",ROOT/"cad/ga/README.md",ROOT/"cad/targa/README.md",ROOT/"cad/fitments/README.md",ROOT/"cad/windshield/README.md",ROOT/"cad/tail/README.md",ROOT/"cad/rockers/README.md",ROOT/"cad/axle/README.md",*list((ROOT/"cad").glob("*.md")),*list((ROOT/"docs").glob("*.md"))]:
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
    assert len(parts)==37 and len({a["row"] for a in parts})==17
    for a in parts:
        if a["key"].endswith("L"):
            mate=next(b for b in parts if b["key"]==a["key"][:-1]+"R")
            assert abs(a["volume_mm3"]-mate["volume_mm3"])<0.01
from math import dist
front=json.loads((ROOT/"cad/front-manifest.json").read_text())
checks=json.loads((ROOT/"cad/front-checks.json").read_text())
assert len(front)==18 and len({o["key"] for o in front})==18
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
rear=json.loads((ROOT/"cad/rear-manifest.json").read_text())
rc=json.loads((ROOT/"cad/rear-checks.json").read_text())
assert len(rear)==29 and len({a["key"] for a in rear+parts+front})==84
assert {a["key"]:a["mm"] for a in rc}==dict(Floor_q=778,Width_r=1359,Diagonal_s_L=1588,Diagonal_s_R=1588)
assert all(abs(dist(a["start"],a["end"])-a["mm"])<1e-6 for a in rc)
with zipfile.ZipFile(ROOT/"cad/rear.FCStd") as z:
    assert z.testzip() is None
    names={a.get("name") for a in ElementTree.fromstring(z.read("Document.xml")).findall("./Objects/Object")}
    for a in rear:
        assert a["key"] in names and a["volume_mm3"]>0
        if a["key"].endswith("L") and not a["key"].startswith("R10"):
            mate=next(b for b in rear if b["key"]==a["key"][:-1]+"R")
            assert abs(a["volume_mm3"]-mate["volume_mm3"])<.02
upper=json.loads((ROOT/"cad/upper-manifest.json").read_text())
uc=json.loads((ROOT/"cad/upper-checks.json").read_text())
all_parts=parts+front+rear+upper
assert len(upper)==27 and len({a["key"] for a in all_parts})==111
assert len(uc)==9 and {a["key"]:a["mm"] for a in uc}==dict(Screen_l=689,Roof_m=1171,Pillars_i=1503,
    Roof_f=638,Rear_p=243,Rear_o_L=1280,Rear_o_R=1280,Door_h_L=1039,Door_h_R=1039)
assert all(abs(dist(a["start"],a["end"])-a["mm"])<1e-6 for a in uc)
with zipfile.ZipFile(ROOT/"cad/upper.FCStd") as z:
    assert z.testzip() is None
    names={a.get("name") for a in ElementTree.fromstring(z.read("Document.xml")).findall("./Objects/Object")}
    for a in upper:
        assert a["key"] in names and a["volume_mm3"]>0
        if a["key"].endswith("L"):
            mate=next(b for b in upper if b["key"]==a["key"][:-1]+"R")
            assert abs(a["volume_mm3"]-mate["volume_mm3"])<.02
exterior=json.loads((ROOT/"cad/exterior-manifest.json").read_text())
roof=[a for a in exterior if a["key"].startswith(("E10","E11","E12","E13"))]
all_parts+=exterior
assert len(exterior)==20 and len(roof)==6 and len({a["key"] for a in all_parts})==131
def check_roof_group(tree,name):
    path=f"./ObjectData/Object[@name='{name}']/Properties/Property[@name='Group']/LinkList/Link"
    assert {a.get("value") for a in tree.findall(path)}=={a["key"] for a in roof}
with zipfile.ZipFile(ROOT/"cad/exterior.FCStd") as z:
    assert z.testzip() is None
    tree=ElementTree.fromstring(z.read("Document.xml"))
    names={a.get("name") for a in tree.findall("./Objects/Object")}
    check_roof_group(tree,"RemovableRoof")
    assert {"RemovableRoof","Wings","Doors","Lids"}<=names
    for a in exterior:
        assert a["key"] in names and a["volume_mm3"]>0
        if a["key"].endswith("L"):
            mate=next(b for b in exterior if b["key"]==a["key"][:-1]+"R")
            assert abs(a["volume_mm3"]-mate["volume_mm3"])<.02
trim=json.loads((ROOT/"cad/trim-manifest.json").read_text())
engine=[a for a in trim if int(a["key"][1:3])>=13]
all_parts+=trim
assert len(trim)==31 and len(engine)==14 and len({a["row"] for a in trim})==29
assert len({a["key"] for a in all_parts})==len(all_parts)==162
def check_trim(tree,suffix):
    for group,ids in [("Bumpers",range(1,11)),("Rockers",[11,12]),("EngineLid",[13,14,15,19,20,21]),("SideGrilles",[16,17,18])]:
        path=f"./ObjectData/Object[@name='{group+suffix}']/Properties/Property[@name='Group']/LinkList/Link"
        assert {a.get("value") for a in tree.findall(path)}=={a["key"] for a in trim if int(a["key"][1:3]) in ids}
with zipfile.ZipFile(ROOT/"cad/trim.FCStd") as z:
    assert z.testzip() is None
    tree=ElementTree.fromstring(z.read("Document.xml"))
    check_trim(tree,"")
    volumes={a["key"]:a["volume_mm3"] for a in trim}
    for key,volume in volumes.items():
        assert volume>0
        if key.endswith("L"):assert abs(volume-volumes[key[:-1]+"R"])<.02
glazing=json.loads((ROOT/"cad/glazing-manifest.json").read_text())
groups={"FixedGlass":range(1,10),"DoorGlass":[10,11,13,14,16,32],
        "Regulators":[*range(21,32),33,34],"Weatherstrips":[12,15,17,19,20,35,36,37,38,39,45],
        "Brightwork":[18,40,41,42,43,44]}
regulators=[a for a in glazing if int(a["key"][1:3]) in groups["Regulators"]]
assert len(glazing)==80 and len(regulators)==26
assert len({k for a in glazing for k in [a["row"],*a.get("also",[])]})==50
all_parts+=glazing
assert len({a["key"] for a in all_parts})==len(all_parts)==242
def check_glazing(tree,suffix):
    for name,nums in groups.items():
        path=f"./ObjectData/Object[@name='{name+suffix}']/Properties/Property[@name='Group']/LinkList/Link"
        assert {a.get("value") for a in tree.findall(path)}=={a["key"] for a in glazing if int(a["key"][1:3]) in nums}
with zipfile.ZipFile(ROOT/"cad/glazing.FCStd") as z:
    assert z.testzip() is None
    check_glazing(ElementTree.fromstring(z.read("Document.xml")),"")
    volumes={a["key"]:a["volume_mm3"] for a in glazing}
    for key,volume in volumes.items():
        assert volume>0
        if key.endswith("L"):assert abs(volume-volumes[key[:-1]+"R"])<.02
lighting=json.loads((ROOT/"cad/lighting-manifest.json").read_text())
assert len(lighting)==52 and len({a["row"] for a in lighting})==30
lamp_groups={"LampPods":range(1,6),"LampDrives":range(6,14),"FrontSignals":range(14,19),
             "RearLights":range(19,22),"DoorMirrors":range(22,27)}
all_parts+=lighting
assert len({a["key"] for a in all_parts})==len(all_parts)==294
service=[a for a in all_parts if a["key"][:3] in ("E07","F07") or
         (a["key"].startswith("L") and int(a["key"][1:3])<=13)]
assert len(service)==30
def check_lights(tree,suffix):
    for name,nums in lamp_groups.items():
        path=f"./ObjectData/Object[@name='{name+suffix}']/Properties/Property[@name='Group']/LinkList/Link"
        assert {a.get("value") for a in tree.findall(path)}=={a["key"] for a in lighting if int(a["key"][1:3]) in nums}
with zipfile.ZipFile(ROOT/"cad/lighting.FCStd") as z:
    assert z.testzip() is None
    check_lights(ElementTree.fromstring(z.read("Document.xml")),"")
    volumes={a["key"]:a["volume_mm3"] for a in lighting}
    for key,volume in volumes.items():
        assert volume>0
        if key.endswith("L") and key!="L26L":assert abs(volume-volumes[key[:-1]+"R"])<.02
    assert volumes["L26L"]!=volumes["L26R"]
# Reproduce the scale comparison without downloading the reference image.
from bisect import bisect_right
survey=json.loads((ROOT/"cad/rear-lens-survey.json").read_text())
for row in survey["rows"]:
    grid=row["x"]
    def inches(pixel):
        i=bisect_right(grid,pixel)-1
        assert 0<=i<len(grid)-1
        return i+(pixel-grid[i])/(grid[i+1]-grid[i])
    start,*points=map(inches,row["marks"])
    spans=[(start-value)*survey["assumed_grid_mm"] for value in points]
    assert len(spans)==4
    assert all(abs(mm-target)<tol for mm,target,tol in zip(spans,survey["model_offsets_mm"],[2,2,2,8]))
motion=json.loads((ROOT/"cad/lift-checks.json").read_text())
study=json.loads((ROOT/"cad/lighting-dimensions.json").read_text())["study"]
assert study["turn_break"]==survey["model_offsets_mm"][2]
assert study["tail_tangent_y"]+study["tail_bend_radius"]+12-study["tail_start"]==survey["model_offsets_mm"][3]
assert len(motion)==9 and abs(motion[0]["lid_deg"])<.0001 and abs(motion[-1]["lid_deg"]-study["lift_deg"])<.0001
assert all(a["lid_deg"]<b["lid_deg"] for a,b in zip(motion,motion[1:]))
for a in motion:
    a["motor"]=[study["crank_x"],study["crank_z"]]
    a["axle"]=[study["axle_x"],study["axle_z"]]
for i,j in [("motor","crank_end"),("crank_end","rod_end"),("rod_end","axle")]:
    lengths=[dist(a[i],a[j]) for a in motion]
    assert max(lengths)-min(lengths)<.00003
with zipfile.ZipFile(ROOT/"cad/chassis.FCStd") as z:
    assert z.testzip() is None
    doc=ElementTree.fromstring(z.read("Document.xml"))
    names={o.get("name") for o in doc.findall("./Objects/Object") if o.get("type")=="Part::Feature"}
    assert names=={a["key"] for a in all_parts}
    check_roof_group(doc,"RemovableRoofModule")
    check_trim(doc,"Module")
    check_glazing(doc,"Module")
    check_lights(doc,"Module")
for path,assembly in [("front",front),("rear",rear),("upper",upper),("exterior",exterior),("roof",roof),("trim",trim),("engine-lid",engine),("glazing",glazing),("regulators",regulators),("lighting",lighting),("headlights-closed",service),("headlights-raised",service),("chassis",all_parts)]:
    body=(ROOT/"cad"/(path+".step")).read_text()
    for a in assembly:
        assert body.count(f"PRODUCT('{a['key']}  {a['name']}'")==1,(path,a["key"])
print("Source, index, links, nine native documents, 294 STEP products, nine lift positions, mirror pairs and 22 front/rear/upper references passed.")
