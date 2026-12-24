"""Verify added material and check the complete revised assembly in its installed pose."""
from assembly import *
from itertools import combinations,product
new=read_doc(folder/'Seams.FCStd')
assert new.keys()==seam_keys
prior=read('Vehicle')
master=folder.parent/'master'
meta=json.loads((master/'parts.json').read_text())
doc=App.openDocument(str(master/'Open914.FCStd'))
car={r['key']:doc.getObject(r['native']).Shape.copy() for r in meta if r['base']}
App.closeDocument(doc.Name)
car.update(new)
before={**car,**{k:prior[k] for k in new}}
def mass(q):return sum(abs(s.Volume) for s in q.Solids)
bounds={k:q.optimalBoundingBox(False) for k,q in car.items()
        if any(v.BoundBox.intersect(q.BoundBox) for v in new.values())}
results={}
for a,b in itertools.chain(combinations(sorted(new),2),product(sorted(new),sorted(bounds.keys()-new.keys()))):
    if not bounds[a].intersect(bounds[b]):continue
    overlap=mass(car[a].common(car[b]))
    key=a+' '+b
    results[key]=round(overlap,6)
    if overlap>.001:
        print('CONTACT',key,overlap,mass(before[a].common(before[b])),flush=True)
    if len(results)%40==0:print(len(results),key,flush=True)
print('Tested',len(results),max(results.values()),flush=True)
(folder/'interference.json').write_text(json.dumps(results,indent=2)+'\n')
assert max(results.values())<.01
