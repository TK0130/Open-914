"""Cross cuts of the exported skins, including the inner and return edges, separated by station."""
from compile_panels import *
from collections import Counter
import csv
stations=sorted(set(range(-1100,2600,150))|{-1190,-1019,-940,-510,-65,80,1120,1195,1940,2470,2520,2600})
doc=App.openDocument(str(here/'Outer.FCStd'))
curves=App.newDocument('Stations')
objects=[];rows=[]
for i,x in enumerate(stations):
    pts=[V(x,y,z) for y,z in [(-1000,0),(1000,0),(1000,800),(-1000,800),(-1000,0)]]
    plane=Part.Face(Part.makePolygon(pts))
    cuts=[]
    for ob in doc.Objects:
        b=ob.Shape.BoundBox
        if not b.XMin<x<b.XMax:continue
        edges=ob.Shape.section(plane).Edges
        if not edges:continue
        cuts.extend(edges)
        for j,e in enumerate(edges):
            for l,v in enumerate(e.discretize(Number=max(2,int(math.ceil(e.Length/6))+1))):
                assert abs(x-v.x)<.01
                rows.append([x,ob.Name,j,l,round(v.y,4),round(v.z,4)])
    assert cuts,x
    obj=curves.addObject('Part::Feature','Station%03d'%i)
    obj.Label='Section X = %+d mm'%x
    obj.Shape=Part.makeCompound(cuts)
    objects.append(obj)
    print(x,len(cuts),flush=True)
curves.recompute()
path=here/'sections.step'
Import.export(objects,str(path))
test=Part.read(str(path))
assert test.isValid() and len(test.Edges)==sum(len(o.Shape.Edges) for o in objects)
assert all(o.Label in path.read_text() for o in objects)
print('sections',len(objects),'edges',len(test.Edges),'points',len(rows),flush=True)
with (here/'sections.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['station_x_mm','panel','edge','sample','y_mm','z_mm']);w.writerows(rows)

