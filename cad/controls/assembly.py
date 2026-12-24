"""Regenerate the standalone occurrence set, STEP, BOM mapping and mesh audit."""
from common import *
from pedals import pedals
from runners import runners
from shift import shift
from winders import winders
from park import park
folder=dest
work=stage
import numpy as np

def write(name,data):
    (folder/name).write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':
    for fn in (shift,pedals,runners,park,winders):fn()
    doc=App.newDocument('Controls')
    summary={}
    meta={k:r for k,(q,r) in parts.items()}
    write('parts.json',meta)
    for k,(q,(name,row,col,offset,group)) in parts.items():
        ob=doc.addObject('Part::Feature',k)
        ob.Label=k+'  '+name
        ob.Shape=q
        for key,value in dict(Tracker=row,DisplayColor=col,StudyGroup=group,CADCategory='image reference CAD',
                              EvidencePath='cad/controls/README.md').items():
            ob.addProperty('App::PropertyString',key,'Open914')
            setattr(ob,key,value)
        m=MeshPart.meshFromShape(Shape=q,LinearDeflection=.025,AngularDeflection=.145,Relative=False)
        summary[k]=dict(volume_mm3=q.Volume,faces=len(q.Faces),closed=m.isSolid(),
                        mesh_area_delta=abs(m.Area/q.Area-1))
        if not m.isSolid() or summary[k]['mesh_area_delta']>.002:print('MESH',k,summary[k],flush=True)
        vertices,faces=m.Topology
        np.savez(work/(k+'.npz'),v=np.asarray(vertices,dtype='float64'),f=np.array(faces,dtype=np.int32))
    doc.recompute()
    path=folder/'Controls.FCStd'
    doc.saveAs(str(path))
    write('checks.json',summary)
    export_checked(folder/'Controls.step',doc.Objects)
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(path))
    assert set(o.Name for o in doc.Objects)==set(parts)
    for obj in doc.Objects:
        q=verify(obj.Shape,obj.Name)
        assert abs(q.Volume-summary[obj.Name]['volume_mm3'])<.001
    App.closeDocument(doc.Name)
    assert all(d['closed'] and d['mesh_area_delta']<.002 for d in summary.values())
    print('Reopened',len(summary),'solids')
