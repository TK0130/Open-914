"""Extract two planes through the saved right-side fasteners."""
from common import *
doc=App.openDocument(str(dest/'Carrier.FCStd'))
meta=json.loads((dest/'carrier.json').read_text())
out={}
for y,group in [(60,'Engine isolators'),(450,'Carrier ends')]:
    rows={}
    for o in doc.Objects:
        if o.Name!='MountBar' and meta[o.Name][-1]!=group:continue
        if not o.Shape.BoundBox.YMin<y<o.Shape.BoundBox.YMax:continue
        loops=[]
        for w in o.Shape.slice(Y,y):
            assert w.isClosed(),o.Name
            loops.append([[round(p.x-1493,4),round(p.z,4)] for p in w.discretize(Deflection=.009)])
        if loops:rows[o.Name]=loops
    out[y]=rows
    print(y,rows.keys(),flush=True)
(stage/'carrier-sections.json').write_text(json.dumps(out))
App.closeDocument(doc.Name)
