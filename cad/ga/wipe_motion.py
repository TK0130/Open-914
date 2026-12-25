"""Run with python-fcl against the same cowl and mechanism meshes as the browser."""
from pathlib import Path
from functools import lru_cache
import numpy as np
import json,fcl
from wipe_path import *
here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
def data(file):return json.loads((here/file).read_text())
pose=data('body-pose.json')
@lru_cache(None)
def obj(k):
    mesh=build/'ga'/(k+'.npz')
    if not mesh.exists():mesh=build/'master-mesh'/mesh.name
    with np.load(mesh) as m:
        v=m['v'].astype(float)+[pose.get(k,0),0,0]
        f=m['f'].astype(np.int32)
    model=fcl.BVHModel()
    model.beginModel(len(f),len(v))
    model.addSubModel(v,f)
    model.endModel()
    return fcl.CollisionObject(model)
def transform(v):
    a,x,y,dx,dy=v
    c,s=cos(radians(alpha)),sin(radians(alpha))
    axes=np.array([[c,0,-s],[0,1,0],[s,0,c]])
    c,s=cos(radians(a)),sin(radians(a))
    rot=axes@np.array([[c,-s,0],[s,c,0],[0,0,1]])@axes.T
    p=origin+axes@[x,y,0]
    delta=p-rot@p+axes@[dx,dy,0]
    return rot,delta
def inspect():
    motion={'WipeCrank':'crank','WipeLeverL':'left','WipeLeverR':'right',
            'WipeTie':'tie','WipeRod':'link'}
    fixed=[k for k in data('cowlservices.json') if k not in motion and not k.startswith('Pipe')]
    fixed.extend(['U01','U18','U03','U04','G01','G04','FuelCell','FuelBand','FuelExpansion',
                  'DashShelf','DashCarrier','GloveBin','KneeRoll','CrashPad'])
    out=[]
    gaps={}
    active=list(motion)
    for deg in range(0,361,5):
        state=positions(deg)
        sample=dict(angle=deg,sweep=round(state['left'][0],5),mesh_contacts=[])
        for k,g in motion.items():
            rotation,offset=transform(state[g])
            obj(k).setTransform(fcl.Transform(rotation,offset))
            sample[g]=[round(t,10) for t in [*rotation.T.ravel(),*offset]]
        for i,k in enumerate(active):
            for j in fixed+active[:i]:
                if fcl.collide(obj(k),obj(j),fcl.CollisionRequest(),fcl.CollisionResult()):
                    sample['mesh_contacts'].append(k+' '+j)
        # Track closest approaches separately from the intentional drive contact.
        for k in active:
            for j in ['U01','U03','AirBox','AirScroll','FuelCell','FuelExpansion','U18']:
                gap=fcl.distance(obj(k),obj(j),fcl.DistanceRequest(),fcl.DistanceResult())
                assert gap>0,(k,j,deg,gap)
                key=k+' '+j
                if key not in gaps or gap<gaps[key]['mm']:
                    gaps[key]=dict(mm=round(gap,5),crank_deg=deg)
        out.append(sample)
    print('Range',min(p['sweep'] for p in out),max(p['sweep'] for p in out))
    print('Mesh contacts',sorted({k for r in out for k in r['mesh_contacts']}))
    report=dict(throw_mm=throw,rod_mm=rod,lever_mm=reach,pitch_mm=abs(right-left),
                moving=motion,fixed=fixed,poses=out)
    assert all(p['mesh_contacts']==['WipeCrank WipeMotor'] for p in out)
    (here/'wipe-gaps.json').write_text(json.dumps(gaps,indent=2)+'\n')
    (here/'wipe-motion.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':inspect()
