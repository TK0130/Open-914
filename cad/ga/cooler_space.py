"""Probe an explicitly hypothetical cooler position using master solids."""
from common import *
doc=App.openDocument(str(dest.parent/'master'/'Open914.FCStd'))
# Assume the port studs face the fan along X. The outer seal ends then
# meet the existing fan end of the crankcase at X -166 relative to crank.
origin=datum+V(-179.2,36,0)
core=box(origin.x-75,origin.y+65,origin.z-42.5,75,130,85)
report=dict(trial_origin=list(origin),envelope=[75,130,85],core_intersections_mm3={},sections=[])
info=json.loads((dest.parent/'master'/'parts.json').read_text())
for r in info:
    if not r['base']:continue
    q=doc.getObject(r['native']).Shape
    if not q.BoundBox.intersect(core.BoundBox):continue
    overlap=sum(s.Volume for s in core.common(q).Solids)
    if overlap>.001:report['core_intersections_mm3'][r['key']]=round(overlap,3)
for y in [120,145,170]:
    probe=line(datum+V(-290,y,0),datum+V(-70,y,0))
    def clip(key):
        cut=doc.getObject(key).Shape.common(probe)
        assert cut.Edges,key
        return cut.BoundBox
    wall=clip('C05').XMax
    barrel=clip('GABarrelAR').XMin
    report['sections'].append(dict(y=y,z=datum.z,wall_x=round(wall,4),barrel_x=round(barrel,4),gap=round(barrel-wall,4)))
print(report,flush=True)
(dest/'cooler-space.json').write_text(json.dumps(report,indent=2)+'\n')
App.closeDocument(doc.Name)
