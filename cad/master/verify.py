"""Check shipped native, STEP and browser assets without a CAD installation."""
import base64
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

parts = read(here / "parts.json")
active = [o["key"] for o in parts if o["base"]]
assert len(parts) == len({o["key"] for o in parts}) == len({o["native"] for o in parts}) == 422
assert set(front) <= set(active)
assert len(active) == 389 and sum(o["scan"] for o in parts) == 2
assert features(here / "Open914.FCStd") == {
    o["native"]: "Mesh::Feature" if o["scan"] else "Part::Feature" for o in parts}
products = re.findall(rb" = PRODUCT\('([^']*)'", (here / "Open914.step").read_bytes())
assert products[0] == b"Open914"
assert [p.split(b"  ")[0].decode() for p in products[1:]] == active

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
for row, entry, chunk in zip(parts, catalog, chunks):
    assert all(entry[k] == v for k, v in row.items()), row["key"]
    data = zlib.decompress(base64.b64decode(chunk, validate=True))
    n, f = entry["count"], entry["faces"]
    assert n >= 3 and f > 0 and len(data) == n * 6 + f * (12 if entry["wide"] else 6)
    assert max(memoryview(data)[n * 6:].cast("I" if entry["wide"] else "H")) < n
print(f"Master passed for {len(active)} STEP solids, {total:,} STL triangles, "
      f"{len(parts)} browser entries, {len(intersections)} nose and {len(tests)} brake interference checks.")
