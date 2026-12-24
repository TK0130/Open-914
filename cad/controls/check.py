"""Audit installed controls, both seats and all their neighbours, in mm."""
from common import *
master=dest.parent/'master'
meta=json.loads((master/'parts.json').read_text())
doc=App.openDocument(str(master/'Open914.FCStd'))
car={r['key']:doc.getObject(r['native']).Shape for r in meta if r['base']}
standalone=App.openDocument(str(dest/'Controls.FCStd'))
for o in standalone.Objects:
    q=car[o.Name]
    assert len(q.Faces)==len(o.Shape.Faces) and abs(q.Volume-o.Shape.Volume)<.001,o.Name
App.closeDocument(standalone.Name)
selected=set(json.loads((dest/'parts.json').read_text()))
selected.update(r['key'] for r in meta if r['group']=='Seats' and r['base'])
assert len(selected)==96
hits={}
for k,j in itertools.combinations(car,2):
    if k not in selected and j not in selected:continue
    q,t=car[k],car[j]
    if not q.BoundBox.intersect(t.BoundBox):continue
    v=sum(abs(s.Volume) for s in q.common(t).Solids)
    if v>.001:print('COLLISION',k,j,round(v,4),flush=True)
    hits[k+' '+j]=round(v,6)
    if len(hits)%100==0:print(len(hits),k,j,flush=True)
print('Tests',len(hits),'worst',max(hits.values()),flush=True)
(dest/'interference.json').write_text(json.dumps(hits,indent=1)+'\n')
gaps={}
for a,b in [('OuterSliderL','SeatShellL'),('InnerSliderR','SeatShellR'),
            ('ParkGrip','SeatWingBL'),('ParkLever','SeatShellL'),('ParkLever','C06L'),
            ('ClutchArm','ToeBoard'),('BrakeArm','ToeBoard'),('GearLever','ShiftGaiter'),
            ('GearLever','C03'),('ShiftHousing','C03'),('PedalShaft','BrakeSleeve'),
            ('ClutchTube','SelectorRod'),('InnerLowerL','C16LI'),('OuterLowerR','C04')]:
    d=car[a].distToShape(car[b])[0]
    gaps[a+' '+b]=round(d,5)
    print(a,b,d,flush=True)
(dest/'dimensions.json').write_text(json.dumps(gaps,indent=2)+'\n')
App.closeDocument(doc.Name)
assert max(hits.values())<.001
