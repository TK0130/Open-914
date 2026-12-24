"""Audit each static engine interface, including pre-existing body parts."""
from common import *
master=dest.parent/'master'
meta=json.loads((master/'parts.json').read_text())
doc=App.openDocument(str(master/'Open914.FCStd'))
car={r['key']:doc.getObject(r['native']).Shape for r in meta if r['base']}
standalone=App.openDocument(str(dest/'GA20.FCStd'))
driven=set(json.loads((dest/'parts.json').read_text()))
assert driven=={o.Name for o in standalone.Objects}
boxes={k:q.optimalBoundingBox(False) for k,q in car.items() if k in driven}
for o in standalone.Objects:
    q=car[o.Name]
    assert len(q.Faces)==len(o.Shape.Faces) and abs(q.Volume-o.Shape.Volume)<.001,o.Name
App.closeDocument(standalone.Name)
hits={}
rough={k:q.BoundBox for k,q in car.items()}
for (k,q),(j,t) in itertools.combinations(car.items(),2):
    if k not in driven and j not in driven:continue
    if not rough[k].intersect(rough[j]):continue
    for name in (k,j):
        if name not in boxes:boxes[name]=car[name].optimalBoundingBox(False)
    if not boxes[k].intersect(boxes[j]):continue
    v=sum(abs(s.Volume) for s in q.common(t).Solids)
    if v>.001:print('COLLISION',k,j,round(v,4),flush=True)
    hits[k+' '+j]=round(v,6)
    if len(hits)%150==0:print(len(hits),k,j,flush=True)
print('Tests',len(hits),'worst',max(hits.values()),flush=True)
gaps={}
def measure(a,b):
    d=car[a].distToShape(car[b])[0]
    gaps[a+' '+b]=round(d,6)
    print(a,b,d,flush=True)
for a,b in [('GAFlywheel','Friction1'),('GAFlywheel','ClutchCover'),('GAPilot','InputEnd'),
            ('GACaseR','GearCase'),('GACrank','GAMain1'),('GACrank','GAMain4')]:measure(a,b)
for side in 'LR':
    measure('GAHead'+side,'GABarrelA'+side)
    measure('GACover'+side,'GABail'+side)
    for station in ['A','F']:
        suffix=side+station
        measure('GAPin'+suffix,'GABush'+suffix)
        measure('GAPiston'+suffix,'GABarrel'+('A' if (suffix in ('RF','LA')) else 'B')+side)
(dest/'interference.json').write_text(json.dumps(hits,indent=1)+'\n')
(dest/'dimensions.json').write_text(json.dumps(gaps,indent=2)+'\n')
App.closeDocument(doc.Name)
assert max(hits.values())<.001
