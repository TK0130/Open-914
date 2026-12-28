"""Check shipped native, STEP and browser assets without a CAD installation."""
import base64
from collections import Counter
import math
import csv
import json
from pathlib import Path
import re
import struct
from xml.etree import ElementTree
import zipfile
import zlib

here = Path(__file__).resolve().parent
root = here.parents[1]
discs = here.parent / "discs"


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def features(path):
    with zipfile.ZipFile(path) as doc:
        assert doc.testzip() is None
        objects = ElementTree.fromstring(doc.read("Document.xml")).findall("./Objects/Object")
        return {o.get("name"): o.get("type") for o in objects
                if o.get("type") in ("Part::Feature", "Mesh::Feature")}


report = read(discs / "checks.json")
for key, row, diameter, height in [
    ("FrontDisc", "P254-18", 281, 92.2), ("RearDisc", "P258-06", 282, 72.5),
    ("RearAlt", "P258-06", 282, 79.5), ("Retainer", "P258-07", 11.24, 12)
]:
    part = report["parts"][key]
    assert (part["row"], part["diameter_mm"], part["height_mm"]) == (row, diameter, height)
    assert part["volume_mm3"] > 0
    assert features(discs / (key + ".FCStd")) == {key: "Part::Feature"}
    assert f"PRODUCT('{key}  {part['number']}'" in (discs / (key + ".step")).read_text()
tests = report["common_volume_mm3"]
assert len(tests) == 51 and all(0 <= v < .001 for v in tests.values())

wings = here.parent / "fenders"
front = features(wings / "FrontSet.FCStd")
assert len(front) == 21
bumper = features(wings / "Bumper.FCStd")
assert set(bumper) == {"B01","B02","B03L","B03R","B04L","B04R","B09"} <= set(front)
for name, members in [("Bumper", bumper), ("FrontSet", front)]:
    step = (wings / (name + ".step")).read_bytes()
    for key in members:
        assert step.count(("PRODUCT('" + key + "  ").encode()) == 1
profile = read(wings / "proportions.json")
assert 68 < profile["x_setback_at_y727_z233_mm"] < 75
assert 75 < profile["rubber_height"]["model_mm"] < 79
assert 150 < profile["face_height"]["model_mm"] < 154
intersections = read(wings / "interference.json")
assert len(intersections) == 74 and max(intersections.values()) < .01
curves = read(wings / "curves.json")
assert len(curves) == 6
for side in "LR":
    key = "E01" + side
    assert features(wings / ("Fender" + side + ".FCStd")) == {key: "Part::Feature"}
    assert "Brow" + side in front
    for label in ("Fender" + side, "FrontSet", "Open914"):
        audit = curves[label + "-" + key]
        assert audit["volume_delta_mm3"] < .1 and audit["centroid_delta_mm"] < .001
        assert audit["max_pole_delta_mm"] < .001 and audit["max_edge_sample_delta_mm"] < .001
        assert audit["max_knot_delta"] < 1e-8 and audit["max_bounds_delta_mm"] < .001
with (wings / "stations.csv").open() as stream:
    stations = {int(r["X_mm"]): r for r in csv.DictReader(stream)}
assert len(stations) == 18
signal = stations[-1147]
assert float(signal["new_lens_max_Z_mm"]) > float(signal["new_fender_max_Z_mm"]) > float(signal["hood_max_Z_mm"])
assert 50 < float(signal["new_fender_minus_hood_mm"]) < 53
assert 30 < float(stations[-510]["new_fender_minus_hood_mm"]) < 34
assert abs(float(stations[-145]["new_fender_minus_hood_mm"])) < 5

import gzip
parts = read(here / "parts.json")
active = [o["key"] for o in parts if o["base"]]
assert len(parts) == len({o["key"] for o in parts}) == len({o["native"] for o in parts}) == 1422
assert set(front) <= set(active)

# A category belongs to a physical occurrence and must point to its evidence.
categories = read(here / "categories.json")
assert set(categories) == {"Tested CAD", "Human reviewed CAD", "Reverse engineered CAD",
                           "3D Scanned CAD", "image reference CAD", "Crude placeholder"}
assigned = {}
for label, records in categories.items():
    for rec in records:
        path = (root / rec["evidence"]).resolve()
        assert rec["evidence"] and root in path.parents and path.exists()
        for key in rec["keys"]:
            assert key not in assigned
            assigned[key] = (label, rec["evidence"])
assert assigned.keys() <= {r["key"] for r in parts}
for row in parts:
    assert (row["category"], row["evidence"]) == assigned.get(row["key"], ("Crude placeholder", ""))

roof = here.parent / "targa"
members = read(roof / "members.json")
assert set(members) == {"E10", "E11", "E12L", "E12R", "E13L", "E13R", "E14L", "E14R", "G39"} <= set(active)
assert features(roof / "Targa.FCStd") == {key:"Part::Feature" for key in members}
step = (roof / "Targa.step").read_bytes()
for key, (row, label, color, offset) in members.items():
    entry = next(o for o in parts if o["key"] == key)
    assert [entry[k] for k in ("row", "name", "color", "offset")] == [row, label, color, offset]
    assert entry["category"] == "image reference CAD"
    assert step.count(("PRODUCT('" + key + "  ").encode()) == 1
roof_fit = read(roof / "interference.json")
assert len(roof_fit) == 33 and all(0 <= v < .01 for v in roof_fit.values())
gaps = read(roof / "clearances.json")
for side in "LR":
    assert 0 < gaps[f"E13{side} G11{side}"] < .3
    assert 0 < gaps[f"E14{side} G39"] < .1
assert 0 < gaps["G39 G43"] < .5
profile = read(roof / "dimensions.json")
assert abs(profile["new"]["signed_difference_px"]) < abs(profile["old"]["signed_difference_px"])
heights = [s["crest_z"] for s in profile["new"]["sections_mm"]]
assert 11 < max(heights)-heights[0] < 13 and 24 < max(heights)-heights[-1] < 26
mass = read(roof / "mass.json")
surfaces = read(roof / "surfaces.json")
assert set(mass) == set(surfaces) == {s+"-"+k for s in ("Targa","Open914") for k in ("E10","E11","E14L","E14R","G39")}
for tag, row in mass.items():
    assert row["max_knot_delta"] < 1e-8 and row["centroid_delta_mm"] < .001
    assert max(row[k] for k in ("max_pole_delta_mm", "max_bounds_delta_mm", "max_edge_sample_delta_mm")) < .001
    assert row["mass_check_passed"] == (row["volume_delta_mm3"] < .1)
    if not row["mass_check_passed"]:
        print(f"STEP mass check flagged {tag}: {row['volume_delta_mm3']:.4f} mm3. See targa/surfaces.json.")
        assert tag.endswith("-E10") and row["volume_delta_mm3"] / row["brep_mm3"] < 1e-6
    surf = surfaces[tag]
    assert surf["faces"] >= 16 and surf["samples"] >= 1000
    assert surf["max_surface_distance_mm"] < .001 and surf["area_weighted_distance_mm3"] < .1

rear = here.parent / "rear"
rear_keys = {"E02L","E02R","E08","E09","B06"}
assert rear_keys <= set(active)
for name, keys in [("QuarterL", {"E02L"}), ("QuarterR", {"E02R"}), ("Deck", {"E08","E09"}),
                   ("RearPad", {"B06"}), ("RearSet", rear_keys)]:
    assert features(rear / (name + ".FCStd")) == {k:"Part::Feature" for k in keys}
    step = (rear / (name + ".step")).read_bytes()
    for key in keys:
        assert step.count(("PRODUCT('" + key + "  ").encode()) == 1
rear_fit = read(rear / "interference.json")
assert len(rear_fit) == 60 and max(rear_fit.values()) < .01
profile = read(rear / "profiles.json")
assert profile["after"]["independent"]["mean_px"] < profile["before"]["independent"]["mean_px"]
sections = profile["after"]["sections_mm"]
assert len(sections) == 9 and all(3.7 < r["projected_gap"] < 4.3 for r in sections)
assert sections[-1]["lid_width"] - sections[0]["lid_width"] > 100
assert sections[0]["crest_z"] - sections[-1]["crest_z"] > 30
checks = read(rear / "curves.json")
supports = read(rear / "surfaces.json")
assert len(checks) == 15 and len(supports) == 6
for key, label in [("E02L","QuarterL"),("E02R","QuarterR"),("E08","Deck"),("E09","Deck"),("B06","RearPad")]:
    for source in (label, "RearSet", "Open914"):
        tag = source + "-" + key
        row = checks[tag]
        assert row["max_knot_delta"] < 1e-8 and row["centroid_delta_mm"] < .001
        assert max(row[k] for k in ("max_pole_delta_mm", "max_bounds_delta_mm", "max_edge_sample_delta_mm")) < .001
        assert row["mass_check_passed"] == (row["volume_delta_mm3"] < .1)
        if not row["mass_check_passed"]:
            print(f"STEP mass check flagged {tag}: {row['volume_delta_mm3']:.4f} mm3. See rear/surfaces.json.")
            assert tag in supports and row["volume_delta_mm3"] / row["brep_mm3"] < 1e-6
        if key in ("E09","B06"):
            surf = supports[tag]
            assert surf["faces"] >= 100 and surf["samples"] > 7000
            assert surf["max_surface_distance_mm"] < .001 and surf["area_weighted_distance_mm3"] < .1
assert len(active) == 1389 and sum(o["scan"] for o in parts) == 2
assert features(here / "Open914.FCStd") == {
    o["native"]: "Mesh::Feature" if o["scan"] else "Part::Feature" for o in parts}
products = re.findall(rb" = PRODUCT\(\s*'([^']*)'", gzip.decompress((here / "Open914.step.gz").read_bytes()))
assert products[0] == b"Open914"
assert [p.split(b"  ")[0].decode() for p in products[1:]] == active

tail = here.parent / "tail"
groups = read(tail / "groups.json")
progress = read(root / "bom/progress.json")
ga_folder=here.parent/"ga"
ga=read(ga_folder/"parts.json")
ga_checks=read(ga_folder/"checks.json")
assert len(ga)==365 and set(ga)==set(ga_checks)=={r["key"] for r in parts if r["evidence"]=="cad/ga/README.md"}
assert features(ga_folder/"GA20.FCStd")=={k:"Part::Feature" for k in ga}
products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/"GA20.step").read_bytes())
assert products==[b"GA20"]+[(k+"  "+v[0]).encode() for k,v in ga.items()]
assert len({v[1] for v in ga.values()})==94
for k,record in ga.items():
    entry=next(o for o in parts if o["key"]==k)
    assert entry["base"] and entry["category"]=="image reference CAD"
    assert [entry[a] for a in ("name","row","color","offset","group")]==record
    assert progress[record[1]]["path"]=="cad/ga/GA20.step" and k in progress[record[1]]["note"]
    q=ga_checks[k]
    assert q["closed"] and q["mesh_area_delta"]<.002 and q["volume_mm3"]>0
pair_products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/"ValvePair.step").read_bytes())
pair_members=[(k+"  "+v[0]).encode() for k,v in ga.items() if k.endswith("AR") and v[-1]=="GA valve gear"]
assert len(pair_members)==14 and pair_products==[b"ValvePair"]+pair_members
valve_dims=read(ga_folder/"valve-dimensions.json")
assert len(valve_dims)==8 and len(ElementTree.parse(ga_folder/"valves.svg").findall(".//{*}title"))==30
for tag,v in valve_dims.items():
    assert (v["head"],v["stem"],v["guide_length"])==((42,8,58) if tag.startswith("I") else (36,9,55))
    assert v["length"]==117 and abs(v["spring_od"]-34.06)<.01 and abs(v["spring_height"]-39.6)<.01
    assert 0<v["guide_gap"]<.05 and 0<v["cone_gap"]<.12 and 0<v["groove_gap"]<.07
    assert 0<v["keeper_taper_gap"]<.08 and v["split_gap"]==.1
    for k in ("Valve","Guide","Insert","Spring","Retainer","Lock1","Lock2"):
        assert ga["GA"+k+tag][-1]=="GA valve gear"
drive_products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/"ValveDrive.step").read_bytes())
drive_members=[(k+"  "+v[0]).encode() for k,v in ga.items() if v[-1] in ("GA camshaft","GA pushrods","GA rockers")]
assert len(drive_members)==126 and drive_products==[b"ValveDrive"]+drive_members
rocker_dims=read(ga_folder/"rocker-dimensions.json")
assert set(rocker_dims)=={kind+letter+side for kind in "IE" for letter in "AB" for side in "LR"}
for tag,v in rocker_dims.items():
    assert (v["centres"],v["tube_length"],v["shaft_od"],v["follower_od"])==(260,208,19.96,23.97)
    assert max(v["axis_error"],v["lower_error"],v["upper_error"])<.00001
    assert v["lash"]==(.15 if tag[0]=="I" else .2) and v["cam_gap"]==.15 and v["rocker_gap"]==.055
oil_groups=['GA oil pump','GA oil filter','GA oil pressure','GA strainer','GA temperature sender']
oil_products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/"Lubrication.step").read_bytes())
oil_members=[(k+"  "+v[0]).encode() for k,v in ga.items() if v[-1] in oil_groups]
assert len(oil_members)==71 and oil_products==[b"Lubrication"]+oil_members
oil=read(ga_folder/"oil-dimensions.json")
od=oil["dimensions"]
assert [od[k] for k in ("filter_od","filter_height","filter_seal_id","screen_bore","gear_face","center_distance")]==[93.2,96,62,28.2,24,25]
assert [od[k] for k in ("idler_pin","idler_bore","idler_radial_gap","piston_od","piston_height")]==[13.97,14.0208,.0254,16,24]
assert od["terminal_to_guard"]>0 and od["drive_to_cam"]>0
assert [r["deg"] for r in oil["gear_samples"]]==list(range(0,41,2))
assert all(r["overlap_mm3"]==0 and r["separation"]>0 for r in oil["gear_samples"])
assert len(ElementTree.parse(ga_folder/"pump.svg").findall(".//{*}title"))==9
cooler=read(ga_folder/"cooler.json")
assert len(cooler)==24 and not set(cooler).intersection(active)
assert features(ga_folder/"Cooler.FCStd")=={k:"Part::Feature" for k in cooler}
cooler_products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/"Cooler.step").read_bytes())
assert cooler_products==[b"Cooler"]+[(k+"  "+v[0]).encode() for k,v in cooler.items()]
assert max(read(ga_folder/"cooler-fit.json").values())<.001
trial=read(ga_folder/"cooler-space.json")
assert set(trial["core_intersections_mm3"])=={"C05","R01"} and min(r["gap"] for r in trial["sections"])<trial["envelope"][0]
bench_script=(root/"viewer/cooler.js").read_text(encoding="utf8").splitlines()
bench=json.loads(bench_script[0].removeprefix("catalog.push(...").removesuffix(");"))
bench_chunks=json.loads(bench_script[1].removeprefix("chunks.push(...").removesuffix(");"))
assert len(bench)==len(bench_chunks)==len(cooler) and [o["key"] for o in bench]==list(cooler)
for entry,payload in zip(bench,bench_chunks):
    k=entry["key"]
    assert not entry["base"] and entry["category"]=="image reference CAD"
    assert [entry[n] for n in ("name","row","color")]==cooler[k][:3]
    assert progress[entry["row"]]["path"]=="cad/ga/Cooler.step" and k in progress[entry["row"]]["note"]
    assert len(zlib.decompress(base64.b64decode(payload,validate=True)))==entry["count"]*6+entry["faces"]*(12 if entry["wide"] else 6)
air=read(ga_folder/"cooling.json")
assert len(air)==56 and not set(air).intersection(set(active)|set(cooler))
assert features(ga_folder/"Cooling.FCStd")=={k:"Part::Feature" for k in air}
air_products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/"Cooling.step").read_bytes())
assert air_products==[b"Cooling"]+[(k+"  "+v[0]).encode() for k,v in air.items()]
air_pairs=read(ga_folder/"cooling-fit.json")
assert len(air_pairs)==137 and all(0<=v<.001 for v in air_pairs.values())
space=read(ga_folder/"cooling-space.json")
assert space["active_master"]==len(active) and space["cooling"]==len(air)
assert {k.split()[1] for k in space["intersections_mm3"]}=={"C03","C05","C12","R01"}
assert len(space["sections"])==7
for probe in space["sections"]:
    assert abs(probe["gap_mm"]-(probe["forward_x"]-probe["wall_aft_x"]))<.0002
    if abs(probe["y"])==110:assert abs(probe["gap_mm"]+68)<.001
exchange=read(ga_folder/"cooling-exchange.json")
assert set(exchange)=={"Cooling-"+k for k in ("GATinL","GATinR","GAAirOutlet","GAFanPulley")}
for comparison in exchange.values():
    assert comparison["adaptive_delta_mm3"]<.1 and comparison["centroid_delta_mm"]<.001
    assert comparison["boundary_mm"]<.001
js=(root/"viewer/cooling.js").read_text(encoding="utf8").splitlines()
air_rows=json.loads(js[0].removeprefix("catalog.push(...").removesuffix(");"))
payloads=json.loads(js[1].removeprefix("chunks.push(...").removesuffix(");"))
assert len(air_rows)==len(payloads)==len(air) and [o["key"] for o in air_rows]==list(air)
assert len({o["row"] for o in air_rows})==30
for entry,payload in zip(air_rows,payloads):
    k=entry["key"]
    assert not entry["base"] and entry["category"]=="image reference CAD"
    assert [entry[n] for n in ("name","row","color","offset","group")]==air[k]
    assert bool(entry["number"])==(entry["row"] not in ("P104-09","P104-47"))
    assert progress[entry["row"]]["path"]=="cad/ga/Cooling.step" and k in progress[entry["row"]]["note"]
    stream=zlib.decompress(base64.b64decode(payload,validate=True))
    n=entry["count"]
    assert len(stream)==n*6+entry["faces"]*(12 if entry["wide"] else 6)
    assert max(memoryview(stream)[n*6:].cast("I" if entry["wide"] else "H"))<n
carrier=read(ga_folder/"carrier.json")
assert len(carrier)==38 and not set(carrier).intersection(set(active)|set(cooler)|set(air))
assert features(ga_folder/"Carrier.FCStd")=={k:"Part::Feature" for k in carrier}
carrier_products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/"Carrier.step").read_bytes())
assert carrier_products==[b"Carrier"]+[(k+"  "+v[0]).encode() for k,v in carrier.items()]
carrier_pairs=read(ga_folder/"carrier-fit.json")
assert len(carrier_pairs)==84 and all(0<=v<.001 for v in carrier_pairs.values())
fit=read(ga_folder/"carrier-space.json")
assert fit["master_count"]==len(active) and fit["moving_count"]==457
assert len(fit["samples"])==4 and len(fit["probes"])==7
assert fit["trial_shift_x"]==123 and fit["output_axis_x"]==[1940,2063]
for sample in fit["samples"]:
    assert sample["plate_x"]-sample["case_x"]==sample["offset"]==fit["trial_shift_x"]
for p in fit["probes"]:
    assert abs(p["shifted_gap"]-p["revised_gap"]-fit["trial_shift_x"])<.001
    assert p["shifted_gap"]>0
assert not fit["body"]["intersections_mm3"]
assert "MountWall GAFanWheel" in fit["current"]["intersections_mm3"]
assert "MountBar GAFilterCan" in fit["seat_trial"]["intersections_mm3"]
assert "TailCase R05" in fit["trial_vehicle"]["intersections_mm3"]
assert len(ElementTree.parse(ga_folder/"carrier.svg").findall(".//{*}title"))==20
js=(root/"viewer/carrier.js").read_text(encoding="utf8").splitlines()
rows=json.loads(js[0].removeprefix("catalog.push(...").removesuffix(");"))
payloads=json.loads(js[1].removeprefix("chunks.push(...").removesuffix(");"))
travel=json.loads(js[2].removeprefix("const carrierTravel=").removesuffix(";"))
assert travel["dx"]==fit["trial_shift_x"] and travel["gap"]==next(p["revised_gap"] for p in fit["probes"] if p["y"]==110)
assert len(rows)==len(payloads)==len(carrier) and [o["key"] for o in rows]==list(carrier)
assert len({o["row"] for o in rows})==18
for entry,payload in zip(rows,payloads):
    k=entry["key"]
    assert not entry["base"] and entry["category"]=="image reference CAD"
    assert [entry[n] for n in ("name","row","color","offset","group")]==carrier[k]
    record=progress[entry["row"]]
    assert k in record["note"] and "cad/ga/Carrier.step" in (record["path"]+record["note"])
    stream=zlib.decompress(base64.b64decode(payload,validate=True))
    n=entry["count"]
    assert len(stream)==n*6+entry["faces"]*(12 if entry["wide"] else 6)
    assert max(memoryview(stream)[n*6:].cast("I" if entry["wide"] else "H"))<n
rear_set=read(ga_folder/'transmission.json')
assert len(rear_set)==32 and not set(rear_set).intersection(set(active)|set(cooler)|set(air)|set(carrier))
assert features(ga_folder/'Transmission.FCStd')=={k:'Part::Feature' for k in rear_set}
products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/'Transmission.step').read_bytes())
assert products==[b'Transmission']+[(k+'  '+v[0]).encode() for k,v in rear_set.items()]
pairs=read(ga_folder/'transmission-fit.json')
assert len(pairs)==94 and all(0<=v<.001 for v in pairs.values())
audit=read(ga_folder/'transmission-exchange.json')['Transmission-ForkCover']
assert audit['boundary_mm']<.001 and audit['adaptive_delta_mm3']<.1 and audit['centroid_delta_mm']<.001
space=read(ga_folder/'transmission-space.json')
assert space['retained']==len(active)-1 and space['replaced']=='TailCase'
assert space['shift_x']==travel['dx']
for side,y in [('L',-197),('R',197)]:
    a=space['axes'][side]
    assert a['through']==[2264,y] and a['flange']==[[2221,y],[2307,y]]
    assert a['output_x']==a['cv_x']==1940 and a['shifted_x']==1940+travel['dx']
for name in ('body','gearbox','current_fork','current_mounts','aft_mounts'):
    assert not space[name]['overlap_mm3']
assert space['aft_fork']['overlap_mm3']['ForkCover R05']>3000
assert space['current_floor_mm3']==0 and space['aft_floor_mm3']>2800
assert space['current_land_mm2']>space['aft_land_mm2']>0
contact=read(ga_folder/'transmission-contact.json')
assert len(contact)==travel['dx']+1 and contact.index(0)==37
assert all(a>=b>=0 for a,b in zip(contact,contact[1:]))
assert all(contact[int(p['shift'])]==p['contact_mm2'] for p in space['right_washer'])
assert len(ElementTree.parse(ga_folder/'transmission.svg').findall('.//{*}title'))==16
js=(root/'viewer/transmission.js').read_text(encoding='utf8').splitlines()
rows=json.loads(js[0].removeprefix('catalog.push(...').removesuffix(');'))
payloads=json.loads(js[1].removeprefix('chunks.push(...').removesuffix(');'))
assert json.loads(js[2].removeprefix('const forkContact=').removesuffix(';'))==contact
assert len(rows)==len(payloads)==len(rear_set) and [o['key'] for o in rows]==list(rear_set)
assert len({o['row'] for o in rows})==11
for entry,payload in zip(rows,payloads):
    k=entry['key']
    assert not entry['base'] and entry['category']=='image reference CAD'
    assert [entry[n] for n in ('name','row','color','offset','group')]==rear_set[k]
    record=progress[entry['row']]
    assert k in record['note'] and 'cad/ga/Transmission.step' in (record['path']+record['note'])
    stream=zlib.decompress(base64.b64decode(payload,validate=True))
    n=entry['count']
    assert len(stream)==n*6+entry['faces']*(12 if entry['wide'] else 6)
    assert max(memoryview(stream)[n*6:].cast('I' if entry['wide'] else 'H'))<n
ga_pairs=read(ga_folder/"interference.json")
assert len(ga_pairs)==1340 and all(0<=v<.001 for v in ga_pairs.values())
ga_gaps=read(ga_folder/"dimensions.json")
assert len(ga_gaps)==18 and min(ga_gaps.values())>0
for pair,gap in [("GAFlywheel Friction1",.1),("GAPilot InputEnd",.08),("GACaseR GearCase",.2)]:
    assert abs(ga_gaps[pair]-gap)<1e-5
ga_sizes=read(ga_folder/"stations.json")
assert ga_sizes["displacement_cc"]==1970.897
for side in "LR":
    assert ga_sizes[side]["bore_mm"]==[94,94] and ga_sizes[side]["stroke_mm"]==71
    assert ga_sizes[side]["pitch_mm"]==124 and ga_gaps["GACover"+side+" GABail"+side]==.55
assert len(ElementTree.parse(ga_folder/"section.svg").findall(".//{*}title"))==140
samples=read(ga_folder/"motion.json")
assert [r["crank_deg"] for r in samples]==list(range(0,361,45))
assert all(r["max_overlap_mm3"]<.001 for r in samples)
assert [samples[i]["pin_travel_mm"] for i in (0,4,8)]==[0,-71,0]
ga_audit=read(ga_folder/"exchange.json")
assert len(ga_audit)==43
assert {k for k in ga_audit if k.startswith("ValveDrive-")}=={"ValveDrive-GALeverI"+station+side for station in "AB" for side in "RL"}
assert len(ElementTree.parse(ga_folder/"pushrod.svg").findall(".//{*}title"))==14
for tag,row in ga_audit.items():
    doc,k=tag.split("-",1)
    assert k in ga and doc in ("GA20","Open914","ValveDrive","Lubrication")
    if k.startswith("GALever"):
        assert row["method"]=="analytic spherical cap" and row["source_crosscheck_mm3"]<.0001
        assert row["adaptive_delta_mm3"]<.0001 and row["centroid_delta_mm"]<.000001
    assert "Open914-"+k in ga_audit and "GA20-"+k in ga_audit
    assert row["boundary_mm"]<.001 and row["adaptive_delta_mm3"]<.1 and row["centroid_delta_mm"]<.001
drive = here.parent / "drive"
driveline = read(drive/"parts.json")
reg=read(ga_folder/'datums.json')
assert len(reg)==43 and not set(reg).intersection(set(active)|set(cooler)|set(air)|set(carrier)|set(rear_set))
assert features(ga_folder/'Datums.FCStd')=={k:'Part::Feature' for k in reg}
mounted_keys=(set(reg)|set(ga)|set(driveline)|set(rear_set)|set(air)|{'R02','R05'})-{'GACaseL','GACaseR','TailCase'}
assert len(mounted_keys)==705
assert features(ga_folder/'MountedDrive.FCStd')=={k:'Part::Feature' for k in mounted_keys}
reg_products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/'Datums.step').read_bytes())
assert reg_products==[b'Datums']+[(k+'  '+v[0]).encode() for k,v in reg.items()]
# Cabin alternative. Each former penetration needs an actual replacement
# pair. Missing parts and changing the original master cannot clear a pair.
tub=read(ga_folder/'tub.json')
tub_set=set(read(ga_folder/'tub-assembly.json'))
transfers=read(ga_folder/'tub-placement.json')
assert len(tub)==11 and len(tub_set)==813 and len(transfers)==62
assert set(transfers)<=tub_set and set(tub)<=tub_set
assert not (set(tub)&set(active))
assert (mounted_keys-tub_set)=={'RegWall','RegRailL','RegRailR'}
assert features(ga_folder/'Tub.FCStd')=={k:'Part::Feature' for k in tub}
assert features(ga_folder/'CabinDrive.FCStd')=={k:'Part::Feature' for k in tub_set}
assert re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/'Tub.step').read_bytes())==[b'Tub']+[(k+'  '+v[0]).encode() for k,v in tub.items()]
for k,delta in transfers.items():
    assert delta[1:]==[0,0] and abs(delta[0]+(282 if k in ('C12','TubeSupport3') else 135))<.001
late=read(ga_folder/'tub-datums.json')
early=read(ga_folder/'datums-space.json')
assert len(late['comparison'])==64 and set(late['comparison'])==set(early['chassis']['overlap_mm3'])|set(early['air_to_body']['overlap_mm3'])
current=(set(active)-set(early['replaced'])-{k[3:] for k in tub})|tub_set
assert not current.intersection(early['replaced']) and not current.intersection(k[3:] for k in tub)
space=read(ga_folder/'tub-space.json')
local=read(ga_folder/'tub-fit.json')
assert space['occurrences']==len(current)==1511 and len(local)==24 and len(space['volume_mm3'])==342
volume={**local,**space['volume_mm3']}
assert max(volume.values())<=.001
for a,b,method in late['comparison'].values():
    assert a in current and b in current and method in ('solid common','separated bounds')
    if method=='solid common':assert a+' '+b in volume or b+' '+a in volume
assert len(late['contact'])==5 and all(v['edge']==v['wall'] for v in late['contact'])
assert [m['lane'] for m in late['mounts']]==['LI','LO','RI','RO']
for m,y in zip(late['mounts'],(-220,-455,220,455)):
    assert m['beam_xy']==[[417,y],[447,y]] and m['tongue_xy']==[[825.5,y],[845.5,y]]
    assert m['hinge_xz']==[860,17.6]
for s in 'LR':
    assert space['wheel_lateral_bound_mm']['RubberR'+s]==1 and space['wheel_lateral_bound_mm']['SportR'+s]==3.5
    assert space['gaps_mm']['TubR06'+s+' RegSeat'+s]==0 and space['gaps_mm']['SeatShell'+s+' RegUpper']>38
exchange_tunnel=read(ga_folder/'tub-exchange.json')['Tub-TubC03']
assert exchange_tunnel['adaptive_delta_mm3']<.1 and exchange_tunnel['centroid_delta_mm']<.001
assert exchange_tunnel['boundary_mm']<.001 and exchange_tunnel['edges']==[349,349]
tjs=(root/'viewer/tub.js').read_text(encoding='utf8').splitlines()
trows=json.loads(tjs[0].removeprefix('catalog.push(...').removesuffix(');'))
tblobs=json.loads(tjs[1].removeprefix('chunks.push(...').removesuffix(');'))
assert len(tblobs)==len(tub) and [o['key'] for o in trows]==list(tub)
assert json.loads(tjs[2].split('cabinPose=')[1].split(',cabinKeys=')[0])==transfers
assert set(json.loads(tjs[2].split('cabinKeys=new Set(')[1].split('),cabinOmit=')[0]))==tub_set
for o,blob in zip(trows,tblobs):
    k=o['key']
    assert not o['base'] and o['category']=='image reference CAD'
    assert [o[n] for n in ('name','row','color','offset','group')]==tub[k]
    assert k in progress[o['row']]['note'] and 'cad/ga/Tub.step' in progress[o['row']]['note']
    raw=zlib.decompress(base64.b64decode(blob,validate=True))
    assert len(raw)==o['count']*6+o['faces']*(12 if o['wide'] else 6)
    assert max(memoryview(raw)[o['count']*6:].cast('I' if o['wide'] else 'H'))<o['count']
# Rear wheel comparisons intentionally report interference. Preserve the
# actual intersecting pairs instead of treating the upright margin as fit.
wheel_report=read(ga_folder/'wheel-audit.json')
centers=wheel_report['wheel_centers']
for end,x,track in [('F',-510,1343),('R',1940,1383)]:
    for side,sign in [('L',-1),('R',1)]:
        assert centers[end+side]==[x,sign*track/2,150]
assert abs(sum(wheel_report['overhang_with_guards'])+2450-4395.873)<.001
for minutes in ['0','-30']:
    checks=wheel_report['camber_minutes'][minutes]
    expected=['R08','R12','R13','R14']+(['TubR06'] if minutes=='-30' else [])
    assert len(checks)==32
    assert {k for k,p in checks.items() if p['volume']>.001}=={
        'RubberR'+s+' '+k+s for k in expected for s in 'LR'}
    assert all(len(p['region'])==6 for p in checks.values() if p['volume']>.001)
rear_probe=read(ga_folder/'rear-sections.json')
assert rear_probe['rail_gap_at_z400']=={'0':1,'10':.27243,'30':-1.18486,'50':-2.64509}
mount=rear_probe['mount']
assert mount['seat_z']==[578.8,581] and mount['free_height']==471
assert len(mount['wire_crossings'])==12 and set(mount['spring_contacts_mm'].values())=={0}
assert mount['tower_gaps_mm']['StrutLower']==mount['tower_gaps_mm']['StrutUpper']==0
spring=read(ga_folder/'strut.json')
assert len(spring)==12 and features(ga_folder/'Strut.FCStd')=={k:'Part::Feature' for k in spring}
assert re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/'Strut.step').read_bytes())==[b'Strut']+[(k+'  '+v[0]).encode() for k,v in spring.items()]
case_set={'RubberRR','SportRR','TubR06R','R08R','R12R','R13R','R14R'}|{k for k,v in spring.items() if v[-1]=='Rear damper mount'}
assert len(case_set)==17 and features(ga_folder/'RearWheelCheck.FCStd')=={k:'Part::Feature' for k in case_set}
stations_report=read(ga_folder/'body-stations.json')
assert stations_report['length_error']==300.873 and stations_report['cad_x'][1:5]==[-510,104,1135,1940]
for ref in ('manual','brochure'):
    x=stations_report[ref]['x']
    assert x[1]==-510 and x[-2]==1940 and x[2]<104 and x[3]<1135
spairs=read(ga_folder/'strut-fit.json')
assert len(spairs)==17 and max(spairs.values())<.001
wound=read(ga_folder/'strut-exchange.json')['Strut-StrutCoil']
assert wound['adaptive_delta_mm3']<.1 and wound['boundary_mm']<.001 and wound['centroid_delta_mm']<.001
# PET 501-00. Three alternative blanks plus two sets of fixing hardware.
kit=read(ga_folder/'shimkit.json')
assert len(kit)==21 and features(ga_folder/'ShimKit.FCStd')=={k:'Part::Feature' for k in kit}
assert re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/'ShimKit.step').read_bytes())==[b'ShimKit']+[(k+'  '+v[0]).encode() for k,v in kit.items()]
kit_fit=read(ga_folder/'shimkit-fit.json')
assert len(kit_fit)==6 and max(kit_fit.values())==0
kit_data=read(ga_folder/'shim-check.json')
assert [r['thickness'] for r in kit_data['shims']]==[2,3,4]
assert kit_data['console_triangle_mm']==[26,52,58.1378]
assert len(kit_data['center_comparisons'])==4 and min(a['max_side_error'] for a in kit_data['center_comparisons'].values())>13
thread=kit_data['bolt']
assert (thread['under_head'],thread['head_height'],thread['across_flats'],thread['pitch'])==(55,6.4,17,1.5)
assert len(thread['witness_z'])==len(thread['step_z'])>=14
assert max(abs(a-b) for a,b in zip(thread['witness_z'],thread['step_z']))<.001
assert all(abs(b-a-1.5)<.002 for a,b in zip(thread['step_z'][1:],thread['step_z'][2:]))
assert len(kit_data['washer_radial_gaps'])==6 and min(kit_data['washer_radial_gaps'])>.14
kit_lines=(root/'viewer/shimkit.js').read_text(encoding='utf8').splitlines()
kit_rows=json.loads(kit_lines[0].removeprefix('catalog.push(...').removesuffix(');'))
kit_blobs=json.loads(kit_lines[1].removeprefix('const kitMeshes=').removesuffix(';'))
kit_indices=json.loads(kit_lines[2].removeprefix('chunks.push(...').removesuffix('.map(i=>kitMeshes[i]));'))
assert len(kit_blobs)==9 and len(kit_indices)==21 and [r['key'] for r in kit_rows]==list(kit)
kit_pet={r['id']:r for r in map(json.loads,(root/'bom/5.jsonl').read_text(encoding='utf8').splitlines())}
for row in ('08','10','12','21','23','25'):
    key='P242-'+row
    records=[r for r in kit_rows if r['row']==key]
    assert len(records)==(6 if int(row)<20 else 1)
    assert kit_pet[key]['qty']==('6' if int(row)<20 else 'X')
    assert all(r['number']==kit_pet[key]['number'] and r['key'] in progress[key]['note'] for r in records)
    assert progress[key]['state']=='Study' and progress[key]['path']=='cad/ga/ShimKit.step'
for row,i in zip(kit_rows,kit_indices):
    assert not row['base'] and row['category']=='image reference CAD'
    assert [row[k] for k in ('name','row','color','offset','group')]==kit[row['key']]
    raw=zlib.decompress(base64.b64decode(kit_blobs[i],validate=True))
    assert len(raw)==6*row['count']+row['faces']*(12 if row['wide'] else 6)
    assert max(memoryview(raw)[6*row['count']:].cast('I' if row['wide'] else 'H'))<row['count']

# Wheel end studies share the existing bearing station. The two carrier
# occurrences are partial wishbones, each retaining the parent PET number.
ends=read(ga_folder/'wheelends.json')
assert len(ends)==20 and features(ga_folder/'WheelEnds.FCStd')=={k:'Part::Feature' for k in ends}
assert re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/'WheelEnds.step').read_bytes())==[b'WheelEnds']+[(k+'  '+v[0]).encode() for k,v in ends.items()]
corner=features(ga_folder/'RearCorner.FCStd')
corner_keys={k for k,v in corner.items() if v=='Part::Feature'}
assert len(corner_keys)==49 and {'RearDiscL','RearHubL','RearStubL','RBOuterL'}<=corner_keys
assert corner_keys.intersection(ends)=={k for k in ends if k.endswith('L')}
end_fit=read(ga_folder/'wheelends-fit.json')
assert len(end_fit)==34 and max(end_fit.values())<.001
ref=read(ga_folder/'bearing-photo.json')
assert 65<ref['pitch']<66 and 61<ref['aperture']['diameter']<63
lands=read(ga_folder/'bearing-lands.json')
for hand,sign in [('L',-1),('R',1)]:
    for prefix,depth,width in [('WESeat',661.25,3.5),('WEPlate',698.25,2.4)]:
        land=lands[prefix+hand]
        assert land['y_mm']==sign*depth and land['outside_radius_mm']==36.7
        assert abs(36.7-land['inside_radius_mm']-width)<.001
        assert abs(land['contact_mm2']-3.141592653589793*width*(73.4-width))<.001
end_check=read(ga_folder/'bearing-check.json')
assert len(end_check['common_mm3'])>=230 and max(end_check['common_mm3'].values())<.001
for side in 'LR':
    def end_gap(a,b):return end_check['gaps_mm'][a+side+' '+b+side]
    assert end_gap('WESeat','RBOuter')==end_gap('WEPlate','RBOuter')==0
    assert end_gap('WESeat','RearDisc')==9 and end_gap('WESeat','RearAlt')==2
    assert end_gap('WEPlate','RearHub')>3 and end_gap('WEFix1','RearHub')>5
    assert end_gap('WESeat','RearStub')>1 and end_gap('WEPlate','RBSeal2')>1
lead=end_check['native_thread_mm']
assert len(lead)==len(end_check['step_thread_mm'])>=9
assert max(abs(a-b) for a,b in zip(lead,end_check['step_thread_mm']))<.001
assert all(abs(b-a-1.25)<.002 for a,b in zip(lead[1:-2],lead[2:-1]))
el=(root/'viewer/wheelends.js').read_text(encoding='utf8').splitlines()
er=json.loads(el[0].removeprefix('catalog.push(...').removesuffix(');'))
em=json.loads(el[1].removeprefix('const endMeshes=').removesuffix(';'))
ei=json.loads(el[2].removeprefix('chunks.push(...').removesuffix('.map(i=>endMeshes[i]));'))
assert len(er)==len(ei)==20 and len(em)==8 and [r['key'] for r in er]==list(ends)
for suffix,count in [('02',1),('05',1),('31',2),('34',8),('38',8)]:
    key='P242-'+suffix
    assert sum(r['row']==key for r in er)==count==int(kit_pet[key]['qty'])
    assert progress[key]['state']=='Study' and progress[key]['path']==('cad/ga/TrailingArms.FCStd' if count==1 else 'cad/ga/WheelEnds.step')
for r,i in zip(er,ei):
    assert r['key'] in progress[r['row']]['note'] and r['number']==kit_pet[r['row']]['number']
    assert not r['base'] and r['category']=='image reference CAD'
    assert [r[k] for k in ('name','row','color','offset','group')]==ends[r['key']]
    raw=zlib.decompress(base64.b64decode(em[i],validate=True))
    assert len(raw)==6*r['count']+r['faces']*(12 if r['wide'] else 6)
    assert max(memoryview(raw)[6*r['count']:].cast('I' if r['wide'] else 'H'))<r['count']

# The arms remain off the installed set. Check the exposed contradictions
# as well as the interfaces that do close on the wheel-end study.
arms=read(ga_folder/'arms.json')
assert len(arms)==34 and features(ga_folder/'Arms.FCStd')=={k:'Part::Feature' for k in arms}
assert re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/'Arms.step').read_bytes())==[b'Arms']+[(k+'  '+v[0]).encode() for k,v in arms.items()]
for doc,keys in [('TrailingArms',set(arms)|set(ends)),
                 ('PivotComparison',{k for k,v in arms.items() if k.endswith('R') and v[4]!='Arm structure'}|{'FitR07R','FitR08R'}),
                 ('ArmRail',{'TAInnerR','TAOuterR','TATubeR','FitR06R'})]:
    assert {k for k,v in features(ga_folder/(doc+'.FCStd')).items() if v=='Part::Feature'}==keys
arm_fit=read(ga_folder/'arms-fit.json')
assert len(arm_fit)==70 and max(arm_fit.values())<.001
scale_report=read(ga_folder/'arm-scale.json')
assert sorted(x['shoulder_span'] for x in scale_report['comparator'])==[305.67,326.2]
registration=read(ga_folder/'arms-registration.json')
for side in 'LR':
    a=registration[side]
    assert a['pivot_xz']==[1540,74] and a['inboard_stud_exposure_mm']==0
    assert a['example_shim_top_z']-a['console_land_z']==25
    assert a['plate_sides']==[38.3813,73.7901,85.9027] and a['pilot_sides']==kit_data['console_triangle_mm']
    assert abs(a['minimum_unabsorbed_span_mm']-(85.9027-58.1378-2*26**.5))<.0001
    g=a['gaps_mm']
    assert g['TAThroat WESeat']==g['TAPlate TALink']==g['Shim TALink']==0
    assert g['TAThroat CVRaceOut']==g['TAThroat CVCapOut']==1.5
    assert g['TABrace RubberR']>14 and g['TAOuter SportR']==29.5
    assert max(a['corner_and_shim_mm3'].values())<.001
    assert a['body_trial_mm3']['TALink'+side+' FitR08'+side]>4000
    assert a['body_trial_mm3']['TAInner'+side+' FitR06'+side]>1500
arm_js=(root/'viewer/arms.js').read_text(encoding='utf8').splitlines()
arm_rows=json.loads(arm_js[0].removeprefix('catalog.push(...').removesuffix(');'))
arm_blobs=json.loads(arm_js[1].removeprefix('chunks.push(...').removesuffix(');'))
assert [r['key'] for r in arm_rows]==list(arms) and len(arm_blobs)==len(arms)
for a,blob in zip(arm_rows,arm_blobs):
    key=a['row']
    assert key in kit_pet and a['number']==kit_pet[key]['number']
    assert not a['base'] and a['category']=='image reference CAD'
    assert [a[k] for k in ('name','row','color','offset','group')]==arms[a['key']]
    assert progress[key]['state']=='Study' and a['key'] in progress[key]['note']
    assert progress[key]['path']==('cad/ga/Arms.step' if a['group']=='Arm mounts' else 'cad/ga/TrailingArms.FCStd')
    raw=zlib.decompress(base64.b64decode(blob,validate=True))
    assert len(raw)==6*a['count']+a['faces']*(12 if a['wide'] else 6)
    assert max(memoryview(raw)[6*a['count']:].cast('I' if a['wide'] else 'H'))<a['count']

# Body-side variants remain separate from the car and the previous overlay.
mounts=read(ga_folder/'mounts.json')
assert len(mounts)==8 and features(ga_folder/'Mounts.FCStd')=={k:'Part::Feature' for k in mounts}
assert {k for k,v in features(ga_folder/'MountComparison.FCStd').items() if v=='Part::Feature'}==set(mounts)|set(arms)
assert re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/'Mounts.step').read_bytes())==[b'Mounts']+[(k+'  '+v[0]).encode() for k,v in mounts.items()]
assert max(read(ga_folder/'mounts-fit.json').values())<.001
survey=read(ga_folder/'mount-check.json')
photo=read(ga_folder/'mount-photo.json')['triangle_hypotheses']
assert photo['ABC']['sensitivity_2px'][0]<photo['ACD']['sensitivity_2px'][1]
assert photo['ABD']['sensitivity_2px'][1]<photo['ABC']['sensitivity_2px'][0]
# Synthetic readings only. A measured bolt head must never default to the trial position.
import runpy
compare_mount=runpy.run_path(str(ga_folder/'mount_survey.py'))['compare']
assert compare_mount({})['L']['trial_c'] is None
measure=compare_mount({'R':dict(seat=[10,0,182],head=[10,0,0],bead=[857,0,0],
                                front_recess=[0,592,0],rear_recess=[0,636,0]),
                       'L':dict(front_recess=[0,-592,0],rear_recess=[0,-636,0])})
assert measure['R']['measured_c']==1 and measure['R']['gauge_projection']==0
assert measure['front_recess']==measure['rear_recess']==0
assert measure['L']['measured_c'] is None
for s in 'LR':
    a=survey[s]
    assert len(a['pairs_mm3'])>=28 and max(a['pairs_mm3'].values())<.001
    assert a['pivot_xz']==registration[s]['pivot_xz']
    assert [[round(x,4) for x in p] for p in a['pilot_xy']]==registration[s]['plate_xy']
    assert a['land_z']==[122]*3 and a['stud_exposure_mm']==[17,12]
    assert list(a['shank_plate_link_shim_mm3'].values())==[[0]*3]*3
    for k,d in a['gaps_mm'].items():
        assert d>14 if k.split()[1] in ('TAInner','TAOuter','TATube') else d<.001
    c=a['group8_c']
    assert c['candidate_seat_mm']==[*a['pilot_xy'][2],122] and c['head_mm']==[*a['pilot_xy'][2],-60]
    assert c['projection_mm']==182 and c['target_mm']==846 and c['residual_mm'] is c['bead_mm'] is None
lines=(root/'viewer/mounts.js').read_text(encoding='utf8').splitlines()
jig_rows,jig_meshes=[json.loads(line.split('push(...')[1][:-2]) for line in lines]
jig_pet={**kit_pet,**{r['id']:r for r in map(json.loads,(root/'bom/8.jsonl').read_text(encoding='utf8').splitlines())}}
assert [r['key'] for r in jig_rows]==list(mounts) and len(jig_meshes)==8
for a,blob in zip(jig_rows,jig_meshes):
    key=a['row']
    assert a['number']==jig_pet[key]['number']
    assert not a['base'] and a['category']=='image reference CAD'
    assert [a[k] for k in ('name','row','color','offset','group')]==mounts[a['key']]
    assert progress[key]['state']=='Study' and a['key'] in progress[key]['note']
    raw=zlib.decompress(base64.b64decode(blob,validate=True))
    assert len(raw)==6*a['count']+a['faces']*(12 if a['wide'] else 6)
    assert max(memoryview(raw)[6*a['count']:].cast('I' if a['wide'] else 'H'))<a['count']

# Separate mounted comparison. Do not mix the four prior smooth end caps
# into the thread and locknut study.
pivots=read(ga_folder/'axlepivots.json')
assembly_keys=(set(arms)|set(mounts)|set(pivots))-{k for k in arms if k.startswith('TAEnd')}
assert len(pivots)==14 and len(assembly_keys)==52
assert features(ga_folder/'AxlePivots.FCStd')=={k:'Part::Feature' for k in pivots}
assert {k for k,v in features(ga_folder/'PivotAssembly.FCStd').items() if v=='Part::Feature'}==assembly_keys
assert re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/'AxlePivots.step').read_bytes())==[b'AxlePivots']+[(k+'  '+v[0]).encode() for k,v in pivots.items()]
pair_report=read(ga_folder/'axlepivots-check.json')
assert max(read(ga_folder/'axlepivots-fit.json').values())<.001
assert pair_report['external_pairs']==644 and len(pair_report['common_mm3'])>=24
assert max(pair_report['common_mm3'].values())<.001
for side in 'RL':
    for end,shoulder,prev,after in [('In',420,.5,5.5),('Out',736,-2,3)]:
        joint=pair_report['stacks'][end+side]
        assert joint['shoulder_abs_y']==shoulder and joint['stud_length_mm']==26
        assert joint['old_projection_past_nut_mm']==prev and joint['projection_past_nut_mm']==after
        assert max(joint['seat_gaps_mm'])<.001 and joint['flanks']>=64
        lo,hi=joint['axial_clearance_mm']
        assert .035<lo<=hi<.065
lines=(root/'viewer/axlepivots.js').read_text(encoding='utf8').splitlines()
pivot_rows,pivot_blobs=[json.loads(line.split('push(...')[1][:-2]) for line in lines]
assert [r['key'] for r in pivot_rows]==list(pivots) and len(pivot_blobs)==14
for a,blob in zip(pivot_rows,pivot_blobs):
    assert a['number']==jig_pet[a['row']]['number'] and a['key'] in progress[a['row']]['note']
    assert [a[k] for k in ('name','row','color','offset','group')]==pivots[a['key']]
    assert not a['base'] and a['category']=='image reference CAD'
    raw=zlib.decompress(base64.b64decode(blob,validate=True))
    assert len(raw)==6*a['count']+a['faces']*(12 if a['wide'] else 6)
    assert max(memoryview(raw)[6*a['count']:].cast('I' if a['wide'] else 'H'))<a['count']

# Rear suspension trial in the service car. Count installed occurrences
# separately from the published alternatives in the browser catalog.
rear_new={}
brake_pet={r['id']:r for r in map(json.loads,(root/'bom/6.jsonl').read_text(encoding='utf8').splitlines())}
corner_meta={}
corner_counts={'RimTrial':2,'BrakeShields':18,'BrakeControls':70,'ParkingCables':36,'HandRelease':6}
pet_index={**{r['id']:r for r in map(json.loads,(root/'bom/4.jsonl').read_text(encoding='utf8').splitlines())},**jig_pet,**brake_pet,**{r['id']:r for r in map(json.loads,(root/'bom/7.jsonl').read_text(encoding='utf8').splitlines())}}
for title,total in [('OuterMounts',17),('CrownEnds',2),('RearBrakes',23),('RearCalipers',24),('BrakeHydraulics',41),('Koni',30),('BrakeCircuit',98),*corner_counts.items()]:
    stem=title.lower()
    meta=read(ga_folder/(stem+'.json'))
    assert len(meta)==total and features(ga_folder/(title+'.FCStd'))=={k:'Part::Feature' for k in meta}
    assert re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/(title+'.step')).read_bytes())==[title.encode()]+[(k+'  '+v[0]).encode() for k,v in meta.items()]
    assert max(read(ga_folder/(stem+'-fit.json')).values(),default=0)<.001
    lines=(root/('viewer/'+stem+'.js')).read_text(encoding='utf8').splitlines()
    info,blobs=[json.loads(line.split('push(...')[1][:-2]) for line in lines]
    assert [a['key'] for a in info]==list(meta) and len(blobs)==total
    for a,blob in zip(info,blobs):
        assert a['number']==pet_index[a['row']]['number'] and a['key'] in progress[a['row']]['note']
        assert [a[k] for k in ('name','row','color','offset','group')]==meta[a['key']]
        assert not a['base'] and a['category']=='image reference CAD'
        raw=zlib.decompress(base64.b64decode(blob,validate=True))
        assert len(raw)==6*a['count']+a['faces']*(12 if a['wide'] else 6)
        assert max(memoryview(raw)[6*a['count']:].cast('I' if a['wide'] else 'H'))<a['count']
    if title in corner_counts:
        corner_meta.update(meta)
        if title not in ('ParkingCables','HandRelease'):
            exchange=read(ga_folder/(stem+'-exchange.json'))
            assert set(exchange)=={title+'-'+k for k in meta if k.startswith(('BWCenter','BCInside','BCSpring','BSCarrier','BSPlate'))}
            for row in exchange.values():
                assert row['boundary_mm']<.001 and row['adaptive_delta_mm3']<.1 and row['centroid_delta_mm']<.001
    elif title=='Koni':
        konis=meta
        assert Counter(v[1] for v in meta.values())=={'P226-20':12,'P245-15':18}
        dims=read(ga_folder/'koni-lengths.json')
        for key,lo,hi in [('KDF',446,622),('KDR',335,545)]:
            d=dims[key]
            assert (d['compressed_mm'],d['extended_mm'],d['stroke_mm'])==(lo,hi,hi-lo)
            assert d['tip_to_blind_end_mm']>0 and d['guide_top_mm']<lo
    elif title=='BrakeCircuit':
        circuit=meta
        assert len({v[1] for v in meta.values()})==28 and meta['HPRegValve'][1]=='P265-26'
        h=read(ga_folder/'brakecircuit-dimensions.json')
        lengths=read(ga_folder/'brakecircuit-lengths.json')
        assert h['bolt_overall']==34 and h['coupling_overall']==24
        assert len(lengths)==11 and all(abs(h[k+'_sweep']-v)<.001 for k,v in lengths.items())
        assert [h[k+'_hose_length'] for k in ('FL','FR','RL','RR')]==[340,340,270,270]
        assert sum(' ' in k for k in h)==48 and all(v==0 for k,v in h.items() if ' ' in k)
    elif title=='BrakeHydraulics':
        hydraulics=meta
        exchange=read(ga_folder/'brakehydraulics-exchange.json')
        assert exchange.keys()==meta.keys()
        for record in exchange.values():
            assert record['volume_delta_mm3']<.1 and record['centroid_delta_mm']<.001
        h=read(ga_folder/'brakehydraulics-dimensions.json')
        assert len(h)==23 and [h[k] for k in ('L1','L2','pushrod_length','cap_height','seal_id','seal_section')]==[44,136,95.2,14,12.42,1.78]
        assert meta['HMHousing'][1]=='P261-57' and meta['HMContact'][1]=='P261-63'
        assert pet_index['P269-04']['number']==pet_index['P261-42']['number'] and 'P261-42' in progress['P269-04']['note']
        fit=read(ga_folder/'brakehydraulics-fit.json')
        for i in '12':
            assert h['hose_length_'+i]==50 and h['top_insertion_'+i]==18 and h['bottom_insertion_'+i]==8.6
            for a,b in [('HTInlet','HTTube'),('HFBand','HFNut'),('HFHose','HTTube')]:
                assert fit[a+i+' '+b+i]==0
            assert fit['HFStrap HFWasher'+i]==0
    elif title=='RearCalipers':calipers=meta
    elif title=='RearBrakes':brakes=meta
    else:rear_new.update(meta)
assert read(ga_folder/'parkingcables-fit.json')['PKTab PKReturn']==0
release_fit=read(ga_folder/'handrelease-lever.json')
assert len(release_fit)==13 and max(release_fit.values())<.001
assert {'HRPawl ParkSector','HRRod ParkLever','HRBolt ParkLever'}<=set(release_fit)
# The straight cable layout shares the rear fork geometry. Only the seated
# terminals belong in the car. Exclude the original carriers and inner halves.
expected={k for k in [*corner_meta,*brakes,*calipers,'RearDiscR','RearDiscL']
          if not k.startswith(('PK','HR','RCBodyIn','RBEqual'))}
assert len(expected)==136 and {k for k,t in features(ga_folder/'BrakeCorner.FCStd').items() if t=='Part::Feature'}==expected
park=read(ga_folder/'brakecorner-check.json')
assert park['parked_count']==1990 and park['retained']==1856 and park['new_parts']==90
assert len(park['common_mm3'])>=578 and not park['conflicts_mm3'] and max(park['common_mm3'].values())<.001
sweep=read(ga_folder/'brakecorner-sweep.json')
assert len(sweep)>=108 and all(len(v)==2 and max(v)<.001 for v in sweep.values())
for side in 'RL':
    assert all(key+side in sweep for key in ['BCInside','BCCap','RCPistonOut','RCBodyOut','BSPlate'])
    assert all('BSCarrier'+side+' '+key+side in park['common_mm3'] for key in ['RearStub','CVDowel1Out','CVScrew2Out','CVScrew3Out'])
    for a,b in [('BCFork','PKFork'),('BCBolt','PKBolt'),('BCKL','PKClip')]:
        assert corner_meta[a+side][1]==corner_meta[b+side][1]
samples_new=read(ga_folder/'brakecorner-rays.json')
for k,radius,gap in [('RCBodyOutR',129.7,16.64091),('RCPistonOutR',135,23.16364),('BCCapR',119.7,6.01875)]:
    readings=[s for s in samples_new if s['key']==k]
    assert [s['degrees'] for s in readings]==list(range(0,360,15))
    for s in readings:
        assert s['radius_mm']==radius and abs(s['axial_gap_mm']-gap)<.001
        assert abs(s['wheel_inside_y_mm']-s['part_outside_y_mm']-s['axial_gap_mm'])<.00002
mesh_roll=read(ga_folder/'brakecorner-gears.json')
assert len(mesh_roll)==13 and max(mesh_roll)<.001
# The wheel overlap is a measured failure of the static comparison.
# Do not admit this study to the assembled car or drop other conflicts.
cal_test=read(ga_folder/'rearcalipers-check.json')
cal_exchange=read(ga_folder/'rearcalipers-exchange.json')
probes=read(ga_folder/'rearcalipers-rays.json')
assert len(probes)==48
for key,radius,gap in [('RCBodyOutR',129.7,-11.19737),('RCPistonOutR',135,-3.00021)]:
    samples=[r for r in probes if r['key']==key]
    assert [r['degrees'] for r in samples]==list(range(0,360,15))
    for sample in samples:
        assert sample['radius_mm']==radius and abs(sample['axial_gap_mm']-gap)<.001
        assert abs(sample['wheel_inside_y_mm']-sample['part_outside_y_mm']-sample['axial_gap_mm'])<.00002
assert {k for k in cal_exchange}=={'RearCalipers-'+k for k in calipers if k.startswith('RCBody')}
for row in cal_exchange.values():
    assert row['boundary_mm']<.001 and row['adaptive_delta_mm3']<.1 and row['centroid_delta_mm']<.001
assert cal_test['vehicle_pairs']==24*1882 and len(cal_test['common_mm3'])>=100
bad={k:v for k,v in cal_test['common_mm3'].items() if v>.001}
assert bad==cal_test['conflicts_mm3']
assert set(bad)=={'RC'+k+s+' SportR'+s for k in ('BodyOut','PistonOut') for s in 'RL'}
for side,row in [('R','P258-30'),('L','P258-27')]:
    face=cal_test['interfaces_mm'][side]
    assert abs(face['mount_pitch']-76.2)<.001 and face['seat']==0
    for end in ('In','Out'):
        assert face['piston_'+end]==[33,30,33] and face['backing_'+end]==0
        for key in ('Body','Piston','Seal'):assert calipers['RC'+key+end+side][1]==row
        for key,ref in [('Boot','P258-38'),('Ring','P258-40')]:assert calipers['RC'+key+end+side][1]==ref
    height=cal_test['height_trial'][side]
    assert height['mount_face_delta_mm']==7 and height['PistonOut'][1]==0
    assert height['BodyOut'][0]>height['BodyOut'][1]>1900
    for key in ('BodyOut','PistonOut'):
        assert abs(height[key][0]-bad['RC'+key+side+' SportR'+side])<.001
assert len([k for k in brakes if k.startswith('RBPad')])==4
assert {k for k,v in brakes.items() if v[-1]!='Rear brake hardware'}=={'RBEqual'}
for kit,ref in [('P258-61','P258-48'),('P258-62','P258-35'),('P258-63','P258-36')]:
    assert brake_pet[kit]['number']==brake_pet[ref]['number'] and ref in progress[kit]['note']
for prefix,row in [('RBHeavy','P258-36'),('RBSlim','P258-35'),('RBLeaf','P258-48'),('RBClip','P259-01')]:
    assert sum(k.startswith(prefix) and v[1]==row for k,v in brakes.items())==int(brake_pet[row]['qty'])
test=read(ga_folder/'rearbrakes-check.json')
assert test['vehicle_pairs']==22*1860 and len(test['common_mm3'])>=60 and max(test['common_mm3'].values())<.001
assert test['equal_holes_mm3']['RBHeavyR']>20 and test['equal_holes_mm3']['RBSlimR']==0
assert test['distances_mm']['L']==test['distances_mm']['R']
for side,values in test['distances_mm'].items():
    for k in ('Leaf Heavy','Leaf Slim','Leaf Saddle','Rivet Saddle','Rivet Leaf'):
        assert values[k]==0
    for end in ('In','Out'):
        assert values[end+' disc']==.2 and values[end+' alternate']==.1
        assert values[end+' contact_mm2']>1800 and abs(values[end+' outside_mm2'])<.001
        assert values[end+' carrier']>1.5 and values['Plate'+end+' Saddle']==0
        assert values['Plate'+end+' Heavy']==.5 and values['Plate'+end+' Slim']==.6
        assert values['Plate'+end+' Pad'+end]==0
    for pin in ('Slim','Heavy'):assert values['Clip'+pin+' '+pin]>.18
module_keys={k for k,v in features(ga_folder/'RearModule.FCStd').items() if v=='Part::Feature'}
expected={k for k in assembly_keys if k!='JigR07R' and not k.startswith(('JigR08','TALink'))}
expected.update(k for name in ['returns','arches','wheelends'] for k in read(ga_folder/(name+'.json'))
                if not k.startswith(('FitR06','FitR07','FitR08','FitU14')))
assert len(module_keys)==94 and module_keys==expected|set(rear_new)
car_fit=read(ga_folder/'rear-car.json')
assert (car_fit['new_count'],car_fit['car_count'],car_fit['external_pairs'])==(94,1860,166004)
assert len(car_fit['omitted'])==16 and len(car_fit['common_mm3'])>=650
assert {k:v for k,v in car_fit['common_mm3'].items() if v>.001}==car_fit['conflicts_mm3']
assert set(car_fit['conflicts_mm3'])=={'FitU14R B11R','FitU14L B11L'}
for side,row in read(ga_folder/'crownends-check.json').items():
    assert row['new_material_mm3']<.001 and row['rocker_gap_mm']==2 and max(row['common_mm3'].values())<.001
assert max(read(ga_folder/'rear-module-fit.json').values())<.001
outer=read(ga_folder/'outermounts-check.json')
assert len(outer['bolts'])==6 and max(outer['internal_neighbors_mm3'].values())<.001
for k,row in outer['bolts'].items():
    assert max(row['seat_gaps_mm'])<.001 and row['head_to_tube_mm']>1 and row['tip_above_boss_mm']==24.6
    for fmt in ('native','step'):
        lo,hi=row[fmt]['axial_mm']
        assert .03<lo<=hi<.055 and row[fmt]['samples']>=120
assert min(row['gap_mm'] for row in outer['pump'].values())>2
for row in read(ga_folder/'outermounts-exchange.json').values():
    assert row['boundary_mm']<.001 and row['adaptive_delta_mm3']<.1 and row['centroid_delta_mm']<.001

# Rear hardware bench. The stabilizer callout is the same pair of service pins.
hardware=read(ga_folder/'rearhardware.json')
assert len(hardware)==18 and features(ga_folder/'RearHardware.FCStd')=={k:'Part::Feature' for k in hardware}
assert re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/'RearHardware.step').read_bytes())==[b'RearHardware']+[(k+'  '+v[0]).encode() for k,v in hardware.items()]
assert max(read(ga_folder/'rearhardware-fit.json').values())<.001
assert kit_pet['P246-03']['number']==kit_pet['P245-54']['number']=='914 333 565 01'
assert progress['P246-03']['state']=='Study' and 'P245-54' in progress['P246-03']['note']
for key in ('P245-54','P245-55','P245-56','P245-58','P242-17','P242-19'):
    assert sum(a[1]==key and not k.startswith('PivotRing') for k,a in hardware.items())==int(kit_pet[key]['qty'])
measurements=read(ga_folder/'hardware-check.json')
integrals=read(ga_folder/'hardware-exchange.json')
for side in 'RL':
    h=measurements[side]
    assert max(h['overlap_mm3'].values())<.001 and h['sleeve_radial_gap_mm']==.65
    assert h['grip_mm']-h['sleeve_length_mm']-h['washer_mm']-h['nut_mm']-h['ring_section_mm']==h['balance_before_eye_and_tip_mm']==18.5
    assert h['free_ring_mm']==7.5 and h['stud_minus_example_stack_mm']==[.5,-2]
    assert set(h['threads'])=={'ShockPin','ShockNut','PivotNut1','PivotNut2'}
    for thread_data in h['threads'].values():
        a,b=thread_data['native_crossings'],thread_data['step_crossings']
        assert len(a)==len(b)>=3 and max(abs(x-y) for x,y in zip(a,b))<.002
        assert all(abs(v-u-1.5)<.002 for u,v in zip(b,b[1:]))
    row=integrals['RearHardware-ShockPin'+side]
    assert row['boundary_mm']<.001 and row['adaptive_delta_mm3']<.1 and row['centroid_delta_mm']<.001
lines=(root/'viewer/rearhardware.js').read_text(encoding='utf8').splitlines()
hardware_rows=json.loads(lines[0].removeprefix('catalog.push(...').removesuffix(');'))
hardware_blobs=json.loads(lines[1].removeprefix('const hardwareMeshes=').removesuffix(';'))
hardware_ids=json.loads(lines[2].removeprefix('chunks.push(...').removesuffix('.map(i=>hardwareMeshes[i]));'))
assert len(hardware_blobs)==7 and len(hardware_ids)==18 and [a['key'] for a in hardware_rows]==list(hardware)
for a,i in zip(hardware_rows,hardware_ids):
    k=a['row']
    assert a['number']==kit_pet[k]['number'] and not a['base'] and a['category']=='image reference CAD'
    assert [a[f] for f in ('name','row','color','offset','group')]==hardware[a['key']]
    assert a['key'] in progress[k]['note'] and progress[k]['path']=='cad/ga/RearHardware.step'
    raw=zlib.decompress(base64.b64decode(hardware_blobs[i],validate=True))
    assert len(raw)==6*a['count']+a['faces']*(12 if a['wide'] else 6)
    assert max(memoryview(raw)[6*a['count']:].cast('I' if a['wide'] else 'H'))<a['count']

# Optional early rear stabilizer. Two existing shock pins are compared separately.
sway=read(ga_folder/'rearsway.json')
assert len(sway)==23 and features(ga_folder/'RearSway.FCStd')=={k:'Part::Feature' for k in sway}
assert features(ga_folder/'SwayComparison.FCStd')=={k:'Part::Feature' for k in set(sway)|{'ShockPinR','ShockPinL'}}
assert re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/'RearSway.step').read_bytes())==[b'RearSway']+[(k+'  '+v[0]).encode() for k,v in sway.items()]
assert max(read(ga_folder/'rearsway-fit.json').values())<.001
mass_row=read(ga_folder/'sway-exchange.json')['RearSway-SwayBar']
assert mass_row['adaptive_delta_mm3']<.1 and mass_row['centroid_delta_mm']<.001 and mass_row['boundary_mm']<.001
sway_check=read(ga_folder/'sway-check.json')
assert sway_check['diameter']==16 and sway_check['ball_pitch']==846
assert len({a[1] for a in sway.values()})==9
for k in {a[1] for a in sway.values()}:
    assert sum(a[1]==k for a in sway.values())==int(kit_pet[k]['qty'])
    assert progress[k]['state']=='Study' and progress[k]['path']=='cad/ga/RearSway.step'
sway_lines=(root/'viewer/rearsway.js').read_text(encoding='utf8').splitlines()
sway_rows,sway_chunks=[json.loads(line.split('push(...')[1][:-2]) for line in sway_lines[:2]]
assert len(sway_rows)==25 and len(sway_chunks)==23 and [r['key'] for r in sway_rows[:23]]==list(sway)
for a,blob in zip(sway_rows,sway_chunks):
    assert a['number']==kit_pet[a['row']]['number'] and not a['base'] and a['category']=='image reference CAD'
    assert [a[k] for k in ('name','row','color','offset','group')]==sway[a['key']]
    assert a['key'] in progress[a['row']]['note']
    raw=zlib.decompress(base64.b64decode(blob,validate=True))
    assert len(raw)==6*a['count']+a['faces']*(12 if a['wide'] else 6)
    assert max(memoryview(raw)[6*a['count']:].cast('I' if a['wide'] else 'H'))<a['count']
for side,n in [('R',1),('L',-1)]:
    h=sway_check[side]
    assert h['pocket_diameters']==[19.5]*2 and h['sphere_diameters']==[19]*2 and h['link_pitch']==90
    assert h['gaps_mm']['Bar Top']==h['gaps_mm']['Pin Foot']==.25 and max(h['pin_overlap_mm3'].values())<.001
    assert h['gaps_mm']['Patch Base']==1 and h['gaps_mm']['Bow Base']==h['gaps_mm']['Block Bow']==0
    assert [a['x'] for a in h['screws']]==[-27,27]
    for a in h['screws']:
        native,step=a['native'],a['step']
        assert a['reach']==16 and len(native)==len(step)>=8 and max(abs(i-j) for i,j in zip(native,step))<.002
        assert all(abs(b-a-1.25)<.002 for a,b in zip(step[1:-2],step[2:-1]))
    pin_row=next(a for a in sway_rows if a['key']=='SwayPin'+side)
    assert pin_row['turnZ']==-n and pin_row['row']=='P246-03' and pin_row['number']==kit_pet['P246-03']['number']
    x,y,z=h['lower_center']
    assert pin_row['lo'][:2]==[x-13.5,y-(8 if n==1 else 146)] and abs(pin_row['lo'][2]-z+17)<.01

# Front seal runs and damper detail are separate from the installed master.
trim_pet={r['id']:r for r in map(json.loads,(root/'bom/8.jsonl').read_text(encoding='utf8').splitlines())}
aux={}
study_pet={**trim_pet,**{r['id']:r for f in ('1','2','3','6','7','9') for r in map(json.loads,(root/'bom'/(f+'.jsonl')).read_text(encoding='utf8').splitlines())}}
study_counts={'Gutter':16,'Boge':16,'HoodDetail':23,'Release':15,'NosePanel':20,'HingeTrace':2,'FrontBay':15,'LampMount':45,'SpareFit':10,'FuelTank':43,'CowlServices':41,'WiperSweep':12,'FrontCircuits':31,'SupportDetails':13,'EngineServices':47,'GAExhaust':62,'RearConnections':27,'HungExhaust':40,'PumpHardware':24,'DashSeal':1,'FuelRails':4,'Injection':36,'HeatGuides':10,'HeaterFlow':16,'Induction':21,'Throttle':9,'FuelLoop':14,'AirBox':11,'AirControls':17,'Ignition':33,'PlugLeads':25,'VacuumUnits':31,'VacuumLines':8,'PlugSeats':5,'SparkPlugs':36,'OilFiller':17,'VaporControl':15,'BreatherPad':18,'BreatherIntake':9,'BankCore':3,'BankHeads':2,'BankIntake':1,'BankExhaust':6,'BankCylinders':4,'BankCooling':4,'BankRods':40,'BankLeads':4,'BankFuel':5,'CycleCam':1,'PressedBox':6,'RimHeads':2,'CupArms':8,'BoxCable':4,'PortHeads':10,'ShaftBench':36,'GridCase':2,'GridBarrels':4,'GridHeads':2,'HeadFix':48,'InclinedCase':2,'InclinedHeads':2,'InclinedGear':56,'InclinedTubes':32,'LinkGear':36,'RailArms':8,'RailBox':6,'ClipSet':12,'TubeSection':2,'PivotBox':4,'PortJoints':14,'HeatShell':6,'PortSection':4}
for title,count in study_counts.items():
    tag=title.lower()
    detail=read(ga_folder/(tag+'.json'))
    assert len(detail)==count and features(ga_folder/(title+'.FCStd'))=={k:'Part::Feature' for k in detail}
    pairs=read(ga_folder/(tag+'-fit.json'))
    assert (pairs or title in ('HingeTrace','DashSeal','BankHeads','BankIntake','BankCylinders','CycleCam','RimHeads','CupArms','GridHeads','GridBarrels','InclinedHeads','RailArms','TubeSection')) and max(pairs.values(),default=0)<.001
    # FreeCAD writes a single product directly, with no assembly wrapper.
    expected=[] if count==1 else [title.encode()]
    expected.extend((k+'  '+v[0]).encode() for k,v in detail.items())
    assert re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/(title+'.step')).read_bytes())==expected,title
    objects,chunks=[json.loads(line.split('push(...')[1][:-2]) for line in (root/'viewer'/(tag+'.js')).read_text().splitlines()[:2]]
    assert len(chunks)==len(objects)==len(detail) and [r['key'] for r in objects]==list(detail)
    for a,blob in zip(objects,chunks):
        supplement=title in ('FrontBay','SpareFit') and a['row']=='S24'
        assert a['number']==('' if supplement or a['key'] in ('AuxGAStand','VacLine11','VacLine13','VacLine14','VacLine15') or a['row']=='P104-47' else (kit_pet if title=='Boge' else study_pet)[a['row']]['number'])
        assert not a['base'] and a['category']=='image reference CAD'
        assert [a[k] for k in ('name','row','color','offset','group')]==detail[a['key']]
        if supplement:
            bridge=next(r for r in read(root/'bom/supplement.json') if r[0]=='S24')
            assert a['key'] in bridge[-1]
        else:
            record=progress[a['row']]
            assert record['state']=='Study' and a['key'] in record['note']
            alternate=a['key'].startswith(('Trough','AssistSeat','TraceArm','NosePanel','NoseSeat')) or a['row']=='P314-03'
            if title=='FrontBay':alternate=not a['key'].startswith('BayBrace')
            if title in ('LampMount','SpareFit','FrontCircuits','SupportDetails','EngineServices','RearConnections','HungExhaust','PumpHardware','HeaterFlow','FuelLoop','AirControls','Ignition','PlugLeads','VacuumUnits','VacuumLines','PlugSeats','SparkPlugs','OilFiller','VaporControl','BreatherPad','BreatherIntake','BankCore','BankHeads','BankIntake','BankExhaust','BankCylinders','BankCooling','BankRods','BankLeads','BankFuel','CycleCam','PressedBox','RimHeads','CupArms','BoxCable','PortHeads','ShaftBench','GridCase','GridBarrels','GridHeads','HeadFix','InclinedCase','InclinedHeads','InclinedGear','InclinedTubes','LinkGear','RailArms','RailBox','ClipSet','TubeSection','PivotBox','PortJoints','HeatShell','PortSection'):
                alternate=record['path']!='cad/ga/'+title+'.step'
                if alternate:assert 'cad/ga/'+title+'.step' in record['note']
            if not alternate:assert record['path']=='cad/ga/'+title+'.step'
        raw=zlib.decompress(base64.b64decode(blob,validate=True))
        assert len(raw)==6*a['count']+a['faces']*(12 if a['wide'] else 6)
        assert max(memoryview(raw)[6*a['count']:].cast('I' if a['wide'] else 'H'))<a['count']
    aux.update(detail)
spark=read(ga_folder/'spark-check.json')
spark_keys=set().union(*(read(ga_folder/(k+'.json')) for k in ('ignition','plugleads','vacuumunits','vacuumlines')))
assert len(spark_keys)==97 and len(spark['context'])==11
assert features(ga_folder/'SparkFit.FCStd')=={k:'Part::Feature' for k in spark_keys|set(spark['context'])}
assert set(spark['replaced'])=={'TBHousing','AuxGADistributor'}
assert max(spark['cross_mm3'].values())<.001
assert spark['conflicts_mm3']=={k:v for k,v in spark['vehicle_mm3'].items() if v>.001}
assert len(spark['vehicle_mm3'])==243
assert set(spark['conflicts_mm3'])=={'DistBody GATinR','DistSeal GATinR','DistShaft GATinR','DistClipF GasReturn',
                                      'HTPlug4 GAFlapGuide','HTSeal1 GATinL','HTSeal2 GATinL','HTSeal3 GATinR','HTSeal4 GATinR'}
assert read(ga_folder/'vacuum-lengths.json')==dict(zip(map(str,range(10,16)),[203.2,609.6,609.6,533.4,431.8,457.2]))
cables=read(ga_folder/'cable-lengths.json')
assert set(cables)=={'coil','1','2','3','4'} and min(cables.values())>0
vacuum=read(ga_folder/'vacuum-exchange.json')
assert set(vacuum)=={'VacuumLines-VacNeck','VacuumLines-VacPlenum'}
for row in vacuum.values():
    assert row['boundary_mm']<.001 and row['centroid_delta_mm']<.001 and row['adaptive_delta_mm3']<.1
# The second trial replaces the two blind heads, their covers and the
# 820 mm return. No vertical boot or lead may survive the substitution.
trial=read(ga_folder/'plug-check.json')
drop={'GAHeadL','GAHeadR','GATinL','GATinR','GasReturn'}|{'HT'+k+str(i) for k in ['Cable','Seal','Plug'] for i in range(1,5)}
assert set(trial['omitted'])==drop
updated=((spark_keys|set(spark['context']))-drop)|set(read(ga_folder/'plugseats.json'))|set(read(ga_folder/'sparkplugs.json'))
assert len(updated)==132 and features(ga_folder/'PlugReview.FCStd')=={k:'Part::Feature' for k in updated}
assert not trial['conflicts_mm3'] and len(trial['trial_mm3'])==166 and len(trial['external_mm3'])==157
assert max([*trial['trial_mm3'].values(),*trial['external_mm3'].values()])<.001
assert min(trial['seats_mm2'].values())>148 and len(trial['seats_mm2'])==4
assert min(trial['gap_mm'].values())>0 and all(trial['gap_mm'][str(i)]==.7 for i in range(1,5))
assert set(read(ga_folder/'spark-lengths.json'))==set('1234')
seat_audit=read(ga_folder/'plug-exchange.json')
assert set(seat_audit)=={'PlugSeats-GASeat'+k for k in ['TinL','TinR','HeadR']}
for row in seat_audit.values():
    assert row['boundary_mm']<.001 and row['centroid_delta_mm']<.001 and row['adaptive_delta_mm3']<.1
tower=read(ga_folder/'filler-check.json')
assert len(tower['external_mm3'])==47 and min(tower['support_mm2'].values())>929
assert tower['conflicts_mm3']=={k:v for k,v in tower['external_mm3'].items() if v>.001}
assert len(tower['conflicts_mm3'])==13 and {k.split()[1] for k in tower['conflicts_mm3']}=={'AuxGADistributor','TBHousing','TBSeal'}
filler=set(read(ga_folder/'oilfiller.json'))|{'RegCaseL','RegCaseR','AuxGADistributor','TBHousing','TBSeal'}
assert features(ga_folder/'FillerFit.FCStd')=={k:'Part::Feature' for k in filler}
assert read(ga_folder/'vapor-lengths.json')==dict(zip('123456',[889,635,101.6,355.6,457.2,762]))
bank_keys=set().union(*(read(ga_folder/(t+'.json')) for t in ('bankcore','bankheads','bankcylinders','bankintake','bankexhaust')))
offsets=read(ga_folder/'bank-offsets.json')
assert len(bank_keys)==16 and len(offsets)==207 and not bank_keys.intersection(offsets)
assert features(ga_folder/'BankFit.FCStd')=={k:'Part::Feature' for k in bank_keys|set(offsets)}
assert offsets['InRunnerL']==-45 and offsets['InRunnerR']==45
bank_script=(root/'viewer/bankcore.js').read_text().splitlines()[2]
assert json.loads(bank_script.removeprefix('const bankOffsets=').removesuffix(';'))==offsets
pairs=read(ga_folder/'bank-fit.json')
assert len(pairs)==629 and max(pairs.values())<.001
assert all(set(k.split())<=bank_keys|set(offsets) for k in pairs)
integration=read(ga_folder/'bank-context.json')
assert len(integration['external_mm3'])==94
assert integration['overlaps_mm3']=={p:v for p,v in integration['external_mm3'].items() if v>.001}
assert len(integration['overlaps_mm3'])==7 and {p.split()[1] for p in integration['overlaps_mm3']}=={'GASeatTinL','GASeatTinR','FlowBranchL'}
bank=read(ga_folder/'bank-check.json')
for k,x in [('LF',1470.75),('RF',1520.75),('LA',1595.25),('RA',1645.25)]:
    assert bank['cylinder_axes_mm'][k]==dict.fromkeys(('pin','case','piston','barrel','head'),x)
    assert bank['runner_axes_mm'][k]==[x+(22.25 if k[-1]=='F' else -22.25)]*4
assert len(bank['seats_mm2'])==14 and min(bank['seats_mm2'].values())>189
assert len(bank['obstruction_mm3'])==11 and not any(bank['obstruction_mm3'].values())
exch=read(ga_folder/'bank-exchange.json')
assert len(exch)==9
for row in exch.values():
    assert row['boundary_mm']<.001 and row['centroid_delta_mm']<.001 and row['adaptive_delta_mm3']<.1
service_parts=set().union(*(read(ga_folder/(t+'.json')) for t in ('bankcooling','bankrods','bankleads','bankfuel')))
service_dx=read(ga_folder/'bank-service-offsets.json')
service_keys=bank_keys|set(offsets)|service_parts|set(service_dx)
assert len(service_parts)==53 and len(service_keys)==582
assert not service_keys.intersection(('FlowBranchL','FlowPipeL','GASeatTinL','GASeatTinR','GasBridge','VacLine12'))
assert features(ga_folder/'BankService.FCStd')=={k:'Part::Feature' for k in service_keys}
script=(root/'viewer/bankcooling.js').read_text().splitlines()[2]
assert json.loads(script.removeprefix('const serviceOffsets=').removesuffix(';'))==service_dx
fit=read(ga_folder/'bank-service-fit.json')
assert len(fit['pairs_mm3'])==1790 and max(fit['pairs_mm3'].values())<.001 and not fit['conflicts_mm3']
assert all(set(k.split())<=service_keys for k in fit['pairs_mm3'])
service=read(ga_folder/'bank-service-check.json')
assert len(service['gap_mm'])==14 and min(service['gap_mm'].values())>=.25
assert len(service['pushrods'])==8 and all(r['center_length_mm']==260 and r['misalignment_mm']<.001 for r in service['pushrods'].values())
assert len(service['leads'])==4 and all(r['water_cap_mm2']>173 and r['cap_wire_mm']<=.05 and r['plug_wire_mm']<=.1 for r in service['leads'].values())
assert len(service['heater_contact_mm2'])==2 and min(service['heater_contact_mm2'].values())>193
assert len(service['blocked_mm3'])==3 and not any(service['blocked_mm3'].values())
assert len(service['shift'])==15 and min(r['clearance_mm'] for r in service['shift'])>6
assert read(ga_folder/'bank-fuel-lengths.json')=={'Bridge':863.6,'Delivery':210,'ToReg':166.5348,'Start':431.8,'Signal':609.6}
assert set(read(ga_folder/'bank-wire-lengths.json'))==set('1234')
exchange=read(ga_folder/'bank-service-exchange.json')
assert set(exchange)=={'BankCooling-GAPathTinR'}
for row in exchange.values():
    assert row['boundary_mm']<.001 and row['centroid_delta_mm']<.001 and row['adaptive_delta_mm3']<.1
# Motion inputs and the two different FreeCAD inspection poses.
import runpy
cycle_math=runpy.run_path(str(ga_folder/'cycle.py'))
cycle_keys=read(ga_folder/'cycle-keys.json')
assert len(set(cycle_keys))==200 and set(cycle_keys)-service_keys=={'GACycleCam'} and 'GACam' not in cycle_keys
assert features(ga_folder/'ValveCycle.FCStd')==dict.fromkeys(cycle_keys,'Part::Feature')
cover_keys={k for k in service_keys if re.fullmatch(r'GA((PathLever|Adjust|Locknut)[IE]AL|RockerShaftAL|CoverL|CorkL)',k)}
assert len(cover_keys)==9 and features(ga_folder/'CycleCover.FCStd')==dict.fromkeys(cover_keys,'Part::Feature')
curves=read(ga_folder/'cycle-traces.json')
events=read(ga_folder/'cycle-events.json')
contacts=read(ga_folder/'cycle-check.json')
cover_hits=read(ga_folder/'cycle-cover.json')
motion_lines=(root/'viewer/cyclecam.js').read_text().splitlines()[2:]
assert len(motion_lines)==3
for line,(var,value) in zip(motion_lines,[('cycleKeys',cycle_keys),('cycleTraces',curves),('cycleCover',cover_hits)]):
    assert json.loads(line.removeprefix('const '+var+'=').removesuffix(';'))==value
assert set(curves)==set(events)=={'IA','IB','EA','EB'}
assert set(contacts)==set(cover_hits)=={k+hand for k in events for hand in 'LR'}
for tag,evt in events.items():
    intake=tag[0]=='I'
    trace=curves[tag]
    assert len(trace)==721 and trace[0]==trace[-1]==[0]*4
    limits=(348,582) if intake else (137,364)
    assert max(abs(a-b) for a,b in zip(limits,evt['check_deg']))<.14
    assert evt['cold_deg'][0]<limits[0]<evt['peak_deg']<limits[1]<evt['cold_deg'][1]
    assert 0<evt['max_contact_offset_mm']<11.6 and evt['min_curvature_radius_mm']>3
    assert abs(max(v[3] for v in trace)-evt['lift_mm'])<.002
    assert 15<evt['rocker_deg']<16.3 and evt['spring_height_mm']>29
    assert 6.48<evt['gap_mm']<7.42
for tag,row in contacts.items():
    # Check the actual slider grid against the independent continuous
    # evaluation, including cylinder phase, the wrap and both lash ramps.
    _,phase,number=cycle_math['order'][tag[1:]]
    assert row['cylinder']==number
    trace=curves[tag[:2]]
    for deg in range(720):
        i=(deg-phase)%720
        exact=cycle_math['lift'](tag,deg+.5)
        interp=[(a+b)/2 for a,b in zip(trace[i],trace[i+1])]
        for a,b,tol in zip(exact,interp,(.0003,.00002,.000001,.004)):
            assert abs(a-b)<tol,(tag,deg,a,b)
    mirror=contacts[tag[:2]+('L' if tag[-1]=='R' else 'R')]
    assert abs(row['rocker_spring_mm']-mirror['rocker_spring_mm'])<.001
    assert abs(events[tag[:2]]['gap_mm']-row['piston_valve_mm'])<.001
    assert row['cold_lash_mm']==(.15 if tag[0]=='I' else .20)
    assert row['retainer_guide_mm']>9 and row['tube_rod_mm']>.5 and row['rocker_spring_mm']>6
    for step in ('opening','maximum','closing'):
        m=row[step]
        assert max(m['adjuster_mm'],m['cam_face_mm'],m['adjuster_overlap_mm3'],m['cam_overlap_mm3'])<.001
        assert abs(m['cup_ball_mm']-.13)<.001 and abs(m['tappet_ball_mm']-.13)<.001
    hit=cover_hits[tag]
    assert hit['cylinder']==row['cylinder'] and hit['peak_overlap_mm3']>14
    lo,hi=hit['first_contact_deg']
    assert 0<hi-lo<.04 and hi<events[tag[:2]]['peak_deg']
fit=read(ga_folder/'cycle-fit.json')
assert len(fit['overlap'])==370 and max(fit['overlap'].values())<.001
for tag in ('IAL','IBL','EAL','EBL'):
    clashes={k:v for k,v in fit[tag].items() if v>.001}
    assert len(clashes)==1 and abs(clashes['GAPathLever'+tag+' GACoverL']-cover_hits[tag]['peak_overlap_mm3'])<.001
box_parts=set().union(*(read(ga_folder/(t+'.json')) for t in ('pressedbox','cuparms','rimheads')))
def replaced_box(k):
    return k.replace('FormLever','PathLever').replace('FormHead','OffsetHead').replace('Form','')
stock_box={replaced_box(k) for k in box_parts}
assert len(box_parts)==16 and stock_box<=service_keys
box_keys=service_keys-stock_box-{'GACam'}|box_parts|{'GACycleCam'}
assert len(box_keys)==582 and features(ga_folder/'BoxFit.FCStd')==dict.fromkeys(box_keys,'Part::Feature')
seating=read(ga_folder/'box-fit.json')
assert len(seating['pairs_mm3'])==588 and max(seating['pairs_mm3'].values())<.001
for hand in 'LR':
    area=seating['contact_mm2']
    assert abs(area['Head'+hand]-area['land'+hand])<.001 and area['Cover'+hand]>5497
    assert area['Head'+hand+'_unsupported']==area['Cover'+hand+'_unsupported']==0
for table in ['box-valves','box-motion']:
    limits=read(ga_folder/(table+'.json'))
    assert set(limits)==set(contacts)
    for tag,m in limits.items():
        assert abs(m['max_rad']*180/3.14159265359-events[tag[:2]]['rocker_deg'])<.00001
        last=0
        for a,b,mid,gap,low in m['intervals']:
            assert a==last and b>a and mid==(a+b)/2
            assert abs(low-(gap-m['speed_bound']*(b-a)/2))<1.e-8 and low>.001
            last=b
        assert last==m['max_rad'] and min(r[-1] for r in m['intervals'])==m['lower_mm']
        if table=='box-motion':
            samples={row['angle_rad']:row['gap_mm'] for row in m['samples']}
            assert min(samples[0.]['Head'],samples[last]['Head'])>.06
            for _,_,mid,gap,_ in m['intervals']:
                assert min(samples[mid].values())==gap
            assert min(g['Cover'] for g in samples.values())>2.9 and min(g['Cork'] for g in samples.values())>2.7
witness=read(ga_folder/'box-witness.json')
motion=read(ga_folder/'box-motion.json')
assert set(witness)==set(motion)
for tag,distances in witness.items():
    assert set(distances)=={'Cover','Cork','Head'}
    for key,w in distances.items():
        near=min(motion[tag]['samples'],key=lambda row:row['gap_mm'][key])
        assert w['angle_rad']==near['angle_rad'] and abs(w['gap_mm']-near['gap_mm'][key])<1e-6
        assert w['moving'].endswith(tag) and len(w['moving_xyz_mm'])==len(w['fixed_xyz_mm'])==3
        assert abs(sum((x-y)**2 for x,y in zip(w['moving_xyz_mm'],w['fixed_xyz_mm']))**.5-w['gap_mm'])<1e-6
    if tag.startswith('EB'):
        assert distances['Head']['moving']=='GAPathPush'+tag
        assert all(distances[k]['moving']=='GAFormLever'+tag for k in ('Cover','Cork'))
box_check=read(ga_folder/'box-check.json')
assert set(box_check)==set(contacts)
for tag,d in box_check.items():
    assert d['piston_valve_mm']==contacts[tag]['piston_valve_mm'] and d['tube_rod_mm']>.5
    for mark in ('opening','maximum','closing'):
        rec=d[mark]
        assert abs(rec['cup_ball_mm']-.13)<.001 and max(rec['cam_face_mm'],rec['adjuster_mm'],rec['adjuster_overlap_mm3'],rec['cam_overlap_mm3'])<.001
checks=read(ga_folder/'box-train.json')
assert len(checks)==144 and min(v[0] for v in checks.values())>.069 and not any(v[1] for v in checks.values())
rim_step=read(ga_folder/'box-exchange.json')
assert set(rim_step)=={'RimHeads-GAFormHeadR'}
for audit in rim_step.values():
    assert audit['adaptive_delta_mm3']<.1 and audit['centroid_delta_mm']<.001 and audit['boundary_mm']<.001
context=read(ga_folder/'box-context.json')
assert len(context['replaced'])==72 and len(context['pairs_mm3'])==242 and len(context['conflicts_mm3'])==6
prior_line=(root/'viewer/boxcable.js').read_text().splitlines()[2]
assert prior_line=='const priorBankParts='+json.dumps(context['replaced'],separators=(',',':'))+';'
discard=service_keys|set(context['replaced'])|{'GAStatWire','GAStatWheel','GAStatBolt','GAStatSeal'}
retained=set(features(ga_folder/'InductionDrive.FCStd'))-discard
installed=retained|box_keys|set(read(ga_folder/'boxcable.json'))
assert len(retained)==634 and len(installed)==1220 and features(ga_folder/'BoxDrive.FCStd')==dict.fromkeys(installed,'Part::Feature')
parked=read(ga_folder/'box-installed.json')
assert parked['crank_deg']==180 and parked['gaps_mm']['GAOffsetBarrelLF']>1.2
assert parked['unphased_mm3']==read(ga_folder/'box-drive-check.json')['conflicts_mm3']
assert set(parked['unphased_mm3'])=={'GACycleCam GAPumpDrive'} and min(parked['pump_clearances_mm'].values())>=.13
assert not parked['conflicts_mm3'] and len(parked['pairs_mm3'])==67 and max(parked['pairs_mm3'].values())<.001
port_parts=set(read(ga_folder/'portheads.json'))
port_keys=(box_keys-{k.replace('PortHead','FormHead').replace('PortGuide','Guide') for k in port_parts})|port_parts
assert len(port_keys)==582 and features(ga_folder/'PortFit.FCStd')==dict.fromkeys(port_keys,'Part::Feature')
port_exchange=read(ga_folder/'port-exchange.json')
assert set(port_exchange)=={'PortHeads-GAPortHead'+s for s in 'LR'}
for r in port_exchange.values():
    assert r['adaptive_delta_mm3']<.1 and r['centroid_delta_mm']<.001 and r['boundary_mm']<.001
port_fit=read(ga_folder/'port-fit.json')
assert len(port_fit['pairs_mm3'])==214 and max(port_fit['pairs_mm3'].values())<.001
assert all(v['contact_mm2']>5481 and not v['unbacked_band_mm2'] for v in port_fit['seats'].values())
port_pull=read(ga_folder/'port-pull.json')
assert (root/'viewer/portheads.js').read_text().splitlines()[2]=='const tubePull='+json.dumps(port_pull,separators=(',',':'))+';'
port_motion=read(ga_folder/'port-motion.json')
port_witness=read(ga_folder/'port-witness.json')
port_rods=read(ga_folder/'port-rods.json')
port_check=read(ga_folder/'port-check.json')
assert set(port_fit['gauges'])==set(port_pull)==set(port_motion)==set(port_witness)==set(port_check)==set(port_rods)==set(contacts)
for tag,r in port_motion.items():
    g=port_fit['gauges'][tag]
    assert g['gap_mm']>.139 and g['old_mm3']>1600 and g['new_mm3']<.001
    assert bool(g['installed_obstructions_mm3'])==(tag[0]=='E')
    a=port_pull[tag]
    assert abs(sum(t*t for t in a['axis'])-1)<1.e-8 and a['axis'][1]*(1 if tag[2]=='R' else -1)>.97
    assert not a['conflicts_mm3']['0']
    for delta in ['65','75']:
        hits=a['conflicts_mm3'][delta]
        assert len(hits)==int(tag[0]=='E')
        if hits:assert next(iter(hits))=='GAPathTube'+tag+' GANut'+('1' if tag[1]=='A' else '7')+tag[2]
    assert port_check[tag]['piston_valve_mm']==box_check[tag]['piston_valve_mm']
    assert port_check[tag]['retainer_guide_mm']>9.5
    if tag.startswith('EB'):assert abs(port_rods[tag]['peak']['gap_mm']-5.82221)<.0001
    assert r['max_rad']==motion[tag]['max_rad'] and r['lower_mm']>.001
    samples={v['angle_rad']:v['gap_mm'] for v in r['samples']}
    prev=0
    for lo,hi,mid,d,lower in r['intervals']:
        assert prev==lo and mid==(lo+hi)/2 and d==min(samples[mid].values())
        assert abs(lower-(d-r['speed_bound']*(hi-lo)/2))<1.e-8 and lower>.001
        prev=hi
    assert prev==r['max_rad'] and r['lower_mm']==min(row[-1] for row in r['intervals'])
    for name,threshold in [('Head',.5),('Cover',2.9),('Cork',2.7)]:
        d=min(v[name] for v in samples.values())
        assert d>threshold and abs(port_witness[tag][name]['gap_mm']-d)<1.e-6
shaft_trial=read(ga_folder/'shaft-position.json')
assert shaft_trial['trial_pitch_mm']==round(shaft_trial['estimated_pitch_mm'])==89
assert shaft_trial['two_px_range_mm'][0]>86 and shaft_trial['two_px_range_mm'][1]<92
assert len(shaft_trial['pairs_mm3'])==156 and len(shaft_trial['conflicts_mm3'])==16
assert {k:v for k,v in shaft_trial['pairs_mm3'].items() if v>.001}==shaft_trial['conflicts_mm3']
assert all(re.fullmatch(r'GABenchStud[AB][12][LR] GA(Nut|Washer)[1357][LR]',k) for k in shaft_trial['conflicts_mm3'])
# Alternate head grid. Keep the static reference separate from the timed engine.
grid_parts=set().union(*(read(ga_folder/(k+'.json')) for k in ('gridcase','gridbarrels','gridheads','headfix','shaftbench')))
grid_parts.update(k for k in port_parts if 'Guide' in k)
grid_parts.update(k for k in read(ga_folder/'bankrods.json') if k.startswith(('GAPathTube','GAPathSeal')))
grid=read(ga_folder/'grid-fit.json')
assert grid['parts']==len(grid_parts)==124 and grid['shift_mm']==9
assert features(ga_folder/'GridFit.FCStd')=={k:'Part::Feature' for k in grid_parts}
assert len(grid['pairs_mm3'])==152 and max(grid['pairs_mm3'].values())<.001
assert len(grid['bearing'])==40
for k,r in grid['bearing'].items():
    ratio=r['bearing_mm2']/r['face_mm2']
    assert (.999 if 'Nut' in k else .83 if 'Washer' in k else .62)<ratio<1.001
clashes=[k for k,v in grid['valve_pairs_mm3'].items() if v>.001]
assert len(clashes)==14 and all(re.fullmatch(r'GA(Spring|Retainer)[IE][AB][LR] GABenchShaft[AB][LR]',k) for k in clashes)
limits=read(ga_folder/'grid-limits.json')
assert -.009<limits['interval_mm']==limits['max_z_from_retainer_mm']-limits['min_z_from_washer_mm']<0
cap_trace=read(ga_folder/'grid-cycle.json')
assert set(cap_trace)==set(port_pull)
for tag,row in cap_trace.items():
    assert row['witness_at_360'] and 609<=row['overlap_samples']<=624
    assert row['overlap_samples']==sum(hi-lo+1 for lo,hi in row['witness_spans_deg'])
    assert any(lo<=360<=hi for lo,hi in row['witness_spans_deg'])
grid_exchange=read(ga_folder/'grid-exchange.json')
assert {'GridHeads-GAGridHead'+s for s in 'LR'}<=set(grid_exchange)
for r in grid_exchange.values():
    assert r['adaptive_delta_mm3']<.1 and r['centroid_delta_mm']<.001 and r['boundary_mm']<.001
photo=read(ga_folder/'grid-photo.json')
assert len(photo)==3 and all(len(r['centers_px'])==8 and r['offset_rms_px']<r['rectangular_rms_px'] for r in photo.values())
gauge=read(ga_folder/'grid-gauge.json')
service_grid=read(ga_folder/'grid-service.json')
assert len(service_grid['bench'])==16 and len(service_grid['old'])==4
travel_grid=read(ga_folder/'grid-travel.json')
assert set(gauge)==set(service_grid['pull'])==set(travel_grid)==set(port_pull)
assert (root/'viewer/headfix.js').read_text().splitlines()[2]=='const gridPull='+json.dumps(travel_grid,separators=(',',':'))+';'
for tag,row in travel_grid.items():
    assert gauge[tag]['casting_mm']>.139 and gauge[tag]['studs_mm']>.34
    assert abs(row['axis_distance_mm']-15.51-row['outer_bound_mm'])<1e-6
    assert abs(row['axis_distance_mm']-14.1-row['metal_bound_mm'])<1e-6
    sample=row['poses_mm3']
    assert all(sample[k]==v=={} for k,v in service_grid['pull'][tag]['positions_mm3'].items())
    assert set(map(str,[*range(0,70,5),75,269]))<=set(sample)
    if tag.startswith('E'):
        assert row['metal_bound_mm']<0 and service_grid['pull'][tag]['gauge_mm3']>83
        assert all(any(k.startswith('GAPath'+stem+tag) for k in sample['25']) for stem in ('Tube','SealOuter'))
    else:
        assert row['outer_bound_mm']>1.1 and not any(sample.values())
# Inclined Type 4 section trial. Do not count alternate assemblies as new PET rows.
sloped_parts=set().union(*(read(ga_folder/(k+'.json')) for k in
    ('inclinedheads','inclinedcase','inclinedgear','inclinedtubes','shaftbench','headfix','gridbarrels')))
sloped_parts.update(k for k in read(ga_folder/'pressedbox.json') if 'Bail' not in k)
sloped=read(ga_folder/'inclined-fit.json')
assert sloped['parts']==len(sloped_parts)==184
assert features(ga_folder/'InclinedFit.FCStd')=={k:'Part::Feature' for k in sloped_parts}
assert sloped['pivot_z_mm']==-64 and sloped['ball_z_mm']==-91 and sloped['angle_deg']==12.5
assert len(sloped['pairs_mm3'])==346 and max(sloped['pairs_mm3'].values())<.001
assert len(sloped['bearing'])==26
for k,r in sloped['bearing'].items():
    assert (.99999 if 'Cork' in k else .88 if 'Washer' in k else .76)<r['bearing_mm2']/r['face_mm2']<1.001
tilt_exchange=read(ga_folder/'inclined-exchange.json')
assert {'InclinedHeads-GASlopeHead'+s for s in 'LR'}<=set(tilt_exchange)
for r in tilt_exchange.values():
    assert r['adaptive_delta_mm3']<.1 and r['centroid_delta_mm']<.001 and r['boundary_mm']<.001
trace=read(ga_folder/'inclined-trace.json')
assert set(trace)=={'left','right'}
for sign,key in [(-1,'left'),(1,'right')]:
    pts=trace[key]['trace_px']
    assert len(pts)==40 and 12.6<trace[key]['down_deg']<12.8
    mean=sum(x for x,y in pts)/len(pts)
    gradient=sum((x-mean)*y for x,y in pts)/sum((x-mean)**2 for x,y in pts)
    assert abs(math.degrees(math.atan(sign*gradient))-trace[key]['down_deg'])<1e-7
sloped_pull=read(ga_folder/'inclined-service.json')
sloped_cycle=read(ga_folder/'inclined-cycle.json')
sloped_piston=read(ga_folder/'inclined-piston.json')
sloped_stroke=read(ga_folder/'inclined-stroke.json')
assert set(sloped_stroke)==set(sloped_piston)
for r in sloped_stroke.values():
    assert r['disc_head_mm3']==r['disc_barrel_mm3']==0
    for point in (r['half'],r['peak']):
        assert point['retainer_guide_mm']>9.6 and point['head_mm3']==point['seat_mm3']==point['guide_mm3']==0
assert set(sloped_cycle)==set(sloped_pull)==set(sloped_piston)==set(port_pull)
display={k:sloped[k] for k in ('shaft_shift_mm','rail_shift_mm','angle_deg','face_z_mm')}
display['pull']=sloped_pull
assert (root/'viewer/inclinedheads.js').read_text().splitlines()[2]=='const slopeData='+json.dumps(display,separators=(',',':'))+';'
for tag,r in sloped_cycle.items():
    assert r['angles']==720 and 9<r['peak_mm']<10 and r['radius_mm']==17.1
    assert r['support']['radial_margin_mm']>8.24 and r['head_hardware']['radial_margin_mm']>3.09
    assert len(r['retainer_to_shaft_mm'])==3 and min(r['retainer_to_shaft_mm'].values())>11.36
    p=sloped_piston[tag]
    assert p['overlap_mm3']==0 and 2.13<p['refined_plane_gap_mm']<=p['solid_gap_mm']
    assert abs(p['sampled_plane_gap_mm']-p['refined_plane_gap_mm'])<.001
    t=sloped_pull[tag]
    assert t['fastener_bound_mm']>27.7 and t['gauge_mm3']>1600
    assert t['Tube']['overlap_mm3']>300 and t['SealOuter']['overlap_mm3']>120
    assert abs((t['SealOuter']['pull_mm']-t['Tube']['pull_mm'])-2.55)<1e-6
linked_set=read(ga_folder/'linkgear.json')
assert len(linked_set)==36 and not set(linked_set)&sloped_parts
assert features(ga_folder/'LinkFit.FCStd')=={k:'Part::Feature' for k in sloped_parts|set(linked_set)}
link_exchange=read(ga_folder/'link-exchange.json')
assert set(link_exchange)==set(linked_set)
assert all(v['valid'] and v['volume_delta_mm3']<.1 and v['centroid_delta_mm']<.001 for v in link_exchange.values())
rail_test=read(ga_folder/'link-rail.json')
assert [r['drop_mm'] for r in rail_test]==[0,1,2,3]
for i,r in enumerate(rail_test):
    assert len(r['checks'])==12 and abs(r['bearing_mm2']/r['face_mm2']-(1-.09656*i))<.0001
    if i:assert all(gap>.18 and overlap==0 for gap,overlap in r['checks'].values())
    else:assert max(v[1] for v in r['checks'].values())>10
link_fit=read(ga_folder/'link-fit.json')
assert len(link_fit)==170 and max(link_fit.values())<.001
events=read(ga_folder/'link-events.json')
linked_traces=read(ga_folder/'link-traces.json')
contacts=read(ga_folder/'link-contact.json')
assert set(events)==set(linked_traces)==set(contacts)=={'IA','IB','EA','EB'}
for key,event in events.items():
    curve=linked_traces[key]
    assert event['samples']==2881 and len(curve)==721 and curve[0]==curve[-1]==[0]*4
    assert max(event['max_stem_offset_mm'],event['max_crown_offset_mm'])<1.75
    assert abs(max(p[3] for p in curve)-event['lift_mm'])<.001 and 9<event['lift_mm']<10.25
    assert len(contacts[key])==17 and not contacts[key][0][1]
    assert all(0<=p[1]<=math.radians(event['rock_deg'])+1.e-8 and p[3]>=0 for p in curve)
link_motion=read(ga_folder/'link-check.json')
link_stroke=read(ga_folder/'link-stroke.json')
link_sweep=read(ga_folder/'link-sweep.json')
assert set(link_motion)==set(link_stroke)==set(link_sweep)==set(sloped_stroke)
for tag,r in link_motion.items():
    assert r['piston_mm3']==0 and r['piston_gap_mm']>=r['plane_gap_mm']>2.19
    for phase in ('rest','opening','peak','closing'):
        d=r[phase]
        assert all(v[1]==0 for v in d.values()) and d['tube'][0]>1.89 and d['guide'][0]>9.3
        assert abs(d['cup'][0]-.13)<.0001
        assert abs(d['contact'][0]-(events[tag[:2]]['cold_mm'] if phase=='rest' else 0))<.0001
    sweep=link_sweep[tag]
    assert sweep['samples'][0][1]>0 and sweep['samples'][-1][2]>0
    assert abs(sweep['samples'][-1][2]-contacts[tag[:2]][-1][1]['Cover'])<.0001
    study=link_stroke[tag]
    assert study['disc_barrel_mm3']==study['disc_head_mm3']==0
    for pose in (study['half'],study['peak']):
        assert pose['guide_mm3']==pose['seat_mm3']==pose['head_mm3']==0 and pose['retainer_guide_mm']>9.3
link_pull=read(ga_folder/'link-service.json')
assert [r['mm'] for r in link_pull if not r['hits']]==[0,15,70,104]
assert [r['mm'] for r in link_pull if r['hits']]==[19,22,26,30,40]
for r in link_pull:
    assert abs(math.hypot(*r['shift'])-r['mm'])<1.e-7
    assert abs(r['joint'][1]-math.sin(math.radians(r['deg'])))<1.e-8
    assert set(r['hits'])=={k.split()[0] for k,v in r['checks'].items() if v[1]>1.e-5}
rail_castings=read(ga_folder/'railbox.json')
rail_arms=read(ga_folder/'railarms.json')
rail_original={k for k in sloped_parts|set(linked_set) if not k.startswith(('GASlopeHead','GAForm','GALinkArm'))}
rail_parts=rail_original|set(rail_castings)|set(rail_arms)
assert len(rail_parts)==220
assert features(ga_folder/'RailFit.FCStd')=={k:'Part::Feature' for k in rail_parts}
rail_fit=read(ga_folder/'rail-fit.json')
assert len(rail_fit['pairs_mm3'])==442 and max(rail_fit['pairs_mm3'].values())<.001
for row in rail_fit['support'].values():
    assert all(.96<r['bearing_mm2']/r['face_mm2']<.98 for r in row.values())
rail_trace=read(ga_folder/'rail-trace.json')
assert 7.84<rail_trace['gasket']['band_mm'][1]<7.85
assert 1.7<rail_trace['heads']['AA']['mean_mm']<1.9 and 3<rail_trace['heads']['AMC']['mean_mm']<3.2
rail_export=read(ga_folder/'rail-exchange.json')
assert set(rail_export)=={'RailBox-GARailHeadL','RailBox-GARailHeadR'}
for r in rail_export.values():
    assert r['adaptive_delta_mm3']<.001 and r['boundary_mm']<.001 and r['centroid_delta_mm']<.001
rail_motion=read(ga_folder/'rail-sweep.json')
rail_limits=read(ga_folder/'rail-limits.json')
assert set(rail_motion)==set(rail_limits)==set(link_motion)
assert read(ga_folder/'rail-check.json')==link_motion
for tag,r in rail_motion.items():
    assert abs(r['peak_rad']-link_sweep[tag]['peak_rad'])<1.e-9
    assert all(v[1]>.31 and v[2]==0 for v in r['samples'])
    bounds=r['bounds']
    assert bounds[0][0]==0 and bounds[-1][1]==r['peak_rad']
    assert all(a[1]==b[0] for a,b in zip(bounds,bounds[1:]))
    assert min(x[-1] for x in bounds)==r['lower_mm']>.04
    distances={angle:d for angle,d,overlap in r['samples']}
    for lo,hi,mid,d,lower in bounds:
        assert mid==(lo+hi)/2 and distances[mid]==d and abs(d-r['radius_mm']*(hi-lo)/2-lower)<1.e-8
    assert rail_limits[tag]['Cork'][0]>.24 and rail_limits[tag]['Cover'][0]>1.3
    assert all(gap>.09 and overlap==0 for gap,overlap in rail_limits[tag].values())
rail_service=read(ga_folder/'rail-service.json')
assert [r['mm'] for r in rail_service if r['hits']]==[22,26,30,40]
assert len(rail_service)==len(link_pull)
for new,old in zip(rail_service,link_pull):
    assert new['joint']==old['joint'] and new['shift']==old['shift']
    assert set(new['hits'])=={k.split()[0] for k,v in new['checks'].items() if v[1]>1.e-5}
rail_detail=read(ga_folder/'rail-detail.json')
assert .31<rail_detail['EB'][-1]['arm_cover_mm']<.32 and min(rail_detail['projected'].values())>0
for k in ('GASlopeHeadR','GAFormCoverR'):
    assert abs(rail_detail['strip'][k]-rail_detail['strip']['area_mm2'])<.001
# GA retainer contacts, complete stroke ranges and tube service path.
clip_set=read(ga_folder/'clipset.json')
clip_parts={k for k in rail_parts if not k.startswith('GABenchBlock')}|set(clip_set)
assert len(clip_parts)==224 and features(ga_folder/'ClipFit.FCStd')=={k:'Part::Feature' for k in clip_parts}
clip_fit=read(ga_folder/'clip-fit.json')
assert len(clip_fit['pairs_mm3'])==202 and max(clip_fit['pairs_mm3'].values())<.001
clip_bail=read(ga_folder/'clip-bail.json')
for hand in 'RL':
    fit=clip_fit['contact'][hand]
    contacts={k for k in clip_parts if k.endswith(hand) and k.startswith(('GAClipBlock','GASlopeTube'))}
    assert set(fit['spring_mm'])==contacts and len(contacts)==8 and max(fit['spring_mm'].values())<1.e-6
    assert abs(fit['pin_radial_mm']-.2)<1.e-6 and fit['bail_mm']<1.e-6
    seats=clip_bail[hand]['contacts']
    assert len(seats)==2 and all(abs(c['pin_mm']-.2)<1.e-6 and c['seat_mm']<1.e-6 for c in seats)
    poses=clip_bail[hand]['poses']
    assert [p['deg'] for p in poses]==[0,1,3,8,15,25,40,60,80]
    assert poses[1]['cover_mm3']>230 and all(max(v for k,v in p.items() if k.endswith('_mm3'))>.001 for p in poses[1:])
    assert not any(poses[0].values())
clip_sweep=read(ga_folder/'clip-sweep.json')
assert set(clip_sweep)==set(rail_motion)
for tag,results in clip_sweep.items():
    for kind in ('arm','rod'):
        r=results[kind]
        speed=rail_motion[tag]['radius_mm'] if kind=='arm' else 55
        intervals=r['intervals']
        assert abs(speed-r['speed'])<1.e-8 and intervals[0][0]==0
        assert abs(intervals[-1][1]-rail_motion[tag]['peak_rad'])<1.e-9
        assert all(a[1]==b[0] for a,b in zip(intervals,intervals[1:]))
        assert min(row[-1] for row in intervals)==r['lower_mm']>0
        assert all(a<b and abs(d-speed*(b-a)/2-lower)<1.e-8 for a,b,d,lower in intervals)
clip_path=read(ga_folder/'clip-path.json')
assert clip_path['tube']=='IAR' and clip_path['outside_mm3']==dict(Tube=0,SealInner=0,SealOuter=0)
obstacles=set(clip_path['obstacles'])
assert len(obstacles)==65 and {'GASlopeCaseR','GARailHeadR'}<=obstacles<=clip_parts
assert len(clip_path['bands'])==7 and len(clip_path['samples'])==73
steps=clip_path['stages']
assert len(steps)==9 and steps[0]['start'][0]==0 and steps[-1]['end'][0]==245
assert all(a['end']==b['start'] for a,b in zip(steps,steps[1:]))
for i,step in enumerate(steps):
    assert step['axial']==(step['start'][1:]==step['end'][1:])
    assert min(t[-1] for t in step['checks'])==step['lower_mm']>0
    clip_interval_ends={}
    for j,k,a,b,speed,d,lower in step['checks']:
        assert 0<=j<7 and k in obstacles and clip_interval_ends.get((j,k),0)==a<b<=1
        assert abs(d-speed*(b-a)/2-lower)<1.e-9 and (speed==0)==step['axial']
        clip_interval_ends[j,k]=b
    assert set(clip_interval_ends.values())=={1}
    for offset,end in enumerate(('start','end')):
        p=clip_path['samples'][(i+offset)*8]
        assert [p['mm'],p['deg'],p['dx']]==[step[end][j] for j in (0,1,3)]
clip_js=(root/'viewer/clipset.js').read_text(encoding='utf8').splitlines()
for var,values in [('clipPath',clip_path['samples']),('clipBail',clip_bail['L']['poses'])]:
    if var=='clipBail':values=[dict(p,hits=['GAClipBailL'] if p['deg'] else []) for p in values]
    assert 'const '+var+'='+json.dumps(values,separators=(',',':'))+';' in clip_js
# Revised wire pivots and service interference. Keep the failed cases reproducible.
pivot_box=read(ga_folder/'pivotbox.json')
pivot_items={k for k in clip_parts if not k.startswith(('GAClipBail','GARailHead'))}|set(pivot_box)
pivot_fit=read(ga_folder/'pivot-fit.json')
assert len(pivot_items)==224 and features(ga_folder/'PivotFit.FCStd')=={k:'Part::Feature' for k in pivot_items}
assert len(pivot_fit['seated_mm3'])==192 and max(pivot_fit['seated_mm3'].values())<.001
assert len(pivot_fit['service_mm3'])==139
conflicts={k for k,v in pivot_fit['service_mm3'].items() if v>.001}
assert len(conflicts)==19 and 'GAPivotBailL HXElbowL' in conflicts
access_parts=set(pivot_fit['context'])|{k for k in pivot_items if k.startswith(('GAPivotHead','GASlopeCase','GASlopeTube','GASlopeSeal'))}
assert len(access_parts)==60 and features(ga_folder/'TubeAccess.FCStd')=={k:'Part::Feature' for k in access_parts}
exchange=read(ga_folder/'pivot-exchange.json')
assert set(exchange)=={'PivotBox-GAPivotHeadL','PivotBox-GAPivotHeadR'}
assert all(max(r[k] for k in ('boundary_mm','adaptive_delta_mm3','centroid_delta_mm'))<.001 for r in exchange.values())
pivot_motion=read(ga_folder/'pivot-motion.json')
assert pivot_motion['metrics']['convergence_mm_per_mm']<1.e-5
for h,report in pivot_motion['banks'].items():
    assert len(report['contacts'])==2 and all(c['seat_mm']<1.e-6 and abs(c['pin_mm']-.2)<1.e-6 for c in report['contacts'])
    poses=report['poses']
    assert len(poses)==20 and poses[0]['deg']==0 and poses[-1]['deg']==90
    assert max(p['lift_mm'] for p in poses)==10.5 and poses[1]['rigid_cover_mm3']>86
    assert max(max(p['overlap_mm3'].values()) for p in poses)==0
    assert all(abs(p['pin_slide_mm'])<1 and abs(p['length_change_mm'])<1.e-6 for p in poses)
    assert min(p['deg'] for p in poses if p['service_mm3'].get('GAOffsetHXUpper'+h,0)>.001)==55
    assert (poses[0]['service_mm3'].get('HXElbow'+h,0)>.001)==(h=='L')
assert set(pivot_motion['banks'])=={'R','L'}
pivot_browser=(root/'viewer/pivotbox.js').read_text(encoding='utf8').splitlines()
def pivot_variable(name):
    prefix='const '+name+'='
    return json.loads(next(line[len(prefix):-1] for line in pivot_browser if line.startswith(prefix)))
assert pivot_variable('pivotPoses')==pivot_motion['banks']['L']['poses']
assert pivot_variable('accessContext')==pivot_fit['context']
flex_meshes=pivot_variable('pivotMeshes')
assert {float(k) for k in flex_meshes}=={p['lift_mm'] for p in poses if p['lift_mm']}
for mesh in flex_meshes.values():
    raw=zlib.decompress(base64.b64decode(mesh['payload'],validate=True))
    assert len(raw)==6*(mesh['count']+mesh['faces']) and min(mesh['span'])>0
    assert max(i for i, in struct.iter_unpack('<H',raw[6*mesh['count']:]))<mesh['count']
witness=read(ga_folder/'access-witness.json')
access_browser=pivot_variable('accessTrials')
assert set(witness)==set(access_browser)==set(clip_sweep)
for tag,samples in witness.items():
    route=read(ga_folder/('access-'+tag+'.json'))
    assert route['tube']==tag and route['outside_mm3']==clip_path['outside_mm3']
    assert len(route['samples'])==73 and len(route['stages'])==9 and route['samples'][-1]['mm']==245
    assert len(set(route['obstacles']))==81 and set(route['obstacles'])<=pivot_items|access_parts
    assert {k for k in pivot_fit['context'] if k.endswith(tag[-1])}<=set(route['obstacles'])
    assert len(samples)==len(access_browser[tag])==11 and samples[0]['sample']==0 and samples[-1]['sample']==72
    assert (max(samples[0]['checks_mm3'].values())>.001)==(tag[1]=='B')
    assert any(p['hits'] for p in access_browser[tag])
    for r,b in zip(samples,access_browser[tag]):
        hits={k for pair,v in r['checks_mm3'].items() if v>.001 for k in pair.split()}
        assert b==dict(route['samples'][r['sample']],hits=sorted(hits))
        assert all('GASlope'+stem+tag+' GAPivotHead'+tag[-1] in r['checks_mm3'] for stem in ('Tube','SealInner','SealOuter'))
    for step in route['stages']:
        assert min(r[-1] for r in step['checks'])==step['lower_mm']
        for j,k,a,b,speed,d,bound in step['checks']:
            assert 0<=j<7 and k in route['obstacles'] and 0<=a<b<=1 and abs(d-speed*(b-a)/2-bound)<1.e-8
# The thermal fixture is a comparison in the GA frame. No old flanges or bails
# from the installed engine should be counted a second time.
thermal_fit=read(ga_folder/'thermal-fit.json')
thermal_new=set(read(ga_folder/'portjoints.json'))|set(read(ga_folder/'heatshell.json'))
thermal_items={k for k in pivot_items if not k.startswith('GAPivotHead')}|thermal_new|set(thermal_fit['kept'])
assert len(thermal_items)==258 and features(ga_folder/'ThermalFit.FCStd')=={k:'Part::Feature' for k in thermal_items}
assert len(thermal_fit['pairs_mm3'])==324 and not thermal_fit['conflicts_mm3']
assert max(thermal_fit['pairs_mm3'].values())<.001
thermal_seats=read(ga_folder/'thermal-seats.json')
assert set(thermal_seats)==set(thermal_fit['seats'])=={'AL','AR','BL','BR'}
for pos,r in thermal_seats.items():
    seat=thermal_fit['seats'][pos]
    assert seat['size_mm']==[37,43,2] and abs(r['ring_mm2']-math.pi*(18.5*21.5-15*18))<.001
    assert abs(seat['head_mm2']-r['land_mm2'])<.001 and abs(seat['pipe_mm2']-r['pipe_mm2'])<.001
    assert 210<r['backed_mm2']<215<r['pipe_mm2']<r['land_mm2']<r['ring_mm2']
    assert len(r['tracks_mm'])==9 and all(0<c<b-1 for a,b,c in r['tracks_mm'])
thermal_exchange=read(ga_folder/'thermal-exchange.json')
assert set(thermal_exchange)=={k+h for k in ('PortJoints-GAThermHead','HeatShell-GAThermElbow') for h in 'LR'}
assert all(max(r[k] for k in ('boundary_mm','adaptive_delta_mm3','centroid_delta_mm'))<.001 for r in thermal_exchange.values())
thermal_js=(root/'viewer/portjoints.js').read_text(encoding='utf8').splitlines()
def thermal_variable(name):
    prefix='const '+name+'='
    return json.loads(next(line[len(prefix):-1] for line in thermal_js if line.startswith(prefix)))
thermal_bails=read(ga_folder/'thermal-release.json')
assert thermal_variable('thermalBails')==thermal_bails and thermal_variable('thermalFixed')==thermal_fit['kept']
for h,angle in [('L',26),('R',60)]:
    poses=thermal_bails[h]
    assert len(poses)==20 and next(p['deg'] for p in poses if p['hits'])==angle
    # Detach the heater elbow and connecting pipe without changing the prescribed motion.
    loose={'GAThermElbow'+h,'GAPathPipe'+h,'FlowPipe'+h}
    first=next(p for p in poses if set(p['hits'])-loose)
    assert first['deg']==(55 if h=='L' else 60) and set(first['hits'])-loose=={'GAThermUpper'+h}
    assert next(p['deg'] for p in poses if 'GAThermPipeA'+h in p['hits'])==80
    for p,old in zip(poses,pivot_motion['banks'][h]['poses']):
        assert (p['deg'],p['lift_mm'])==(old['deg'],old['lift_mm'])
        assert set(p['checks_mm3'])<=thermal_items and p['hits']==[k for k,v in p['checks_mm3'].items() if v>.001]
        assert not any(k.startswith(('GARail','GAThermHead')) for k in p['hits'])
thermal_stroke=read(ga_folder/'thermal-stroke.json')
thermal_cross=read(ga_folder/'thermal-crossing.json')
thermal_moves=thermal_variable('thermalPulls')
assert set(thermal_stroke)==set(thermal_cross)==set(thermal_moves)==set(rail_motion)
for tag,r in thermal_stroke.items():
    assert r['peak_rad']==rail_motion[tag]['peak_rad'] and min(a[-1] for a in r['bounds'])==r['lower_mm']>.04
    assert r['bounds'][0][0]==0 and r['bounds'][-1][1]==r['peak_rad']
    assert all(a[1]==b[0] for a,b in zip(r['bounds'],r['bounds'][1:]))
    assert all(d>.31 and v==0 for a,d,v in r['samples'])
    route=read(ga_folder/('thermal-'+tag+'.json'))
    assert route['outside_mm3']==clip_path['outside_mm3'] and route['tube']==tag
    assert len(set(route['obstacles']))==82 and set(route['obstacles'])<=thermal_items
    assert len(route['stages'])==9 and route['samples']==read(ga_folder/('access-'+tag+'.json'))['samples']
    for step in route['stages']:
        assert min(v[-1] for v in step['checks'])==step['lower_mm']
        for j,k,a,b,speed,d,bound in step['checks']:
            assert k in route['obstacles'] and abs(d-speed*(b-a)/2-bound)<1.e-8
    assert len(route['witness'])==11 and not route['witness'][0]['hits']
    browser=thermal_moves[tag]
    assert any(p['hits'] for p in browser)
    assert [p for p in browser if not p.get('ring')]==[dict(route['samples'][t['sample']],hits=t['hits']) for t in route['witness']]
    for t in route['witness']:
        assert t['hits']==sorted({k for pair,v in t['checks_mm3'].items() if v>.001 for k in pair.split()})
    assert len(thermal_cross[tag])==17
    peak=max(thermal_cross[tag],key=lambda x:x['overlap_mm3'])
    assert (peak['overlap_mm3']>.001)==(tag[:2] in ('IA','EB'))
    if peak['overlap_mm3']>.001:
        p=next(p for p in browser if p.get('ring'))
        assert p['hits']==['GASlopeSealInner'+tag,peak['seal']] and p['mm']==peak['mm']
        a,b=route['samples'][64::8]
        u=(p['mm']-a['mm'])/(b['mm']-a['mm'])
        assert all(abs(x+(y-x)*u-z)<1.e-8 for x,y,z in zip(a['shift'],b['shift'],p['shift']))
breather=read(ga_folder/'breather-check.json')
revised=(updated-{'VacPlenum','VacLine10'})|set(breather['context'])|set(read(ga_folder/'breatherpad.json'))|set(read(ga_folder/'breatherintake.json'))
assert len(revised)==192 and not set(breather['replaced']).intersection(revised)
assert features(ga_folder/'BreatherFit.FCStd')=={k:'Part::Feature' for k in revised}
assert not breather['conflicts_mm3']
for group,n in [('obstruction_mm3',11),('lift40_mm3',6),('trial_mm3',89),('external_mm3',34)]:
    assert len(breather[group])==n and max(breather[group].values())<.001
assert len(breather['previous_gap_mm'])==13 and min(breather['previous_gap_mm'].values())>0
assert set(breather['seats_mm2'])=={'L','R','TBSeal','AuxGAValve'} and min(breather['seats_mm2'].values())>900
assert min(breather['service_gap_mm'].values())>=3 and breather['service_gap_mm']['GASeatReturn']>6
assert read(ga_folder/'breather-lengths.json')==dict(Feed=254,Bypass=304.8,PCV=254,Vent=203.2)
flow=read(ga_folder/'heater-flow-check.json')
assert len(flow['common_mm3'])==142 and max(flow['common_mm3'].values())<.001
assert len(flow['travel'])==15 and min(min(p['clearance_mm'].values()) for p in flow['travel'])>6
for h in 'LR':
    side=flow['sides'][h]
    assert min(side['port_contacts_mm2'])>0 and side['blocked_mm3']==[0,0,0]
    assert side['clearance_mm']['carrier']>6 and side['clearance_mm']['socket']==.25
flow_parts=set(read(ga_folder/'heaterflow.json'))
flow_refs=set('SupportBar HXElbowL HXElbowR LinkRod AuxHose AuxCap'.split())
assert features(ga_folder/'FlowFit.FCStd')=={k:'Part::Feature' for k in flow_parts|flow_refs}
intake=read(ga_folder/'intake-check.json')
assert min(intake['contacts_mm2'].values())>0 and len(intake['contacts_mm2'])==14
assert max(intake['common_mm3'].values())<.001
assert {k for k,v in intake['external_mm3'].items() if v>.001}=={k+' RouteRegulator' for k in ['InRunnerL','InBootAL','InPlenum']}
assert intake['poses']==json.loads((root/'viewer/induction.js').read_text().split('const jetPose=')[1].strip()[:-1])
jets={k for k in read(ga_folder/'injection.json') if k.startswith('Jet')}
fitted=set(read(ga_folder/'induction.json'))|jets|set(read(ga_folder/'throttle.json'))|{'GAHeadL','GAHeadR'}
assert len(fitted)==60 and features(ga_folder/'IntakeFit.FCStd')=={k:'Part::Feature' for k in fitted}
for title,keys in [('flow',['HeaterFlow-FlowReturn']),('induction',['Induction-InRunnerL','Induction-InRunnerR','Induction-InPlenum']),('throttle',['Throttle-TBHousing'])]:
    audit=read(ga_folder/(title+'-exchange.json'))
    assert set(audit)==set(keys)
    for a in audit.values():
        assert a['adaptive_delta_mm3']<.1 and a['centroid_delta_mm']<.001 and a['boundary_mm']<.001
loop_fit=read(ga_folder/'loop-check.json')
air_fit=read(ga_folder/'induction-fit-check.json')
for report in [loop_fit,air_fit]:
    for kind in ['local_mm3','external_mm3']:
        assert report[kind] and max(report[kind].values())<.001
assert min(loop_fit['clearance_mm'].values())>41
assert all(v<.001 or k.split()[-1] in loop_fit['removed'] for k,v in intake['external_mm3'].items())
assert len(air_fit['contact_mm2'])==4 and min(air_fit['contact_mm2'].values())>0
assert air_fit['clock_deg']==-10 and air_fit['tray']['BoxCover']['straight_mm3']>0
assert min(r['clearance_mm'] for r in air_fit['tray'].values())>10
length=read(ga_folder/'fuel-lengths.json')
assert length['Bridge']==863.6 and length['Delivery']==210 and length['Return']==820
assert all(length['Elbow'+k]==76.2 for k in ['LA','LF','RA','RF'])
assert read(ga_folder/'control-lengths.json')=={'AirIn':254,'AirOut':304.8,'Start':431.8}
extra=read(ga_folder/'controls-exchange.json')
assert set(extra)=={'AirControls-AuxGA'+k for k in ['Pin','Spring','Distributor']}
for row in extra.values():
    assert row['boundary_mm']<.001 and row['centroid_delta_mm']<.001 and row['adaptive_delta_mm3']<.1
pose=json.loads((root/'viewer/fuelloop.js').read_text().split('const fuelPose=')[1].strip()[:-1])
assert pose=={k:loop_fit[k] for k in ['regulator','removed']}
gas_parts=fitted|set(read(ga_folder/'fuelloop.json'))|{k for k in read(ga_folder/'injection.json') if k.startswith('DReg')}
induct=(gas_parts-{'InPlenum'})|set(read(ga_folder/'airbox.json'))|set(read(ga_folder/'aircontrols.json'))
for title,keys,expected in [('LoopFit',gas_parts,82),('BreathingFit',induct,109)]:
    assert len(keys)==expected and features(ga_folder/(title+'.FCStd'))=={k:'Part::Feature' for k in keys}
jet_fit=read(ga_folder/'injection-check.json')
assert set(jet_fit['open_inlet_gaps_mm'])=={'LF','LA','RF','RA'}
assert set(jet_fit['open_inlet_gaps_mm'].values())=={24.7}
assert len(jet_fit['contacts_mm2'])==20 and min(jet_fit['contacts_mm2'].values())>0
assert max(jet_fit['common_mm3'].values(),default=0)<.001
jet_keys=set(read(ga_folder/'injection.json'))|set(read(ga_folder/'fuelrails.json'))
assert len(jet_keys)==40 and features(ga_folder/'InjectionFit.FCStd')=={k:'Part::Feature' for k in jet_keys}
branches=read(ga_folder/'branch-check.json')
guide_keys=set(read(ga_folder/'heatguides.json'))|set('SupportBar GAAirInlet GAAirOutlet AuxPipeL AuxPipeR HXElbowL HXElbowR HXFrontL HXFrontR'.split())
assert len(guide_keys)==19 and features(ga_folder/'BranchFit.FCStd')=={k:'Part::Feature' for k in guide_keys}
pose=json.loads((root/'viewer/heatguides.js').read_text().split('const guidePose=')[1].strip()[:-1])
assert set(branches)=={'L','R'} and pose=={k:v['shift_mm'] for k,v in branches.items()}
for h,r in branches.items():
    assert r['lid_mm']==[43,87,15] and len(r['seats_mm2'])==4 and min(r['seats_mm2'])>0
    # This trial has unresolved gaps and overlaps, and must stay off the installed car.
    assert r['solid_inside_probe_mm3']==960 and r['end_contact_mm2']>0 and r['fan_gap_mm']>0
    assert r['comparison_mm3']['GuideDuct'+h+' SupportBar']>0
    assert r['comparison_mm3']['GuideDuct'+h+' HXElbow'+h]>0
hood=read(ga_folder/'hooddetail.json')
tubes={k for k,r in hood.items() if r[4]=='Headlamp drains'}
assert len(tubes)==4
assert set(features(ga_folder/'DrainFit.FCStd'))==tubes|{'F07R','F07L'}
assert set(features(ga_folder/'HoodFit.FCStd'))==set(features(ga_folder/'GutterFit.FCStd'))|(set(hood)-tubes)
assert len({v[1] for v in hood.values()})==12
for row in {v[1] for v in hood.values()}-{'P314-03','P314-20'}:
    assert sum(v[1]==row for v in hood.values())==int(trim_pet[row]['qty'])
trial=read(ga_folder/'hood-check.json')
assert set(trial['drains'])==tubes and (ga_folder/'hood.png').is_file()
for k,r in trial['drains'].items():
    assert r['center']==[-1094,(447 if 'Inner' in k else 593)*(1 if k.endswith('R') else -1)]
    assert r['hole']==10 and r['bore']==8.2 and r['common_mm3']<.001 and r['gap']==0
assert len(trial['common_mm3'])>=38
assert {k for k,v in trial['common_mm3'].items() if v>.001}=={'HoodWeb SealCowl'}
contact=trial['cowl_contacts']
assert len(contact)==2 and abs(sum(v['common_mm3'] for v in contact)-trial['common_mm3']['HoodWeb SealCowl'])<.001
assert {v['box'][1]>0 for v in contact}=={True,False}
web=read(ga_folder/'hood-exchange.json')['HoodDetail-HoodWeb']
assert web['boundary_mm']<.001 and web['adaptive_delta_mm3']<.1 and web['centroid_delta_mm']<.001
baseline=read(ga_folder/'gutter-check.json')['sections']
assert set(trial['sections'])==set(baseline)-{'bulkhead'}
for k,r in trial['sections'].items():
    z=min(baseline[k]['skin']+r['web'])
    assert r['underside']==z and abs(r['gap']-(z-max(baseline[k]['seal'])))<.001
assert 10<trial['sections']['TankDivider']['gap']<10.2
assert .7<trial['sections']['SealSideR']['gap']<.9
assert sum(v[1]=='P314-10' for v in aux.values())==8
assert set(features(ga_folder/'GutterFit.FCStd'))==set(read(ga_folder/'gutter.json'))|{'FitE05','FitE01R','FitE01L','E07L','E07R','U01','F04'}
test=read(ga_folder/'gutter-check.json')
assert test['divider_span']==1312 and (ga_folder/'gutter.png').is_file()
assert len(test['panels_mm3'])>=17 and max(test['panels_mm3'].values())<.001
assert test['sections']['bulkhead']['common_mm3']<.001
for k,v in test['sections'].items():
    if k=='bulkhead':continue
    assert abs(v['vertical_gap']-(min(v['skin'])-max(v['seal'])))<.001
    assert 47<v['vertical_gap']<49 if k=='TankDivider' else 2<v['vertical_gap']<3
for side in 'RL':
    rod=read(ga_folder/'boge-exchange.json')['Boge-BogeRod'+side]
    assert rod['boundary_mm']<.001 and rod['adaptive_delta_mm3']<.1 and rod['centroid_delta_mm']<.001
    foot=read(ga_folder/'boge-check.json')[side]
    assert max(foot['common_mm3'].values())<.001 and foot['distances_mm']['pin_sleeve']==.1
    assert foot['balance_mm']==foot['pin_allowance_mm']-foot['eye_width_mm']==-13.5
    native,step=foot['native_and_step_thread_z']
    assert len(native)==len(step)>30 and max(abs(a-b) for a,b in zip(native,step))<.002
    assert max(abs(a-b-1.5) for a,b in zip(step[1:],step))<.002

release=read(ga_folder/'release.json')
assert {v[1] for v in release.values()}=={'P314-36','P314-09','P315-07','P315-08','P297-05','P297-06'}
assert progress['P298-50']['path']==progress['P315-08']['path'] and trim_pet['P298-50']['number']==trim_pet['P315-08']['number']
checks=read(ga_folder/'release-contact.json')
assert max(checks['tested_mm3'].values())<.001
assert checks['gap_mm']['ReleaseCase F03']>150
assert min(checks['gap_mm']['ReleaseTube '+k] for k in ['F05L','F06L','HingeArmL'])>4
assert 1<checks['gap_mm']['ReleaseFork HoodCrosspin']<1.2
ex=read(ga_folder/'release-exchange.json')
for s in 'LR':
    assert checks['gap_mm']['AssistSeat'+s+' F06'+s]==0
    wire=ex['Release-AssistCoil'+s]
    assert wire['boundary_mm']<.001 and wire['adaptive_delta_mm3']<.1 and wire['centroid_delta_mm']<.001
    assert 30750<wire['volume_mm3']<30770
motion=read(ga_folder/'hood-motion.json')
line=(root/'viewer/release.js').read_text().splitlines()[2]
assert json.loads(line.removeprefix('const hoodMotion=').removesuffix(';'))==motion
moving=set(motion['moving'])
fixed=set(motion['fixed'])
assert len(moving)==16 and len(fixed)==17 and not moving&fixed
assert set(features(ga_folder/'HoodMotion.FCStd'))==moving|fixed|{'HingePinR','HingePinL'}
assert [p['angle'] for p in motion['poses']]==[0,2,5,10,15,20,30,40,50,*range(60,81,2)]
for p in motion['poses']:
    assert all(a in moving and b in fixed for a,b in (k.split() for k in p['tested_mm3']))
    contacts={k for k,v in p['tested_mm3'].items() if v>.001}
    expected={'HingeArmR U01','HingeArmL U01'} if p['angle']>=62 else set()
    if p['angle']>=76:expected.add('FitE05 U01')
    assert contacts==expected

nose=read(ga_folder/'nosepanel.json')
assert sum(v[1]=='P298-61' for v in nose.values())==9
assert all(sum(v[1]==r for v in nose.values())==3 for r in ('P314-40','P314-42','P314-46'))
assert set(features(ga_folder/'NoseFit.FCStd'))==set(nose)|{'TroughNose'}|{
    k for k,r in aux.items() if r[4] in ('Lower hood lock','Front lid latch','Front release cable')}
assert set(features(ga_folder/'NoseCheck.FCStd'))==set(nose)|{'F01','F07L','F07R','E07R','E07L','TroughNose'}
nose_test=read(ga_folder/'nose-contact.json')
assert {k for k,v in nose_test['tested_mm3'].items() if v>.001}=={
    'NosePanel F07L','NosePanel F07R','NoseCap1 F07L','NoseCap9 F07R'}
assert min(nose_test['bearing_mm2'].values())>35
assert nose_test['gap_mm']['NoseSeat ReleaseCase']==nose_test['gap_mm']['NoseSeat NosePanel']==0
assert 0<nose_test['gap_mm']['NosePanel TroughNose']<.4
assert nose_test['gap_mm']['NosePanel F01']==58
trace=read(ga_folder/'trace-motion.json')
script=(root/'viewer/hingetrace.js').read_text().splitlines()[2]
assert json.loads(script.removeprefix('const traceMotion=').removesuffix(';'))==trace
assert trace['axis']==motion['axis'] and trace['fixed']==motion['fixed']
assert trace['moving']==[k.replace('HingeArm','TraceArm') for k in motion['moving']]
assert max(trace['closed_mm3'].values())<.001 and len(trace['poses'])==len(motion['poses'])
assert set(features(ga_folder/'TraceMotion.FCStd'))==set(trace['moving'])|fixed|{'HingePinR','HingePinL'}
for a,b in zip(motion['poses'],trace['poses']):
    assert (a['angle'],a['top'])==(b['angle'],b['top'])
    assert {k:v for k,v in a['tested_mm3'].items() if not k.startswith('HingeArm')}=={
        k:v for k,v in b['tested_mm3'].items() if not k.startswith('TraceArm')}
    assert all((b['tested_mm3']['TraceArm'+s+' U01']>.001)==(a['angle']>=74) for s in 'LR')
    assert all(v<.001 for k,v in b['tested_mm3'].items() if k.startswith('TraceArm') and not k.endswith(' U01'))

# Revised front bay. Preserve the original interfaces as a reproducible control.
bay=read(ga_folder/'frontbay.json')
bay_test=read(ga_folder/'frontbay-contact.json')
bay_fit=read(ga_folder/'frontbay-fit.json')
assert bay_test['seat_span_mm']==[778,776]
assert set(bay_test['references'])>=set(nose)|{'F05L','F05R','F08L','F08R','ReleaseCase','TroughNose'}
assert len(bay_test['tested_mm3'])>=110 and max(bay_test['tested_mm3'].values())<.001
assert bay_fit['BayTube BayPocketL']==bay_fit['BayWire BayPocketL']==0
assert min(bay_test['previous_cable_mm3'].values())>7
holes=bay_test['pan_bores']
assert holes==bay_test['original_bores'] and sorted(r[-1] for r in holes)==[5.75]*6+[7]*2+[39]
pads=bay_test['bearing_mm2']
assert 5035<pads['BayPan NosePanel']<5037 and len(pads)==11 and min(pads.values())>53
for side in 'LR':
    assert bay_test['gap_mm']['BayRail'+side+' BayPocket'+side]==0
    assert pads['BayPocket'+side+' NosePanel']>4400 and pads['BayBrace'+side+' NosePanel']>1700
    for key in ['BayPocket','BayBrace','BayDrainInner','BayDrainOuter']:
        assert bay[key+side][1] in trim_pet
for k in ['BayPocketL','F05L','F06L','L12L']:assert bay_test['gap_mm']['BayTube '+k]>0
assert 19<bay_test['gap_mm']['BayPan F11']<20
expected={f'L{i:02}{s} NosePanel' for i in range(1,6) for s in 'LR'}
expected.update(f'L{i:02}{s} F05{s}' for i in (3,11) for s in 'LR')
assert {k for k,v in bay_test['existing_lamp_mm3'].items() if v>.001}==expected
bay_refs={'F04','TroughNose'}|{k+s for s in 'LR' for k in ['TroughStep','TroughSide','F05','F08','E07','Brow']}
bay_refs.update(f'L{i:02}{s}' for i in range(1,14) for s in 'LR')
assert set(features(ga_folder/'FrontBayFit.FCStd'))==set(bay)|set(nose)|bay_refs
assert (ga_folder/'frontbay-sections.png').is_file()

# Two late 914 lamp pivots per side, backed by 905-00 items 8 to 11.
lights=read(ga_folder/'lampmount.json')
light_fit=read(ga_folder/'lamp-contact.json')
travel=read(ga_folder/'lamp-motion.json')
assert len(features(ga_folder/'LampFit.FCStd'))==71
assert set(lights)<=set(features(ga_folder/'LampFit.FCStd'))
for row,n in [('P444-40',2),('P444-42',2),('P444-44',10),('P444-48',10)]:
    assert sum(item[1]==row for item in lights.values())==n==int(study_pet[row]['qty'])
assert all(study_pet[row]['number']=='' for row in ['P444-34','P444-38'])
assert len(light_fit['contacts_mm2'])==8 and min(light_fit['contacts_mm2'].values())>625
for key,n in [('closed_mm3',250),('raised_mm3',80)]:
    assert len(light_fit[key])>=n and max(light_fit[key].values())<.001
assert len(travel['poses'])==31 and len(travel['moving'])==20
assert travel['poses'][0]['angle']==0 and travel['poses'][-1]['angle']==60
assert all(a['angle']<b['angle'] for a,b in zip(travel['poses'],travel['poses'][1:]))
assert not any(p['mesh_contacts'] for p in travel['poses'])
assert {'LiftNose','LiftWellL','LiftWellR','F05L','F05R','BrowL','BrowR'}<=set(travel['fixed'])
def pivot_transform(x,z,params):
    a,dx,dz=params
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
    return c*x+s*z+dx,-s*x+c*z+dz
px,_,pz=travel['axis']
mx,_,mz=travel['motor_axis']
cx,cz=px-65,pz-42
f=travel['throw_mm']/math.hypot(cx-mx,cz-mz)
bx,bz=mx-(cx-mx)*f,mz-(cz-mz)*f
for sample in travel['poses']:
    assert math.dist((px,pz),pivot_transform(px,pz,sample['pod']))<1.e-5
    assert math.dist(pivot_transform(cx,cz,sample['pod']),pivot_transform(cx,cz,sample['link']))<1.e-5
    assert math.dist(pivot_transform(bx,bz,sample['motor']),pivot_transform(bx,bz,sample['link']))<1.e-5
stow=read(ga_folder/'spare-contact.json')
assert set(features(ga_folder/'SpareBay.FCStd'))>=set(read(ga_folder/'sparefit.json'))|{'F04','LiftNose','LiftWellR','LiftWellL'}
assert stow['pan_bores']==bay_test['pan_bores']
assert min(stow['original_divider_mm3'].values())>900
assert len(stow['contacts_mm2'])==8 and min(stow['contacts_mm2'].values())>140
assert stow['contacts_mm2']['StowSaddle StowPan']>5000
assert 0<stow['gap_mm']['StowTire front']<.1
assert 0<stow['gap_mm']['StowTire shelf']<.15
assert stow['gap_mm']['StowTire StowDivider']>19 and stow['gap_mm']['StowTire NoseCap5']>4
assert len(stow['references'])==37 and max(stow['tested_mm3'].values())<.001
rim=read(ga_folder/'spare-exchange.json')['SpareFit-StowRim']
assert rim['adaptive_delta_mm3']<.1 and max(rim['centroid_delta_mm'],rim['boundary_mm'])<.001

fuel=read(ga_folder/'fueltank.json')
fuel_fit=read(ga_folder/'fuel-contact.json')
assert set(features(ga_folder/'FuelBay.FCStd'))==set(fuel)|set(fuel_fit['references'])
assert 'F04' not in fuel_fit['references'] and 'StowDivider' in fuel_fit['references']
assert len({v[1] for v in fuel.values()})==20
for key in {v[1] for v in fuel.values()}:
    assert sum(v[1]==key for v in fuel.values())==int(study_pet[key]['qty'])
assert 61<fuel_fit['gross_litres']<64
assert len(fuel_fit['tested_mm3'])>=100 and max(fuel_fit['tested_mm3'].values())<.001
assert set(fuel_fit['spare_mm3'])=={'StowRim','StowTire'} and max(fuel_fit['spare_mm3'].values())<.001
assert len(fuel_fit['contacts_mm2'])>=15 and min(fuel_fit['contacts_mm2'].values())>0
assert min(fuel_fit['gap_mm'].values())>0
assert fuel_fit['gap_mm']['StowTire StowDivider']==stow['gap_mm']['StowTire StowDivider']
assert fuel_fit['gap_mm']['FuelCell StowDivider']>5
assert fuel_fit['gap_mm']['FuelExpansion U02']>=.99
fuel_step=read(ga_folder/'fuel-exchange.json')
assert set(fuel_step)=={'FuelTank-FuelCell','FuelTank-FuelCap'}
for item in fuel_step.values():
    assert item['adaptive_delta_mm3']<.1 and max(item['boundary_mm'],item['centroid_delta_mm'])<.001

services=read(ga_folder/'cowlservices.json')
compartment=read(ga_folder/'cowl-contact.json')
assert set(features(ga_folder/'CowlBay.FCStd'))==set(services)|set(compartment['references'])
assert 'U02' not in compartment['references'] and {'U01','U18','FuelCell','AssistCoilR','HoodWeb'}<=set(compartment['references'])
assert len({v[1] for v in services.values()})==22
for row in {v[1] for v in services.values()}:
    # PET prints six for the box as well as six clips. One inlet sits
    # below the grille. Three catalog assemblies have separate children.
    count={'P376-06':1,'P376-37':2,'P435-10':6,'P440-02':2}.get(row,int(study_pet[row]['qty']))
    assert sum(v[1]==row for v in services.values())==count
assert len(compartment['tested_mm3'])>=73 and max(compartment['tested_mm3'].values())<.001
assert len(compartment['contacts_mm2'])==17 and min(compartment['contacts_mm2'].values())>0
assert compartment['previous_gap_mm']==fuel_fit['gap_mm']['FuelExpansion U02']
assert min(compartment['gap_mm'].values())>0 and compartment['gap_mm']['AirBox FuelExpansion']>20
assert compartment['gap_mm']['WashTank AssistCoilR']>1
scroll=read(ga_folder/'cowl-exchange.json')['CowlServices-AirScroll']
assert scroll['adaptive_delta_mm3']<.1 and max(scroll['centroid_delta_mm'],scroll['boundary_mm'])<.001
wipe=read(ga_folder/'wipe-motion.json')
assert set(wipe['moving'])=={k for k,r in services.items() if r[4]=='Wiper linkage'}
assert set(wipe['fixed'])<=set(services)|set(compartment['references'])
assert [p['angle'] for p in wipe['poses']]==list(range(0,361,5))
assert 70<max(p['sweep'] for p in wipe['poses'])<73
assert read(ga_folder/'cowlservices-fit.json')['WipeMotor WipeCrank']==0
for p in wipe['poses']:
    assert p['mesh_contacts']==['WipeCrank WipeMotor']
    for g in wipe['moving'].values():
        a=p[g]
        assert len(a)==12
        for i in range(3):
            for j in range(3):
                assert abs(sum(a[3*i+k]*a[3*j+k] for k in range(3))-int(i==j))<1e-8
        if p['angle'] in (0,360):
            assert max(abs(x-y) for x,y in zip(a,[1,0,0,0,1,0,0,0,1,0,0,0]))<1e-7
wipe_gaps=read(ga_folder/'wipe-gaps.json')
assert len(wipe_gaps)==35 and min(v['mm'] for v in wipe_gaps.values())>0
wipe_solid=read(ga_folder/'wipe-solid.json')
assert len(wipe_solid)==5
for key,v in wipe_solid.items():
    assert v['crank_deg']==wipe_gaps[key]['crank_deg'] and v['common_mm3']<.001
    assert v['gap_mm']>0 and abs(v['gap_mm']-wipe_gaps[key]['mm'])<.15
assert json.loads((root/'viewer/cowlservices.js').read_text().split('const wiperMotion=')[1].split(';')[0])==wipe

blades=read(ga_folder/'wipersweep.json')
routes=read(ga_folder/'frontcircuits.json')
circuits=read(ga_folder/'circuits-check.json')
assert len(set(v[1] for v in [*blades.values(),*routes.values()]))==25
assert set(features(ga_folder/'CircuitFit.FCStd'))==set(circuits['references'])|set(blades)|set(routes)
assert 'TubC05' not in circuits['references'] and 'PortRear' in routes
assert set(circuits['original_wall_mm3'])=={'TunnelFeed TubC05','TunnelReturn TubC05'}
assert min(circuits['original_wall_mm3'].values())>0
assert len(circuits['tested_mm3'])>=153 and max(circuits['tested_mm3'].values())<.001
assert len(circuits['contacts_mm2'])==14 and min(circuits['contacts_mm2'].values())>0
assert len(circuits['gap_mm'])>=23 and min(circuits['gap_mm'].values())>0
for k in ['TunnelFeed','TunnelReturn']:
    assert circuits['gap_mm'][k+' PortRear']==4
sweep=read(ga_folder/'blade-motion.json')
assert set(sweep['moving'])==set(blades) and set(sweep['plane'])=={'SweepLipL','SweepLipR'}
assert set(sweep['routes'])=={k for k in routes if k.startswith(('Flap','Rain','Jet'))}
assert [p['angle'] for p in sweep['poses']]==[p['angle'] for p in wipe['poses']]
for p in sweep['poses']:
    assert not p['mesh_contacts']
    for g in sweep['moving'].values():
        a=p[g]
        assert len(a)==12
        for i in range(3):
            for j in range(3):
                assert abs(sum(a[3*i+k]*a[3*j+k] for k in range(3))-int(i==j))<1e-8
        if p['angle'] in (0,360):
            assert max(abs(x-y) for x,y in zip(a,[1,0,0,0,1,0,0,0,1,0,0,0]))<1e-7
blade_gaps=read(ga_folder/'blade-gaps.json')
assert all(v['mm']>0 and v['crank_deg'] in range(0,361,5) for v in blade_gaps.values())
for hand in 'LR':
    assert .35<blade_gaps['SweepLip'+hand+' G01']['mm']<.45
    assert blade_gaps['WipeLever'+hand+' FlapDuct'+hand]['mm']>10
assert json.loads((root/'viewer/wipersweep.js').read_text().split('const bladeMotion=')[1].split(';')[0])==sweep

opening=read(ga_folder/'screen-stations.json')
assert opening['opening_mm']==[689,1171]
assert opening['U04']['centre_mm'][3:5]==[41,730]
coverage=read(ga_folder/'blade-coverage.json')
assert coverage['trial']['outside_pixels']==0
assert coverage['trial']['glass_percent']>coverage['previous']['glass_percent']
for side in 'LR':
    assert coverage['trial'][side]['max_station_mm']>coverage['previous'][side]['max_station_mm']
    assert '350 mm' in blades['SweepLip'+side][0]
for k in ['FuelCell','U18']:
    assert circuits['gap_mm']['RainTail '+k]>8
assert circuits['gap_mm']['LoopFeed TubC03']>=1.49
assert routes['SleeveFeed'][1]=='P153-62' and routes['SleeveReturn'][1]=='P153-61'
supports=read(ga_folder/'supports-check.json')
details=read(ga_folder/'supportdetails.json')
assert set(v[1] for v in details.values())=={'P132-19','P132-06','P185-11'}
assert len(supports['contacts_mm2'])==18 and min(supports['contacts_mm2'].values())>0
assert len(supports['tested_mm3'])>=82 and max(supports['tested_mm3'].values())<.001
assert supports['gap_mm']['SupportBar GAFilterCan']>3.5
assert len(supports['assembly'])==73 and set(supports['assembly'])==set(details)|set(supports['engine'])|set(supports['gearbox'])
assert set(features(ga_folder/'PowerSupports.FCStd'))==set(supports['assembly'])
assert len(re.findall(rb" = PRODUCT\(",(ga_folder/'PowerSupports.step').read_bytes()))==74
installed={k for k,v in features(ga_folder/'SupportDrive.FCStd').items() if v=='Part::Feature'}
assert len(installed)==817 and installed==(set(read(ga_folder/'tub-assembly.json'))-set(supports['omitted']))|set(details)
assert set(supports['assembly'])<=installed and not set(supports['omitted'])&installed
published=json.loads((root/'viewer/supportdetails.js').read_text().split('const supportSet=')[1].split(';')[0])
assert published=={k:supports[k] for k in published} and len(published)==3

rear_services=read(ga_folder/'engineservices.json')
connections=read(ga_folder/'services-check.json')
assert len(connections['tested_mm3'])>=100 and max(connections['tested_mm3'].values())<.001
assert min(connections['gap_mm'].values())>0
assert connections['gap_mm']['LinkRod SupportBar']==18
assert set(connections['omitted'])=={'R10R','TubC03','TubC05','SelectorRod'}
new_drive={k for k,v in features(ga_folder/'ServiceDrive.FCStd').items() if v=='Part::Feature'}
assert len(new_drive)==861 and new_drive==(installed-set(connections['omitted']))|set(rear_services)
assert all(rear_services['HeatDuct'+h][0].startswith(n) for h,n in [('L','260 mm'),('R','290 mm')])
exchange_services=read(ga_folder/'services-exchange.json')
assert set(exchange_services)=={'EngineServices-'+k for k in ['HeatTunnel','HeatBoxL','HeatBoxR']}
for r in exchange_services.values():
    assert r['adaptive_delta_mm3']<.1 and r['centroid_delta_mm']<.001 and r['boundary_mm']<.001

exhaust=read(ga_folder/'gaexhaust.json')
exhaust_fit=read(ga_folder/'exhaust-check.json')
assert len(exhaust_fit['tested_mm3'])>=121 and max(exhaust_fit['tested_mm3'].values())<.001
assert len(exhaust_fit['contacts_mm2'])==20 and min(exhaust_fit['contacts_mm2'].values())>0
assert len(exhaust_fit['gap_mm'])==8 and min(exhaust_fit['gap_mm'].values())>4
assert abs(exhaust_fit['gap_mm']['SilencerTip B10']-33)<.01
assert {exhaust['HXUpper'+h][1] for h in 'LR'}=={'P167-20','P167-30'}
assert exhaust['SilencerCan'][1]=='P161-29' and exhaust['FuelRearBowl'][1]=='P152-50'
assert len({v[1] for v in exhaust.values()})==16
assert sum(v[1]=='P161-42' for v in exhaust.values())==6
installed_exhaust={k for k,v in features(ga_folder/'ExhaustDrive.FCStd').items() if v=='Part::Feature'}
assert len(installed_exhaust)==927 and installed_exhaust==new_drive|set(exhaust)|{'TunnelFeed','TunnelReturn','SleeveFeed','SleeveReturn'}
can=read(ga_folder/'exhaust-exchange.json')['GAExhaust-SilencerCan']
assert can['adaptive_delta_mm3']<.1 and can['centroid_delta_mm']<.001 and can['boundary_mm']<.001

connections=read(ga_folder/'rearconnections.json')
installed_connections={k for k,v in features(ga_folder/'ConnectedDrive.FCStd').items() if v=='Part::Feature'}
rear_fit=read(ga_folder/'connections-check.json')
hanger_trial={k for k,v in connections.items() if v[4]=='Hanger trial'}
assert len(hanger_trial)==5 and len(installed_connections)==946
assert set(rear_fit['replaced'])=={'PumpShelf','TunnelReturn','LinkCup'}
assert installed_connections==(installed_exhaust-set(rear_fit['replaced']))|(set(connections)-hanger_trial)
assert len(rear_fit['contacts_mm2'])==5 and min(rear_fit['contacts_mm2'].values())>0
assert len(rear_fit['tested_mm3'])>=107
assert {k for k,v in rear_fit['tested_mm3'].items() if v>.001}==set(rear_fit['comparison_only'])=={'BraceTrial ForkCover'}
motion=read(ga_folder/'shift-motion.json')
embedded=(root/'viewer/rearconnections.js').read_text().split('const shiftMotion=')[1].split(';')[0]
assert json.loads(embedded)==motion and len(motion['groups'])==11
poses=motion['samples']
assert [(p['dx'],p['dy']) for p in poses]==[(x,y) for y in [-4,0,4] for x in [-10,-5,0,5,10]]
for p in poses:
    assert set(p['pose'])=={'front','rear','finger'} and all(len(t)==12 for t in p['pose'].values())
    assert set(p['overlap_mm3'])==({'LinkCup ShiftBall'} if p['dy'] or p['dx'] else set())
    assert p['gap_mm']['TrialSocket ShiftBall']>=.119 and p['gap_mm']['LinkRod SupportBar']>13.7
    assert min(p['gap_mm']['LinkRod HX'+s+'L'] for s in ('Upper','Lower'))>11.39

# The later hanger and pump hardware supersede only the occurrences named by the audits.
updated=set(installed_connections)
for study,report,old,contacts,pairs in [('hungexhaust','hanger-check',33,27,83),
                                        ('pumphardware','pump-fitting-check',4,26,38)]:
    fields=read(ga_folder/(study+'.json'))
    fit=read(ga_folder/(report+'.json'))
    replaced=fit['replacements']
    assert len(set(replaced.values()))==old and set(replaced)<=set(fields)
    assert set(replaced.values())<=updated and not updated.intersection(fields)
    updated.difference_update(replaced.values())
    updated.update(fields)
    assert len(fit['contacts_mm2'])==contacts and min(fit['contacts_mm2'].values())>0
    assert len(fit['tested_mm3'])>=pairs and max(fit['tested_mm3'].values())<.001
    js=(root/'viewer'/(study+'.js')).read_text()
    assert json.loads(js.split('const '+study+'Originals=')[1].split(';')[0])==list(replaced.values())
assert updated=={k for k,v in features(ga_folder/'HangerDrive.FCStd').items() if v=='Part::Feature'}
assert len(updated)==973 and 'BraceTrial' not in updated
old_flow=set('GAAirInlet GAAirOutlet HXFrontL HXFrontR AuxPipeL AuxPipeR'.split())
assert old_flow<=updated
registered=(updated-old_flow)|flow_parts
assert set(loop_fit['removed'])<=registered and registered&induct=={'GAHeadL','GAHeadR'}
registered=(registered-set(loop_fit['removed']))|induct
assert len(registered)==1084 and registered=={k for k,v in features(ga_folder/'InductionDrive.FCStd').items() if v=='Part::Feature'}
assert (updated-old_flow)|flow_parts=={k for k,v in features(ga_folder/'FlowDrive.FCStd').items() if v=='Part::Feature'}
hanger=read(ga_folder/'hanger-check.json')
gaps=hanger['gaps_mm']
assert abs(gaps['inside_studs']-19.25*25.4)<.001 and min(gaps.values())>1
assert abs(2*hanger['inner_bolt_centres_y'][1]-8-gaps['inside_studs'])<.001
assert abs(gaps['upper_studs']+8-2*hanger['boss_x_y_z'][1])<.001
for side in 'LR':
    assert gaps['hook_to_pipe_'+side]>1 and gaps['pipe_to_pipe_'+side]>2
sweep=read(ga_folder/'hanger-clearance.json')
assert [(p['dx'],p['dy']) for p in sweep['travel']]==[(p['dx'],p['dy']) for p in poses]
assert all(len(p['gaps_mm'])==4 and min(p['gaps_mm'].values())>27 for p in sweep['travel'])
assert set(sweep['heater'])=={'L','R'}
assert all(min(h['end_gaps_mm'].values())>0 for h in sweep['heater'].values())
assert (ga_folder/'hanger.svg').is_file()
case_check=read(ga_folder/'hanger-exchange.json')['HungExhaust-HungCover']
assert case_check['adaptive_delta_mm3']<.1 and case_check['centroid_delta_mm']<.001 and case_check['boundary_mm']<.001

# Separate static body trial. Keep old and new positions independently inspectable.
body_pose=read(ga_folder/'body-pose.json')
body_check=read(ga_folder/'body-fit.json')
body_keys=set(body_pose)
assert abs(body_pose['BrowL']-body_pose['B03L'])<1e-6 and body_pose['E03L']==-104
assert abs(body_pose['B07R']+197)<.001 and body_pose['SportRR']==0
for title,count in [('Arches',4),('Returns',12),('Skins',8)]:
    study=read(ga_folder/(title.lower()+'.json'))
    assert len(study)==count and set(study).isdisjoint(body_keys)
    body_keys.update(study)
    assert features(ga_folder/(title+'.FCStd'))=={k:'Part::Feature' for k in study}
    assert max(read(ga_folder/(title.lower()+'-fit.json')).values())<.001
    products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(ga_folder/(title+'.step')).read_bytes())
    assert products==[title.encode()]+[(k+'  '+v[0]).encode() for k,v in study.items()]
    lines=(root/('viewer/'+title.lower()+'.js')).read_text(encoding='utf8').splitlines()
    items=json.loads(lines[0].removeprefix('catalog.push(...').removesuffix(');'))
    blobs=json.loads(lines[1].removeprefix('chunks.push(...').removesuffix(');'))
    assert len(blobs)==count and [o['key'] for o in items]==list(study)
    for item,blob in zip(items,blobs):
        assert [item[n] for n in ('name','row','color','offset','group')]==study[item['key']]
        assert not item['base'] and item['category']=='image reference CAD'
        payload=zlib.decompress(base64.b64decode(blob,validate=True))
        assert len(payload)==item['count']*6+item['faces']*(12 if item['wide'] else 6)
        assert max(memoryview(payload)[item['count']*6:].cast('I' if item['wide'] else 'H'))<item['count']
    if title=='Skins':
        pose_js,rail_js=lines[2].removeprefix('const bodyPose=').removesuffix(';').split(',fitRailGaps=')
        assert json.loads(pose_js)==body_pose
        assert json.loads(rail_js)==read(ga_folder/'returns-joints.json')['sections']
assert len(body_keys)==body_check['parts']==286
assert features(ga_folder/'BodyFit.FCStd')=={k:'Part::Feature' for k in body_keys}
assert len(features(ga_folder/'ConsoleGauge.FCStd'))==8
for hand,sign in [('R',1),('L',-1)]:
    a=body_check[hand]
    assert a['x']==[-1337,-510,0,1031,1940,2758] and a['length']==4095
    assert a['overhang']==[827,818] and a['shut_lines']==[4,4]
    assert a['hinge_y']==[751.5*sign]*2 and a['switch_striker']==[4.4,1043.4,1039]
    assert a['pivot_xz']==[[1540,74]] and [1566,sign*680.1] in a['pilot_xy']
    gauge=read(ga_folder/'console-gauge.json')[hand]
    assert gauge['head_mm']==[1566,sign*680.1,-85] and gauge['projection_mm']==182
    assert gauge['target_mm']==846 and gauge['residual_mm'] is None
joints=read(ga_folder/'returns-joints.json')
assert max(joints['pairs_mm3'].values())<.001 and min(joints['sections'].values())>7
assert max(read(ga_folder/'body-contacts.json').values())<.001
for item in read(ga_folder/'skins-exchange.json').values():
    assert item['edge_mm']<.001 and item['centroid_delta_mm']<.001 and item['adaptive_delta_mm3']<.1
static=read(ga_folder/'static-wheels.json')
assert set(static)=={'0','-10','-30','-50'}
for pairs in static.values():
    assert len(pairs)==30 and max(pairs.values())<.001
    for hand in 'LR':
        assert all('RubberR'+hand+' Fit'+k+hand in pairs for k in ('R06','R12','R13','R14','U14','U15','E02'))

sjs=(root/'viewer/strut.js').read_text(encoding='utf8').splitlines()
srows=json.loads(sjs[0].removeprefix('catalog.push(...').removesuffix(');'))
sblobs=json.loads(sjs[1].removeprefix('chunks.push(...').removesuffix(');'))
assert len(sblobs)==12 and [o['key'] for o in srows]==list(spring)
assert json.loads(sjs[2].removeprefix('const rearRailGaps=').removesuffix(';'))==rear_probe['rail_gap_at_z400']
for item,blob in zip(srows,sblobs):
    name=item['key']
    assert [item[n] for n in ('name','row','color','offset','group')]==spring[name]
    assert not item['base'] and item['category']=='image reference CAD'
    entry=progress[item['row']]
    assert name in entry['note'] and entry['path']=='cad/ga/Strut.step'
    stream=zlib.decompress(base64.b64decode(blob,validate=True))
    n=item['count']
    assert len(stream)==n*6+item['faces']*(12 if item['wide'] else 6)
    assert max(memoryview(stream)[n*6:].cast('I' if item['wide'] else 'H'))<n
reg_pairs=read(ga_folder/'datums-fit.json')
assert len(reg_pairs)==106 and all(0<=v<.001 for v in reg_pairs.values())
reg_fit=read(ga_folder/'datums-space.json')
assert reg_fit['motor']==dict(candidates=375,overlap_mm3={}) and not reg_fit['rear_floor']['overlap_mm3']
assert reg_fit['filter_gap']>3 and min(p['gap'] for p in reg_fit['fan'])>0
assert len(reg_fit['chassis']['overlap_mm3'])==61 and len(reg_fit['air_to_body']['overlap_mm3'])==3
chain=read(ga_folder/'datum-chain.json')
stations_mm=chain['measured']
assert chain['frame']['rear_x']-chain['frame']['front_x']==chain['frame']['wheelbase']==2450
assert stations_mm['fork_x']-stations_mm['bar_x']==stations_mm['bar_to_fork']==894
assert stations_mm['rise']==66 and stations_mm['bell']==196 and stations_mm['fork']==324
assert all(abs(chain['scale_check'][1][k]-stations_mm[k])<4 for k in ('fork','rise','bell','separation'))
for side,sign in [('L',-1),('R',1)]:
    side_fit=reg_fit['axes'][side]
    assert side_fit['cv']==side_fit['output']==1940
    assert side_fit['through_pin']==stations_mm['bar_x']==1370
    assert side_fit['bores']==[[sign*60,92],[sign*60,121]]
    assert side_fit['bracket_to_case']==side_fit['pocket_to_rail']==0 and side_fit['plate_to_scroll']>1
    assert all(v['residual']==0 and v['case']==v['plate']==stations_mm['case_x'] for v in side_fit['samples'])
assert len(ElementTree.parse(ga_folder/'datums.svg').findall('.//{*}title'))==29
reg_js=(root/'viewer/datums.js').read_text(encoding='utf8').splitlines()
reg_rows=json.loads(reg_js[0].removeprefix('catalog.push(...').removesuffix(');'))
reg_payloads=json.loads(reg_js[1].removeprefix('chunks.push(...').removesuffix(');'))
assert len(reg_rows)==len(reg_payloads)==len(reg) and [o['key'] for o in reg_rows]==list(reg)
for item,blob in zip(reg_rows,reg_payloads):
    k=item['key']
    assert not item['base'] and item['category']=='image reference CAD'
    assert [item[n] for n in ('name','row','color','offset','group')]==reg[k]
    note=progress[item['row']]['note']
    assert k in note and 'cad/ga/Datums.step' in note
    stream=zlib.decompress(base64.b64decode(blob,validate=True))
    n=item['count']
    assert len(stream)==n*6+item['faces']*(12 if item['wide'] else 6)
    assert max(memoryview(stream)[n*6:].cast('I' if item['wide'] else 'H'))<n
meshing = read(drive/"checks.json")
assert len(driveline)==210 and set(driveline)==set(meshing)
assert set(driveline)=={r["key"] for r in parts if r["evidence"]=="cad/drive/README.md"}
assert features(drive/"Drivetrain.FCStd")=={k:"Part::Feature" for k in driveline}
products = re.findall(rb" = PRODUCT\(\s*'([^']*)'", (drive / "Drivetrain.step").read_bytes())
assert products == [b"Drivetrain"] + [(k+"  "+v[0]).encode() for k,v in driveline.items()]
for k,(label,row,col,offset,group) in driveline.items():
    entry = next(o for o in parts if o["key"]==k)
    assert entry["base"] and entry["category"]=="image reference CAD"
    assert [entry[a] for a in ("name","row","color","offset","group")]==driveline[k]
    assert progress[row]["path"]=="cad/drive/Drivetrain.step" and k in progress[row]["note"]
    q=meshing[k]
    assert q["closed"] and q["mesh_area_delta"]<.002 and q["volume_mm3"]>0
interfaces=read(drive/"interfaces.json")
assert interfaces==dict(rear_axle_X=1940,rear_axle_Z=150,metal_output_span=236,inboard_joint_span=237,
                        shaft_across_races=515,pilot_projection=5,release_depth=62.25,bell_to_output_axis=196,
                        input_above_output=66,disc_diameter=215,wheel_bearing_width=37,wheel_bearing_od=75)
assert len(ElementTree.parse(drive/"section.svg").findall(".//{*}title"))>60
drive_tests=read(drive/"interference.json")
assert len(drive_tests)==1210 and all(0<=v<.001 for v in drive_tests.values())
for pair in ("GearCase DiffCover","InputEnd ClutchDisc","HalfShaftR CVStarInR","CVStarInR CVCageInR",
             "RearDiscL RearHubL","RetainerL2 RearHubL","Lug1RL RearHubL","RearStubR RBInner2R"):
    assert pair in drive_tests,pair
drive_gaps=read(drive/"dimensions.json")
assert len(drive_gaps)==73 and min(drive_gaps.values())==0
required_seats=set()
for side in 'LR':
    for first,second in [('RearStub','RBInner1'),('RBInner1','RBInner2'),('RBInner2','RearHub'),
                         ('RearHub','RBInner1'),('RearHub','StubWasher'),('StubWasher','StubNut')]:
        required_seats.add(first+side+' '+second+side)
    for end,mate in [('In','DriveFlange'),('Out','RearStub')]:
        prefix='CV'
        suffix=end+side
        required_seats.add(mate+side+' CVSeal'+suffix)
        for first,second in [('Seal','Race'),('Race','Liner'),('Liner','Cap'),('Cap','Bridge1'),('Cap','Bridge2')]:
            required_seats.add(prefix+first+suffix+' CV'+second+suffix)
        for index in range(4):
            required_seats.add('CVBridge'+str(1+index//2)+suffix+' CVScrew'+str(index+1)+suffix)
assert {key for key,mm in drive_gaps.items() if mm==0}==required_seats
for pair in required_seats:
    assert pair in drive_tests or ' '.join(reversed(pair.split())) in drive_tests
fit_keys=set(features(drive/'RearAxleFit.FCStd'))
assert len(fit_keys)==44 and {'RearStubR','StubPinR','StubWasherR','RearHubR','WEPlateR','WESeatR',
                               'PET90133280600','PET99905303500InnerA','PET99905303500InnerB'}<=fit_keys
fit_products=re.findall(rb" = PRODUCT\(\s*'([^']*)'",(drive/'RearAxleFit.step').read_bytes())
assert len(fit_products)==45 and {v.split()[0].decode() for v in fit_products[1:]}==fit_keys
seats=read(drive/'axle-seats.json')
assert len(seats['native'])==5 and set(seats['native'])==set(seats['step'])
for k,area in seats['native'].items():
    assert area>25 and abs(area-seats['step'][k])<.001
for side in "LR":
    assert abs(drive_gaps["RearHub"+side+" RearDisc"+side]-.1)<1e-4
    assert abs(drive_gaps["CVRaceIn"+side+" DriveFlange"+side]-.5)<1e-4
    assert abs(drive_gaps["CVRaceOut"+side+" RearStub"+side]-.5)<1e-4
    assert sum(k.startswith("RBBall") and k.endswith(side) for k in driveline)==28
    for joint in ("In","Out"):
        assert sum(k.startswith("CVBall") and k.endswith(joint+side) for k in driveline)==6
        assert sum(k.startswith("CVScrew") and k.endswith(joint+side) for k in driveline)==4
        assert sum(k.startswith("CVDowel") and k.endswith(joint+side) for k in driveline)==2
mass_checks=read(drive/"exchange.json")
assert set(mass_checks)=={name+"-"+k for name in ("Open914","Drivetrain")
                         for k in ("GearCase","TailCase","ClutchCover","DiffCarrier")}
for key,r in mass_checks.items():
    assert r["boundary_mm"]<.001 and r["adaptive_delta_mm3"]<.1 and r["centroid_delta_mm"]<.001,key
controls = here.parent / "controls"
mechanisms = read(controls/"parts.json")
meshing = read(controls/"checks.json")
assert len(mechanisms)==74 and set(mechanisms)==set(meshing)
assert set(mechanisms)=={r["key"] for r in parts if r["evidence"]=="cad/controls/README.md"}
assert features(controls/"Controls.FCStd")=={k:"Part::Feature" for k in mechanisms}
products = re.findall(rb" = PRODUCT\(\s*'([^']*)'", (controls / "Controls.step").read_bytes())
assert products == [b"Controls"] + [(k+"  "+v[0]).encode() for k,v in mechanisms.items()]
for k,(label,row,col,offset,group) in mechanisms.items():
    entry = next(o for o in parts if o["key"]==k)
    assert entry["base"] and entry["category"]=="image reference CAD"
    assert [entry[a] for a in ("name","row","color","offset","group")]==mechanisms[k]
    assert progress[row]["path"]=="cad/controls/Controls.step" and k in progress[row]["note"]
    q=meshing[k]
    assert q["closed"] and q["mesh_area_delta"]<.002 and q["volume_mm3"]>0
mechanical_tests=read(controls/"interference.json")
assert len(mechanical_tests)==440 and all(0<=v<.001 for v in mechanical_tests.values())
for pair in ("C03 SeatShellL","C03 SeatShellR","ToeBoard ClutchArm","ToeBoard BrakeArm",
             "C03 GearLever","ParkLever ParkPin","G33L WinderKnobL","G33R WinderKnobR"):
    assert pair in mechanical_tests,pair
fit=read(controls/"dimensions.json")
assert len(fit)==14 and min(fit.values())>=0
assert all(fit[k]>0 for k in ("ClutchArm ToeBoard","BrakeArm ToeBoard","ParkLever SeatShellL","GearLever C03"))
cabin = here.parent / "cabin"
fittings = read(cabin/"parts.json")
meshing = read(cabin/"checks.json")
assert len(fittings)==89 and set(fittings)==set(meshing)
assert set(fittings)=={r["key"] for r in parts if r["evidence"]=="cad/cabin/README.md"}
assert features(cabin/"Cabin.FCStd")=={k:"Part::Feature" for k in fittings}
products = re.findall(rb" = PRODUCT\(\s*'([^']*)'", (cabin / "Cabin.step").read_bytes())
assert products == [b"Cabin"] + [(k+"  "+v[0]).encode() for k,v in fittings.items()]
for k,(label,row,col,offset,group) in fittings.items():
    entry = next(o for o in parts if o["key"]==k)
    assert entry["base"] and entry["category"]=="image reference CAD"
    assert [entry[a] for a in ("name","row","color","offset","group")]==fittings[k]
    assert progress[row]["path"]=="cad/cabin/Cabin.step" and k in progress[row]["note"]
    q=meshing[k]
    assert q["closed"] and q["mesh_area_delta"]<.002 and q["volume_mm3"]>0
cabin_tests=read(cabin/"interference.json")
assert len(cabin_tests)==654 and all(0<=v<.001 for v in cabin_tests.values())
for pair in ("CrashPad TachRubber","DialPlate SwitchShell","TachRim SwitchShell",
             "CrashPad G01"):
    assert pair in cabin_tests,pair
dimensions=read(cabin/"dimensions.json")
assert [dimensions["instruments"][k]["case_od_mm"] for k in ("Combi","Tach","Speed")]==[100,115,100]
for side in "LR":
    sweep=dimensions["crank_envelopes"][side]
    assert sweep["nearest"]=="DoorSkin"+side and sweep["minimum_mm"]>7.3
    assert 98<sweep["radius_mm"]<102
gaps=dimensions["clearance_mm"]
assert {"DoorSkinL G34L","DoorSkinR G34R","GloveBin DashShelf"} <= set(gaps)
assert len(gaps)==14 and min(gaps.values())>0
assert gaps["DialPlate CrashPad"]<1.0 and gaps["TachRim SwitchShell"]>4
assert gaps["CrashPad G01"]>4
sightlines=read(cabin/"sightlines.json")
assert len(sightlines)==len({tuple(r['eye_mm']) for r in sightlines})==15
for r in sightlines:
    shot=r['through_glass_and_blocked']
    assert set(shot)=={'Combi','Tach','Speed'} and all(a==b and a>0 for a,b in shot.values())
trim_check=read(ga_folder/'dash-glass.json')
assert set(trim_check['clearance_mm'])=={'CrashPad','G01','G02','U04'}
assert min(trim_check['clearance_mm'].values())>0 and max(trim_check['common_mm3'].values())<.001
dash_keys={k for k,v in fittings.items() if v[4]!='Door furniture'}
dash_keys.update('G01 G02 U01 U03 U04 G03L G03R G04 G05L G05R G06 DashStrip'.split())
assert features(ga_folder/'DashFit.FCStd')=={k:'Part::Feature' for k in dash_keys}
tail_pairs = 0
for name, count, pairs in [("Hatch", 24, 49), ("Bumper", 6, 25)]:
    keys = groups[name]
    meta = read(tail / (name+".json"))
    assert len(set(keys)) == count and set(keys) == set(meta) <= set(active)
    assert features(tail / (name+".FCStd")) == {k:"Part::Feature" for k in keys}
    step = (tail / (name+".step")).read_bytes()
    for key in keys:
        assert step.count(("PRODUCT('" + key + "  ").encode()) == 1
        assert assigned[key] == ("image reference CAD", "cad/tail/README.md")
        occurrence = next(r for r in parts if r["key"] == key)
        assert occurrence["row"] == meta[key][1]
        link = progress[occurrence["row"]]
        assert link["state"] == "Study" and link["path"] == f"cad/tail/{name}.step"
    fit_pairs = read(tail / (name+"-fit.json"))
    assert len(fit_pairs) == pairs and all(0 <= v < .01 for v in fit_pairs.values())
    assert all(a in keys and b in active for a,b in (pair.split() for pair in fit_pairs))
    tail_pairs += len(fit_pairs)
audit = read(tail / "exchange.json")
supports = read(tail / "surfaces.json")
assert set(audit) == {"Hatch-B19","Open914-B19","Bumper-B06"} | {
    doc+"-B07"+side for doc in ("Bumper","Open914") for side in "LR"}
assert set(supports) == {tag for tag,row in audit.items() if row["adaptive_delta_mm3"] > .1}
for tag,row in audit.items():
    assert max(row["edge_mm"],row["centroid_delta_mm"]) < .001
    if tag in supports:
        print(f"STEP mass check flagged {tag}: {row['adaptive_delta_mm3']:.4f} mm3. See tail/surfaces.json.")
        assert tag.endswith(("-B06","-B07L","-B07R"))
        surf = supports[tag]
        assert surf["samples"] >= 4000 and surf["faces"] >= 50
        assert surf["max_surface_distance_mm"] < .001 and surf["area_weighted_distance_mm3"] < .1

rockers = here.parent / "rockers"
rocker_parts = read(rockers / "parts.json")
assert len(rocker_parts) == 66 and set(rocker_parts) <= set(active)
assert features(rockers / "Rockers.FCStd") == {k:"Part::Feature" for k in rocker_parts}
step = (rockers / "Rockers.step").read_bytes()
for key, fields in rocker_parts.items():
    assert step.count(("PRODUCT('" + key + "  ").encode()) == 1
    occurrence = next(r for r in parts if r["key"] == key)
    assert [occurrence[k] for k in ("name","row","color","offset")] == fields
    link = progress[fields[1]]
    assert link["state"] == "Study" and link["path"] == "cad/rockers/Rockers.step"
    if key.startswith(("B11","B12")):
        assert assigned[key] == ("image reference CAD","cad/rockers/README.md")
rocker_fit = read(rockers / "check.json")
contacts = rocker_fit["common_volume_mm3"]
assert len(contacts) == 174 and all(0 <= vol < .001 for vol in contacts.values())
assert rocker_fit["bar_width_mm"] == 22.225
for hand in "LR":
    assert all(f"B11{hand} {mate}{hand}" in contacts for mate in ("C09","U05","B12","C08"))
    for axle in "FR":
        assert rocker_fit["tire_distance_mm"]["Rubber"+axle+hand] > 0
    for pos, n in [(26,12),(27,2),(29,2),(30,2),(34,2),(35,3),(37,3),(41,3)]:
        assert sum(k.endswith(hand) and r[1]==f"P302-{pos}" for k,r in rocker_parts.items()) == n

axle = here.parent / "axle"
components = read(axle / "parts.json")
assert len(components) == 146 and set(components) <= set(active)
assert features(axle / "FrontAxle.FCStd") == {k:"Part::Feature" for k in components}
step = (axle / "FrontAxle.step").read_bytes()
for key, fields in components.items():
    assert step.count(("PRODUCT('" + key + "  ").encode()) == 1
    occurrence = next(r for r in parts if r["key"] == key)
    assert [occurrence[k] for k in ("name","row","color","offset","group")] == fields
    link = progress[fields[1]]
    assert link["state"] == "Study" and link["path"] == "cad/axle/FrontAxle.step"
for group, n in [("Front suspension",41),("Front calipers and shields",62),("Steering rack",19),("Steering column",23)]:
    assert sum(r[-1] == group for r in components.values()) == n
assert len({r[1] for r in components.values()}) == 67
axle_fit = read(axle / "interference.json")
assert len(axle_fit) == 818 and all(0 <= v < .01 for v in axle_fit.values())
assert {"F01 ColumnBoot","Rack F01","Intermediate U18","Handwheel G01","LowerShaft CardanLowerIn"} <= axle_fit.keys()
for side in "LR":
    for a,b in [("Strut","InnerCone"),("Strut","OuterCone"),("Strut","FrontDisc"),
                ("Strut","RubberF"),("Ball","Wishbone"),("TopMount","F06"),("Wishbone","CrossTube")]:
        assert a+side+" "+b+("" if b=="CrossTube" else side) in axle_fit
    assert components["Strut"+side][1] == ("P226-10" if side=="L" else "P226-12")
    assert components["Wishbone"+side][1] == ("P223-40" if side=="L" else "P223-43")
clearance=read(axle / "clearance.json")
assert len(clearance)==16 and min(clearance.values())>0
for side in "LR":
    for label in ("In","Out"):
        assert clearance["Lining"+label+side+" FrontDisc"+side]==.25
        assert clearance["PadSpring"+side+" Backing"+label+side]==.05
        assert components["Caliper"+label+side][1]==("P254-54" if side=="L" else "P254-58")
    assert clearance["CaliperOut"+side+" SportF"+side]>5
    for first,second in [("Strut","CaliperIn"),("Splash","FrontDisc"),("Wishbone","FrontPivotBush"),
                         ("Wishbone","RearPivotBush"),("CaliperIn","LiningIn"),("CaliperOut","PadSpring")]:
        a,b=first+side,second+side
        assert a+" "+b in axle_fit or b+" "+a in axle_fit
audit = read(axle / "exchange.json")
surfaces = read(axle / "surfaces.json")
assert {k.split("-",1)[0] for k in audit} == {"FrontAxle","Open914"}
assert {k for k,r in audit.items() if r["adaptive_delta_mm3"]>.1} == set(surfaces)
for tag,r in audit.items():
    assert tag.split("-",1)[1] in components
    assert max(r["edge_mm"],r["centroid_delta_mm"]) < .001
    if tag in surfaces:
        print(f"STEP mass check flagged {tag}: {r['adaptive_delta_mm3']:.4f} mm3. See axle/surfaces.json.")
        assert tag.endswith("-CardanLowerSpider") and r["adaptive_delta_mm3"] < .31
        surf = surfaces[tag]
        assert surf["faces"] == 9 and surf["samples"] > 700
        assert surf["max_surface_distance_mm"] < .001 and surf["area_weighted_distance_mm3"] < .1

seams = here.parent / "seams"
joint_keys = {o["key"] for o in parts if o["evidence"]=="cad/seams/README.md"}
assert joint_keys == set("F04 F05L F05R F07L F07R R02 U05L U05R U11L U11R U18".split())
assert features(seams/"Seams.FCStd") == {k:"Part::Feature" for k in joint_keys}
products = (seams/"Seams.step").read_bytes()
for k in joint_keys:
    assert products.count(("PRODUCT('" + k + "  ").encode()) == 1
    assert assigned[k][0] == "image reference CAD"
seam_tests = read(seams/"interference.json")
assert len(seam_tests)>=259 and all(0<=v<.01 for v in seam_tests.values())
for side in "LR":
    for a,b in [('F04','F05'+side),('F05'+side,'U18'),('F07'+side,'F03'),('R02','R12'+side)]:
        assert any(pair in seam_tests for pair in [a+' '+b,b+' '+a]),(a,b)
stations = read(seams/"stations.json")
assert len(stations)==38 and all(0<=r["after_mm"]<.35<r["before_mm"] for r in stations)
for r in stations:
    assert any(o["xyz_mm"]==[r["xyz_mm"][0],-r["xyz_mm"][1],r["xyz_mm"][2]]
               and o["feature"]==r["feature"] and abs(o["after_mm"]-r["after_mm"])<.001 for o in stations)
exchange = read(seams/"checks.json")
assert set(exchange)==joint_keys
for k,record in exchange.items():
    for name in ("Open914","Seams"):
        data=record[name]
        assert data["boundary_mm"]<.001 and data["volume_delta_mm3"]<.1 and data["centroid_delta_mm"]<.001,k
    assert record["Open914"]["faces"]==record["Seams"]["faces"]
    mesh = record["mesh"]
    assert mesh["closed"] and abs(mesh["mesh_area_mm2"]/mesh["solid_area_mm2"]-1)<.002
windshield = here.parent / "windshield"
glass_keys = {"G01","G02","G03L","G03R","G04","G05L","G05R","G06","U01","U02","U03","U04","G38","G45L","G45R","PostRailL","PostRailR"}
assert glass_keys <= set(active)
assert features(windshield / "Windshield.FCStd") == {k:"Part::Feature" for k in glass_keys}
step = (windshield / "Windshield.step").read_bytes()
for k in glass_keys:
    assert assigned[k] == ("image reference CAD", "cad/windshield/README.md")
    assert step.count(("PRODUCT('" + k + "  ").encode()) == 1
glass_fit = read(windshield / "interference.json")
assert len(glass_fit) == 207 and all(0 <= v < .01 for v in glass_fit.values())
assert {"G01 U03","G01 U04","G04 U01","U01 U02","U01 E05","U01 U03","G02 U04","G01 G38",
        "G01 G02","G01 G04","G38 U03","G38 E10","PostRailL U03","PostRailR U03",
        "G45L PostRailL","G45R PostRailR"} <= glass_fit.keys()
for k, spec in read(windshield / "frame.json").items():
    entry = next(o for o in parts if o["key"] == k)
    assert [entry[t] for t in ("name","row","color","offset")] == spec
for cut in read(windshield / "frame-check.json")["right_post_sections"]:
    assert 0 < cut["frame_to_rail_mm"] < .2 and 0 < cut["rail_to_rubber_mm"] < .5
glass_checks = read(windshield / "exchange.json")
assert set(glass_checks) == {doc+"-"+k for doc in ("Windshield","Open914") for k in glass_keys}
for name, row in glass_checks.items():
    assert row["adaptive_delta_mm3"] < .1 and row["centroid_delta_mm"] < .001 and row["edge_mm"] < .001, name
glass_profile = read(windshield / "profile.json")
previous, revised = glass_profile["before"], glass_profile["after"]
assert revised["mean_error_px"] < previous["mean_error_px"]
assert 60 < revised["lower_sweep_to_600_mm"] < 63 and 7 < revised["longitudinal_bow_mm"] < 8
assert revised["sections"][0]["crown_mm"] > revised["sections"][-1]["crown_mm"] > 10
depths = glass_profile["bed_to_inner_glass_mm"]
assert all(abs(row[-1]-6.2) < .001 for row in depths.values())
probes = glass_profile["perimeter_u_y_depth_lower_gap_upper_gap_mm"]
assert len(probes) == 56
assert all(abs(h-6.2)<.001 and max(abs(lo),abs(hi))<.001 for u,y,h,lo,hi in probes)
prior_z, new_z = glass_profile["cowl_at_x_minus131_y0_mm"]
assert 32 < new_z-prior_z < 33 and 643 < new_z < 644

fit = here.parent / "fitments"
for name, count in (("Road", 7), ("Bucket", 11), ("Signals", 2)):
    keys = read(fit / (name + ".json"))
    assert len(keys) == count
    assert features(fit / (name + ".FCStd")) == {k:"Part::Feature" for k in keys}
    step = (fit / (name + ".step")).read_bytes()
    for k in keys:
        assert step.count(("PRODUCT('" + k + "  ").encode()) == 1
for label, count in [("wheel",24),("seat",42),("lights",6)]:
    tests_fit = read(fit / (label + "-checks.json"))
    assert len(tests_fit) == count and all(0 <= v < .01 for v in tests_fit.values())
for name, row in read(fit / "exchange.json").items():
    assert row["adaptive_delta_mm3"] < .1 and row["centroid_delta_mm"] < .001 and row["edge_mm"] < .001, name
assert len(read(fit / "exchange.json")) == 12
assert assigned["StockRoller"][0] == "Human reviewed CAD"
assert [r["key"] for r in parts if r["category"]=="Human reviewed CAD"] == ["StockRoller"]
shells=read(fit / "Bucket.json")
assert set(shells)=={"SeatShell"} | {"Seat"+k+t for k in ("WingA","WingB","Head","Base","Back") for t in ("","Foam")}
sections=read(fit / "seat-sections.json")
for name,n,limit in (("base",14,2.3),("back",19,4)):
    samples=sections[name]["stations"]
    assert len(samples)==n and max(abs(r[-1]) for r in samples)<limit
    assert all(r[1]>=10 and abs(r[3]-r[2]-r[4])<.011 for r in samples)
layers=read(fit / "seat-layers.json")
assert len(layers)==9 and all(r["samples"]>50000 and r["min_projected_step_mm"]>0 for r in layers.values())
for key in shells:
    for hand in "LR":
        row=next(r for r in parts if r["key"]==key+hand)
        assert row["group"]=="Seats" and row["base"]
        assert row["row"]==("P352-47" if key.startswith("SeatBase") else ("P350-23" if hand=="L" else "P351-34"))
        assert row["category"]==("image reference CAD" if key.endswith(("Foam","Shell")) else "3D Scanned CAD")
known = {"RTire R06R","RTire R08R","RTire R12R","RTire R13R","RTire R14R","RRim R06R"}
conflicts = {k for k,v in read(fit / "vehicle-checks.json").items() if v > .01}
assert conflicts <= known
if conflicts:
    print("Unresolved rear chassis overlaps in mm3. See fitments/vehicle-checks.json.", sorted(conflicts))
index = read(here / "preview-index.json")
ranges = index["stl_ranges_key_first_count"]
assert [k for k, _, _ in ranges] == active
total = 0
for k, first, count in ranges:
    assert first == total and count > 0, k
    total += count
stl = (here / "Open914-preview.stl").read_bytes()
assert total == index["triangles"] == struct.unpack_from("<I", stl, 80)[0]
assert len(stl) == 84 + 50 * total < 10_000_000

script = (root / "viewer/model.js").read_text(encoding="utf8").strip()
metadata, payload = script.removeprefix("const catalog=").removesuffix(";").split(",chunks=")
catalog, chunks = json.loads(metadata), json.loads(payload)
assert len(catalog) == len(chunks) == len(parts)
extra=(root / "viewer/engine.js").read_text(encoding="utf8").strip()
for i,blob in json.loads(extra.removeprefix("Object.assign(chunks,").removesuffix(");")).items():
    assert chunks[int(i)] is None and parts[int(i)]["key"] in ga
    chunks[int(i)]=blob
by_key = {o["key"]:o for o in catalog}
def middle(o,i):
    return o["lo"][i]+o["span"][i]/2
for i, letter in enumerate("PORSCHE"):
    badge = by_key["Letter"+letter]
    assert badge["number"] == "901 559 902 00"
    assert abs(middle(badge,1) - 168*(i-3)) < .05
    assert all(abs(x-y) < .05 for x,y in zip(badge["span"], (20,48,13)))
assert abs(middle(by_key["B08"],1) + 578) < .05
assert abs(middle(by_key["SpringR"],2)-middle(by_key["SpringL"],2)-7) < .05
assert abs(by_key["GearCase"]["lo"][0]-by_key["InputEnd"]["lo"][0]-5)<.01
assert abs(by_key["ReleaseBearing"]["lo"][0]-by_key["GearCase"]["lo"][0]-62.25)<.01
for sign, side in ((-1,"L"),(1,"R")):
    assert abs(middle(by_key["B07"+side],1) - sign*678) < .05
    for code,x,track,disc,face in [("F",-510,1343,"FrontDisc",74),("R",1940,1383,"RearDisc",72.5)]:
        for part in ("Sport","Rubber"):
            part_row = by_key[part + code + side]
            assert part_row["number"] and part_row["base"]
            assert abs(middle(part_row,1)*sign-track/2) < .05
            assert abs(middle(part_row,0)-x) < .15 and abs(middle(part_row,2)-150) < .15
        rotor = by_key[disc + side]
        assert abs(middle(rotor,0)-x) < .1 and abs(middle(rotor,2)-150) < .1
        inboard = middle(rotor,1)*sign - rotor["span"][1]/2
        assert abs(inboard + face - (track/2 + 40)) < .01
    for key,od in (("RBOuter",75),("CVRaceIn",94),("CVRaceOut",94)):
        part=by_key[key+side]
        assert abs(part["span"][0]-od)<.1 and abs(part["span"][2]-od)<.1
        assert abs(middle(part,0)-1940)<.01 and abs(middle(part,2)-150)<.01
    assert abs(by_key["RBOuter"+side]["span"][1]-37)<.01
    assert abs(sign*(middle(by_key["CVRaceOut"+side],1)-middle(by_key["CVRaceIn"+side],1))+32-515)<.01
    panel = by_key["B11"+side]
    assert abs(panel["lo"][0]+155) < .05 and abs(panel["span"][0]-1725) < .05
    assert abs(middle(by_key["B12"+side],0)-middle(by_key["C08"+side],0)) < .05
    for role, xs, y in [(("Rivet","Drive"),(135,326,517,708,899,1090),738),
                        (("Tapping","Clip","Spacer","SmallFlat"),(-111,1511),786),
                        (("Lower","LargeFlat","Tooth"),(61,609,1122),720)]:
        for i,x in enumerate(xs,1):
            for prefix in role:
                fitting = by_key[f"Sill{prefix}{i}{side}"]
                assert abs(middle(fitting,0)-x) < .05
                # U-shaped clip has unequal legs around the screw axis.
                if prefix != "Clip":assert abs(middle(fitting,1)-sign*y) < .05
    assert by_key["L15"+side]["number"] == "914 631 934 11"
    assert abs(middle(by_key["SeatBase"+side],1)*sign-337.5) < 1
for row, entry, chunk in zip(parts, catalog, chunks):
    assert all(entry[k] == v for k, v in row.items()), row["key"]
    data = zlib.decompress(base64.b64decode(chunk, validate=True))
    n, f = entry["count"], entry["faces"]
    end = n * 6 + f * (12 if entry["wide"] else 6)
    assert bool(entry.get("smooth")) == row["key"].startswith(("U03","G38","G45"))
    assert n >= 3 and f > 0 and len(data) == end + (n * 3 if entry.get("smooth") else 0)
    if row["key"] in ("E02L", "E02R"):
        # Decimating these strongly nonuniform meshes can erase the rolled lip.
        assert f > 200000 and entry["wide"]
        for dim in range(3):
            assert abs(entry["span"][dim] - entry["size"][dim]) < .01
    assert max(memoryview(data)[n * 6:end].cast("I" if entry["wide"] else "H")) < n
# Count actual occurrences loaded by the page. Shared meshes and alternate
# studies make a sum of independent assembly dictionaries unreliable.
viewer=root/'viewer'
browser_keys=[]
for script in re.findall(r'<script src="([^"?]+)',(viewer/'index.html').read_text(encoding='utf8')):
    if script in ('app.js','engine.js'):continue  # UI and payload continuation
    with (viewer/script).open(encoding='utf8') as stream:
        if script=='pet.js':next(stream)
        header=next(stream)
    prefix='const catalog=' if script=='model.js' else 'catalog.push(...'
    assert header.startswith(prefix),script
    entries,_=json.JSONDecoder().raw_decode(header[len(prefix):])
    browser_keys.extend(entry['key'] for entry in entries)
assert len(browser_keys)==len(set(browser_keys))
assert set(brakes)|set(calipers)|set(corner_meta)|set(hydraulics)|set(circuit)|set(konis)<=set(browser_keys)
assert f'{len(browser_keys):,} entries' in (here/'README.md').read_text(encoding='utf8')
print(f"Master passed for {len(active)} STEP solids, {total:,} STL triangles, "
      f"{len(browser_keys)} browser entries, {len(ga_pairs)} GA engine pairs, {len(drive_tests)} drivetrain pairs, {len(mechanical_tests)} mechanical pairs, {len(cabin_tests)} cabin pairs, {len(stations)} gap samples, {len(seam_tests)} unibody, {len(intersections)} nose, {len(rear_fit)} rear body, {len(roof_fit)} roof, {len(glass_fit)} windshield, {tail_pairs} hatch and bumper, {len(contacts)} rocker, {len(axle_fit)} front suspension and steering, and {len(tests)} brake interference checks.")
