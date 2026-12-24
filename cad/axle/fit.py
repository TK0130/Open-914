"""Closed straight-ahead assembly check against the installed chassis and wheels."""
from axial import *
from itertools import combinations, product
master=here.parent/'master'
meta=json.loads((here/'parts.json').read_text())
rows=json.loads((master/'parts.json').read_text())
doc=App.openDocument(str(master/'Open914.FCStd'))
items={r['key']:doc.getObject(r['native']).Shape for r in rows if r['base']}
assert len(meta)==146 and meta.keys()<=items.keys()
report={}
boxes={k:q.optimalBoundingBox(False) for k,q in items.items() if k in meta}
def check(a,b):
    v,w=items[a],items[b]
    if not v.BoundBox.intersect(w.BoundBox):return
    if b not in boxes:boxes[b]=w.optimalBoundingBox(False)
    ab,cd=boxes[a],boxes[b]
    d=min(min(getattr(ab,c+'Max'),getattr(cd,c+'Max'))-max(getattr(ab,c+'Min'),getattr(cd,c+'Min')) for c in 'XYZ')
    if d<-.0001:return
    vol=0
    if d>.0001:
        inter=v.common(w)
        vol=sum(abs(q.Volume) for q in inter.Solids)
        if vol>.01:print('HIT',a,b,round(vol,4),inter.optimalBoundingBox(False),flush=True)
    report[a+' '+b]=round(vol,6)
for a,b in combinations(meta,2):check(a,b)
print('Internal',len(report),flush=True)
# F01 only loses material. Its interfaces to the new parts were checked above.
for a,b in product(meta,sorted(items.keys()-meta.keys())):
    if a!='F01':check(a,b)
App.closeDocument(doc.Name)
print('Checked',len(report),'worst',max(report.values()),flush=True)
assert max(report.values())<.01
(here/'interference.json').write_text(json.dumps(report,sort_keys=True,indent=1)+'\n')
