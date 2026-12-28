"""Generate the offline tracker and GitHub summary. Python 3.10+, standard library only."""
from pathlib import Path
from collections import Counter,defaultdict
import json, sys
from extract import ROOT, GROUPS
B = ROOT/"bom"
def read(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))
def emit(path, text):
    f=ROOT/path
    if "--check" in sys.argv:
        assert f.read_text(encoding="utf-8")==text, f"Stale {path}. Run python scripts/tracker.py"
    else:
        f.write_text(text,encoding="utf-8",newline="\n")

rows=[json.loads(line) for i in range(10) for line in (B/f"{i}.jsonl").read_text(encoding="utf-8").splitlines()]
plates=read("bom/plates.json")
progress=read("bom/progress.json")
manifest=read("cad/manifest.json")+read("cad/front-manifest.json")+read("cad/rear-manifest.json")+read("cad/upper-manifest.json")+read("cad/exterior-manifest.json")+read("cad/trim-manifest.json")+read("cad/glazing-manifest.json")+read("cad/lighting-manifest.json")
def assembly(key):
    if key.startswith(("B11","B12","C07","C10")):return "cad/rockers/Rockers.step"
    if key in ("E01L","E01R"):return "cad/fenders/Fender"+key[-1]+".step"
    if key.startswith(("E10","E11","E12","E13")):return "cad/roof.step"
    if key.startswith("B") and int(key[1:3])>=13:return "cad/engine-lid.step"
    if key.startswith("G") and int(key[1:3]) in (*range(21,32),33,34):return "cad/regulators.step"
    if key.startswith("L") and int(key[1:3])<=13:return "cad/headlights-closed.step"
    return "cad/"+{"L":"lighting","G":"glazing","B":"trim","E":"exterior","F":"front","C":"center","R":"rear","U":"upper"}[key[0]]+".step"
supp=read("bom/supplement.json")
idmap={r["id"]:r for r in rows}
assert len(idmap)==len(rows) and len(plates)==138
assert set(plates)==set(r["plate"] for r in rows)
assert sum(bool(r["number"])+len(r.get("finishes",[])) for r in rows)==6415
assert all(r["scope"] in ("EC","GA","EC+GA","review","outside") for r in rows)
assert all(r["name"] for r in rows)
assert {r["id"] for r in rows if not r["qty"]}=={"P089-02","P376-25"}
assert all(r["scope"]=="outside" for r in rows if r["plate"] in ("802-05","802-10","304-00"))
assert idmap["P093-56"]["scope"]=="GA" and idmap["P093-56"]["number"]=="039 109 601 G"
assert idmap["P297-53"]["scope"]=="EC+GA"
assert idmap["P291-14"]["number"]=="914 501 062 13"
assert all((ROOT/"cad"/f).stat().st_size>10000 for f in ["center.step","center.FCStd"])
assert len(set(obj["key"] for obj in manifest))==len(manifest)
byid=defaultdict(list)
for obj in manifest:
    if obj["row"].startswith("S"):
        assert any(s[0]==obj["row"] and obj["key"] in s[5].split() for s in supp)
        continue
    assert obj["row"] in idmap and idmap[obj["row"]]["scope"]!="outside"
    for row in [obj["row"],*obj.get("also",[])]:
        assert row in idmap and idmap[row]["scope"]!="outside"
        byid[row].append(obj)
for k,parts in byid.items():
    paths={assembly(a["key"]) for a in parts}
    link=next(iter(paths)) if len(paths)==1 else "cad/chassis.step"
    progress.setdefault(k,dict(state="Study",path=link,
        note=" | ".join(a["key"]+" "+a["name"]+" · "+a["reference"] for a in parts)))
for k,v in progress.items():
    assert k in idmap and (ROOT/v["path"]).exists()
    assert v["state"] in ("Study","CAD on file","Listed externally","Measured","Verified","In progress","Reference")
    assert v["note"].strip()
    if v["state"]=="Verified":assert v.get("evidence") and (ROOT/v["evidence"]).is_file()
items=[]
for r in rows:
    key=r["id"]
    a=progress.get(key,{})
    finishes=" ".join(f"{n} {v} (p.{j})" for n,v,j in r.get("finishes",[]))
    items.append([key,r["plate"],r["pos"],r["number"],r["name"],r["qty"] or "—",r["scope"],
                  a.get("state","Unmodeled"),r["remark"],r["model"],r["detail"],a.get("path",""),
                  a.get("note",""),r["basis"],finishes,r["kind"]])
links={"S13":"Stock parts/Mechanical/Interior/Seats/Driver Seat/3Dscans/3D Scans.md",
       "S14":"Stock parts/Mechanical/Climate/readme.md","S15":"Stock parts/Mechanical/Interior/Visors/readme.md"}
for k,plate,name,qty,ref,member,note in supp:
    assert plate in plates
    if member:
        assert all(key in {a["key"] for a in manifest} for key in member.split())
        assert len({assembly(key) for key in member.split()})==1
    link=assembly(member) if member else links.get(k,"")
    if link:assert (ROOT/link).exists()
    items.append([k,plate,"","",name,qty,"supplement","Study" if member else "Reference" if link else "Unmodeled",
                  ref,"","",link,(member+" "+note).strip(),"planning estimate","","supplement"])
assert len({a[0] for a in items})==len(items)
def dump(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(",",":")).replace("</",r"<\/")
payload="const groups="+dump(GROUPS)+", plates="+dump(plates)+", records=[\n"+",\n".join(map(dump,items))+"\n];"
template=(ROOT/"scripts/tracker.html").read_text(encoding="utf-8")
emit("BOM.html",template.replace("/*DATA*/",payload))
active=[a for a in items if a[6] not in ("supplement","outside")]
c=Counter(a[6] for a in items)
pending=[r for r in active if r[7]=='Unmodeled']
modeled_numbers={r[3] for r in active if r[7] in ('Study','CAD on file','Measured','Verified') and r[3]}
pending_numbers={r[3] for r in pending if r[3]}-modeled_numbers
remaining=Counter(r[1][0] for r in pending)
# Count complete part numbers separately from open occurrences and unnumbered sublines.
# This is a review queue, not a declaration of applicability or quantity.
queue=defaultdict(list)
anonymous=[]
for record in pending:
    if record[3]:queue[record[3]].append(record)
    else:anonymous.append(record)
shared=set(queue)&modeled_numbers
assert set(queue)==shared|pending_numbers and not shared&pending_numbers
assert len(anonymous)+sum(map(len,queue.values()))==len(pending)
grouped=defaultdict(list)
for n in pending_numbers:
    grouped[int(queue[n][0][1][0])].append(n)
def field(value):
    return value.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace("|","&#124;")
def occurrence(r):
    page=int(r[0][1:4])
    return f"[{r[0]}](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page={page})"
def part_line(values):
    # Keep each distinct description and callout tied to the affected occurrences.
    calls=defaultdict(list)
    for r in values:calls[(r[4],r[10],r[1])].append(occurrence(r))
    return '<br>'.join(f"{plate} · {field(name)}"+(" · "+field(detail) if detail else "")+" · "+", ".join(ids)
                       for (name,detail,plate),ids in calls.items())
work=["# Outstanding catalog numbers","",
      "[BOM summary](README.md) · [New part studies](../cad/catalog/index.md) · [Catalog method](../docs/method.md)","",
      f"**{len(pending_numbers):,} numbers have no CAD study.** Each appears once under its first working group, with all open positions shown. Repeated uses come first. Select a row ID for its Porsche source page. The descriptions and dimensions are catalog callouts awaiting review.","",
      f"Of {len(pending):,} open rows, {sum(len(queue[k]) for k in pending_numbers):,} belong to these numbers, {sum(len(queue[k]) for k in shared):,} [share a number with existing CAD](#shared-numbers), and {len(anonymous):,} [lack a number](#unnumbered-positions). Check the drawing, engine and option limits for each occurrence before assigning a study.","",
      "| First PET group | Distinct numbers without CAD | Open rows for those numbers |","| --- | ---: | ---: |"]
for i,title in enumerate(GROUPS):
    work.append(f"| [{i} · {title}](#group-{i}) | {len(grouped[i])} | {sum(len(queue[k]) for k in grouped[i])} |")
for i in range(11):
    keys=grouped[i] if i<10 else shared
    work+=["",f"## Group {i}" if i<10 else "## Shared numbers","",GROUPS[i] if i<10 else
           "A different occurrence has a model. Check conflicting sizes, variants and scope before sharing geometry.","",
           "| Number | Open rows | Plate, description and source |","| --- | ---: | --- |"]
    for n in sorted(keys,key=lambda k:(-len(queue[k]),queue[k][0][0],k)):
        work.append(f"| {field(n)} | {len(queue[n])} | {part_line(queue[n])} |")
work+=["","## Unnumbered positions","","Inspect parent assemblies and kit contents before assigning an identity.",""]
work.extend("* "+part_line([r]) for r in anonymous)
emit("bom/outstanding.md","\n".join(work)+"\n")

summary=["# 1974 US 914-4 · modeling register","",
    "[Review outstanding part numbers and their source pages](outstanding.md) · [Browse the new CAD studies](../cad/catalog/index.md)","",
    "Open [BOM.html](../BOM.html) from a local checkout to search numbers, model codes, plates and CAD status. Expand a row to see notes and its catalog page. This file is generated. See [the workflow](../docs/method.md) for edits.","",
    f"**{len(active):,} working lines** cover {len(set(a[3] for a in active if a[3])):,} distinct nonblank catalog numbers. {sum(not a[3] for a in active)} lines lack a dedicated number. Quantities belong to a catalog position and can include alternatives, kits and service replacements. Never sum these columns for a vehicle order.","",
    f"**{len(pending):,} rows remain unmodeled.** Of the distinct Porsche part numbers, {len(pending_numbers):,} have no CAD study or model recorded on any working row. The remaining column counts catalog rows, including alternatives and rows without a number. A study may be incomplete or unverified.","",
    "| PET group | EC only | GA only | Both indicated | Review | Working lines | Remaining | Outside |",
    "|---|---:|---:|---:|---:|---:|---:|---:|"]
for i,title in enumerate(GROUPS):
    g=Counter(a[6] for a in items if a[1][0]==str(i) and a[6]!="supplement")
    summary.append(f"| [{i} · {title}]({i}.jsonl) | {g['EC']} | {g['GA']} | {g['EC+GA']} | {g['review']} | {sum(g.values())-g['outside']} | **{remaining[str(i)]}** | {g['outside']} |")
summary.extend([f"| **Total** | **{c['EC']}** | **{c['GA']}** | **{c['EC+GA']}** | **{c['review']}** | **{len(active)}** | **{len(pending)}** | **{c['outside']}** |","",
    "EC and GA columns show preliminary catalog signals. Review includes shared hardware with no engine printed. Outside rows remain searchable for auditing. The [supplement](supplement.json) adds repair sections and survey tasks without double-counting them as new PET positions.","","## Work on file","",
    "| Row | Catalog number | Part or reference | State |","|---|---|---|---|"])
for k,v in sorted(progress.items()):
    summary.append(f"| {k} | {idmap[k]['number']} | [{v['note'].replace('|',' / ')}](../{v['path'].replace(' ','%20')}) | {v['state']} |")
summary+=["","## Supplemental studies","",
    "These entries cover repair regions, hardware kits and panels awaiting confirmation of a catalog number. They are excluded from the PET totals.","",
    "| ID | Study | CAD members | Survey note |","|---|---|---|---|"]
for key,plate,name,qty,ref,member,note in supp:
    if member:
        summary.append(f"| {key} | [{name}](../{assembly(member)}) | {member} | {note} |")
summary+=["","## Illustration checklist","","The page links point to the first table page for each illustration in the US catalog. For the drawing, go back one page.","","| Plate | Page | Subject | Working lines | Outside |","|---|---:|---|---:|---:|"]
for key,title in plates.items():
    local=[r for r in rows if r["plate"]==key]
    pg=int(local[0]["id"][1:4])
    n=sum(r["scope"]=="outside" for r in local)
    summary.append(f"| {key} | [{pg}](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page={pg}) | {title} | {len(local)-n} | {n} |")
emit("bom/README.md","\n".join(summary)+"\n")
print(c,Counter(r[7] for r in active),len(active),"working lines")
