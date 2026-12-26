"""True horizontal cut through all four barrels, plus model-derived stations."""
from common import *
doc=App.openDocument(str(dest/'GA20.FCStd'))
shapes={o.Name:o.Shape for o in doc.Objects}
bounds={k:q.optimalBoundingBox(False) for k,q in shapes.items()}
paths={}
for key,shape in shapes.items():
    bb=bounds[key]
    if not bb.ZMin<datum.z<bb.ZMax:continue
    curves=[]
    for wire in shape.slice(Z,datum.z):
        assert wire.isClosed(),key
        pts=wire.discretize(Deflection=.015)
        curves.append([[round(pt.x-datum.x,4),round(pt.y,4)] for pt in pts])
    if curves:paths[key]=curves
print('Sectioned',len(paths),flush=True)
(stage/'cut.json').write_text(json.dumps(paths))
# Use the cylinder's longest cylindrical surface and saved pin centrelines.
def bore_diameter(q):
    cylinders=[f for f in q.Faces if isinstance(f.Surface,Part.Cylinder)]
    return 2*max(cylinders,key=lambda f:f.BoundBox.YLength).Surface.Radius
info={}
for side in 'LR':
    a,b=[bounds['GAPin'+side+k].Center for k in 'FA']
    span=abs(b.x-a.x)
    stroke=abs(b.y-a.y)
    bores=[bore_diameter(shapes['GABarrel'+k+side]) for k in 'AB']
    assert all(abs(q-94)<1e-6 for q in bores)
    assert abs(stroke-71)<1e-6 and abs(span-124)<1e-6
    info[side]=dict(bore_mm=bores,stroke_mm=round(stroke,4),pitch_mm=round(span,4),
                    pin_axis_x_mm=[round(v.x,4) for v in (a,b)],
                    deck_at_tdc_mm=round(abs(bounds['GABarrelA'+side].Center.y)+bounds['GABarrelA'+side].YLength/2-abs(a.y)-pin_height,4))
info['displacement_cc']=round(sum(pi*d*d*b['stroke_mm']/4000 for b in info.values() for d in b['bore_mm']),3)
(dest/'stations.json').write_text(json.dumps(info,indent=2)+'\n')
print(info,flush=True)
App.closeDocument(doc.Name)
