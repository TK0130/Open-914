"""Regenerate the standalone occurrence set, STEP, BOM mapping and mesh audit."""
from common import *
sys.path.insert(0,str(dest.parent/'fitments'))
from exchange import check_fit
from rotating import crankshaft,pistons
from castings import barrels,heads
from case import crankcase
from timing import camshaft,follower_train
from rockers import rockers
from valves import valve_gear
from pump import pump
from sump import sump,temperature
from pressure import pressure
from filtration import filtration
folder=dest
work=stage
import numpy as np

def write(name,data):
    (folder/name).write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':
    for fn in (crankcase,crankshaft,pistons,barrels,heads,valve_gear,camshaft,follower_train,rockers,pump,sump,temperature,pressure,filtration):fn()
    doc=App.newDocument('GA20')
    summary={}
    meta={k:r for k,(q,r) in parts.items()}
    write('parts.json',meta)
    for k,(q,(name,row,col,offset,group)) in parts.items():
        ob=doc.addObject('Part::Feature',k)
        ob.Label=k+'  '+name
        ob.Shape=q
        for key,value in dict(Tracker=row,DisplayColor=col,StudyGroup=group,CADCategory='image reference CAD',
                              EvidencePath='cad/ga/README.md').items():
            ob.addProperty('App::PropertyString',key,'Open914')
            setattr(ob,key,value)
        m=MeshPart.meshFromShape(Shape=q,LinearDeflection=.025,AngularDeflection=.045 if k=='GAFilterSeal' else .115 if 'Ball' in k else .145,Relative=False)
        summary[k]=dict(volume_mm3=q.Volume,faces=len(q.Faces),closed=m.isSolid(),
                        mesh_area_delta=abs(m.Area/q.Area-1))
        if not m.isSolid() or summary[k]['mesh_area_delta']>.002:print('MESH',k,summary[k],flush=True)
        vertices,faces=m.Topology
        np.savez(work/(k+'.npz'),v=np.asarray(vertices,dtype='float64'),f=np.array(faces,dtype=np.int32))
    doc.recompute()
    path=folder/'GA20.FCStd'
    doc.saveAs(str(path))
    write('checks.json',summary)
    export_checked(folder/'GA20.step',doc.Objects,check_fit)
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(path))
    assert set(o.Name for o in doc.Objects)==set(parts)
    for obj in doc.Objects:
        q=verify(obj.Shape,obj.Name)
        assert abs(q.Volume-summary[obj.Name]['volume_mm3'])<.001
    App.closeDocument(doc.Name)
    assert all(d['closed'] and d['mesh_area_delta']<.002 for d in summary.values())
    print('Reopened',len(summary),'solids')
