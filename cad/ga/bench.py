"""Validate and export separate review assemblies."""
from common import *
import numpy as np

def save_study(title,tol=.018,check=None,angles=None):
    doc=App.newDocument(title)
    meta={}
    for k,(q,row) in parts.items():
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+row[0]
        o.Shape=q
        for key,value in dict(Tracker=row[1],CADCategory='image reference CAD',DisplayColor=row[2],
                              EvidencePath='cad/ga/README.md').items():
            o.addProperty('App::PropertyString',key,'Open914')
            setattr(o,key,value)
        mesh=MeshPart.meshFromShape(Shape=q,LinearDeflection=tol,AngularDeflection=(angles or {}).get(k,.12),Relative=False)
        assert mesh.isSolid(),k
        v,f=mesh.Topology
        np.savez(stage/(k+'.npz'),v=np.asarray(v),f=np.array(f,dtype=np.int32))
        meta[k]=row
    doc.recompute()
    doc.saveAs(str(dest/(title+'.FCStd')))
    (dest/(title.lower()+'.json')).write_text(json.dumps(meta,indent=2)+'\n')
    export_checked(dest/(title+'.step'),doc.Objects,check)
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(dest/(title+'.FCStd')))
    shapes={o.Name:verify(o.Shape,o.Name) for o in doc.Objects}
    assert shapes.keys()==meta.keys()
    boxes={k:q.optimalBoundingBox(False) for k,q in shapes.items()}
    clashes={}
    for a,b in itertools.combinations(shapes,2):
        if not boxes[a].intersect(boxes[b]):continue
        value=sum(abs(s.Volume) for s in shapes[a].common(shapes[b]).Solids)
        if value>.001:print('COLLISION',a,b,value,flush=True)
        clashes[a+' '+b]=round(value,6)
    assert max(clashes.values(),default=0)<.001
    (dest/(title.lower()+'-fit.json')).write_text(json.dumps(clashes,indent=2)+'\n')
    App.closeDocument(doc.Name)
