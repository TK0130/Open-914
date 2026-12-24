"""Check the trial assembly against all active master occurrences, in mm."""
from common import *
master=dest.parent/'master'
case=App.openDocument(str(dest/'Cooling.FCStd'))
car=App.openDocument(str(master/'Open914.FCStd'))
air={o.Name:o.Shape for o in case.Objects}
limits={k:q.optimalBoundingBox(False) for k,q in air.items()}
rows=[r for r in json.loads((master/'parts.json').read_text()) if r['base']]
report=dict(crank_xyz=list(datum),active_master=len(rows),cooling=len(air),
            intersections_mm3={},tested_pairs=0,sections=[])
hits=report['intersections_mm3']
for row in sorted(rows,key=lambda r:r['key'].startswith('GA')):
    q=car.getObject(row['native']).Shape
    if not any(b.intersect(q.BoundBox) for b in limits.values()):continue
    bounds=q.optimalBoundingBox(False)
    for k,b in limits.items():
        if not b.intersect(bounds):continue
        report['tested_pairs']+=1
        overlap=sum(abs(s.Volume) for s in air[k].common(q).Solids)
        if overlap>.001:
            pair=k+' '+row['key']
            hits[pair]=round(overlap,5)
            print(pair,hits[pair],flush=True)
for y,z in [(0,0),(110,0),(-110,0),(0,-108),(0,108),(-220,117),(210,90)]:
    probe=line(datum+V(-320,y,z),datum+V(-150,y,z))
    def clip(q):
        if q.BoundBox.intersect(probe.BoundBox):
            a=q.common(probe)
            if a.Edges:return a.BoundBox
    wall='C05' if z<25 else 'R01'
    cut=clip(car.getObject(wall).Shape)
    candidates=[(c.XMin,k) for k,q in air.items() if (c:=clip(q)) is not None]
    if not candidates or cut is None:continue
    start,k=min(candidates)
    report['sections'].append(dict(y=y,z=z+datum.z,wall=wall,wall_aft_x=round(cut.XMax,4),
        item=k,forward_x=round(start,4),gap_mm=round(start-cut.XMax,4)))
print(report['sections'],flush=True)
(dest/'cooling-space.json').write_text(json.dumps(report,indent=2)+'\n')
assert not any(pair.split()[1].startswith('GA') for pair in hits)
# Plan section at crank height. Export the actual clipped B-rep wires.
curves={}
for key,q in {**air,**{k:car.getObject(k).Shape for k in ('C05','GACaseL','GACaseR','GACrank')}}.items():
    if not q.BoundBox.ZMin<datum.z<q.BoundBox.ZMax:continue
    loops=[]
    for w in q.slice(Z,datum.z):
        assert w.isClosed(),key
        loops.append([[round(p.x,4),round(p.y,4)] for p in w.discretize(Deflection=.012)])
    if loops:curves[key]=loops
(stage/'cooling-cut.json').write_text(json.dumps(curves))
App.closeDocument(case.Name)
App.closeDocument(car.Name)
