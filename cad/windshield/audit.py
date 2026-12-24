"""Measure positive-volume overlaps against the active car and within the glass set."""
from assembly import *
from itertools import combinations,product
glass=read_doc(here/'Windshield.FCStd')
assert set(glass)==glass_keys
base=here.parent/'master'
car=read_doc(base/'Open914.FCStd')
keys=[r['key'] for r in json.loads((base/'parts.json').read_text()) if r['base'] and r['key'] not in glass]
car={k:car[k] for k in keys}
bounds={k:q.optimalBoundingBox(False) for k,q in {**glass,**car}.items()
        if k in glass or any(q.BoundBox.intersect(p.BoundBox) for p in glass.values())}
pairs=list(combinations(glass,2))+list(product(glass,car))
report={}
for a,b in pairs:
    if b not in bounds or not bounds[a].intersect(bounds[b]):continue
    q=glass[a].common(glass[b] if b in glass else car[b])
    vol=sum(abs(t.Volume) for t in q.Solids)
    report[a+' '+b]=round(vol,6)
    print(a,b,vol,flush=True)
(here/'interference.json').write_text(json.dumps(report,indent=2)+'\n')
assert max(report.values())<.01
