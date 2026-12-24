"""Static intersections within each set, then against other active parts."""
from tailparts import *
from itertools import combinations,product
name=sys.argv[1]
self_only='self' in sys.argv
def write_test(a,b,other):
    s,t=items[a],other[b]
    if not s.BoundBox.intersect(t.BoundBox):return
    ab,bb=bounds[a],bounds[b]
    clearance=min(min(getattr(ab,c+'Max'),getattr(bb,c+'Max'))-
                  max(getattr(ab,c+'Min'),getattr(bb,c+'Min')) for c in 'XYZ')
    if clearance<-.001:return
    vol=0.
    if clearance>.0001:
        cut=s.common(t)
        vol=sum(abs(q.Volume) for q in cut.Solids)
        if vol>.01:print('Conflict',a,b,vol,[q.optimalBoundingBox(False) for q in cut.Solids][:8],flush=True)
    report[a+' '+b]=round(vol,6)
keys=json.loads((here/'groups.json').read_text())[name]
if 'metal' in sys.argv:keys=[k for k in keys if not k.startswith(('B14','B17'))]
items={k:getpart(k) for k in keys}
bounds={k:s.optimalBoundingBox(False) for k,s in items.items()}
report={}
for a,b in combinations(keys,2):write_test(a,b,items)
print('Internal',len(report),flush=True)
if not self_only:
    master=here.parent/'master'
    doc=read_doc(master/'Open914.FCStd')
    active={r['key'] for r in json.loads((master/'parts.json').read_text()) if r['base']}
    rest={k:q for k,q in doc.items() if k in active and k not in keys and any(q.BoundBox.intersect(s.BoundBox) for s in items.values())}
    bounds.update({k:q.optimalBoundingBox(False) for k,q in rest.items()})
    for a,b in product(keys,rest):write_test(a,b,rest)
    (here/(name+'-fit.json')).write_text(json.dumps(report,indent=1)+'\n')
print('Checked',len(report),max(report.values()),flush=True)
assert max(report.values())<.01
