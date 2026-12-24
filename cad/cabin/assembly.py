"""Regenerate the standalone occurrence set, STEP, BOM mapping and mesh audit."""
from core import *
from cards import cards
from dash import dash
from controls import controls
from instruments import instruments
import numpy as np

def write(name,data):
    (folder/name).write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':
    for fn in (dash,controls,instruments,cards):fn()
    doc=App.newDocument('Cabin')
    summary={}
    meta={k:r for k,(q,r) in parts.items()}
    write('parts.json',meta)
    for k,(q,(name,row,col,offset,group)) in parts.items():
        ob=doc.addObject('Part::Feature',k)
        ob.Label=k+'  '+name
        ob.Shape=q
        for key,value in dict(Tracker=row,DisplayColor=col,StudyGroup=group,CADCategory='image reference CAD',
                              EvidencePath='cad/cabin/README.md').items():
            ob.addProperty('App::PropertyString',key,'Open914')
            setattr(ob,key,value)
        m=MeshPart.meshFromShape(Shape=q,LinearDeflection=.003 if k.endswith("Scale") else .025,AngularDeflection=.065 if k.endswith("Scale") else .145,Relative=False)
        summary[k]=dict(volume_mm3=q.Volume,faces=len(q.Faces),closed=m.isSolid(),
                        mesh_area_delta=abs(m.Area/q.Area-1))
        if not m.isSolid() or summary[k]['mesh_area_delta']>.002:print('MESH',k,summary[k],flush=True)
        vertices,faces=m.Topology
        np.savez(work/(k+'.npz'),v=np.asarray(vertices,dtype='float64'),f=np.array(faces,dtype=np.int32))
    doc.recompute()
    path=folder/'Cabin.FCStd'
    doc.saveAs(str(path))
    write('checks.json',summary)
    export_checked(folder/'Cabin.step',doc.Objects)
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(path))
    assert set(o.Name for o in doc.Objects)==set(parts)
    for obj in doc.Objects:
        q=verify(obj.Shape,obj.Name)
        assert abs(q.Volume-summary[obj.Name]['volume_mm3'])<.001
    App.closeDocument(doc.Name)
    assert all(d['closed'] and d['mesh_area_delta']<.002 for d in summary.values())
    print('Reopened',len(summary),'solids')
