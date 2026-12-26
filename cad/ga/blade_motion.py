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
def mesh(k):
    mesh=build/'ga'/(k+'.npz')
    if not mesh.exists():mesh=build/'master-mesh'/mesh.name
    with np.load(mesh) as m:
        v=m['v'].astype(float)+[pose.get(k,0),0,0]
        f=m['f'].astype(np.int32)
    return v,f
@lru_cache(None)
def obj(k):return collision(*mesh(k))
def collision(v,f):
    model=fcl.BVHModel()
    model.beginModel(len(f),len(v))
    model.addSubModel(v,f)
    model.endModel()
    return fcl.CollisionObject(model)
from sweep_layout import *
def inspect():
    motion={k:('blade' if k.startswith(('SweepLip','SweepBridge')) else
               'arm' if k.startswith('SweepArm') else 'head')+k[-1] for k in data('wipersweep.json')}
    fixed=['WipeCapL','WipeCapR','WipeFrame','U01','U03','U04','G01','G04','G02','G03L','G03R','G05L','G05R','G06','G38','G45L','G45R','PostRailL','PostRailR','WipeLeverL','WipeLeverR','WipeSeatL',
           'WipeSeatR','WipeGrommetL','WipeGrommetR']
    fixed+=['JetTipL','JetTipR']
    linkage=data('wipe-motion.json')
    routes=[k for k in data('frontcircuits.json') if k.startswith(('Rain','Flap','Jet'))]
    plane={}
    for hand in 'LR':
        frame,p=placement(hand)['blade']
        n=frame[:,2]
        plane['SweepLip'+hand]=[*n,18.01-n@p]
    out=[]
    gaps={}
    for deg in range(0,361,5):
        sample=dict(angle=deg,mesh_contacts=[])
        placed={}
        drive=linkage['poses'][deg//5]
        for k,g in linkage['moving'].items():
            m=drive[g]
            obj(k).setTransform(fcl.Transform(np.array(m[:9]).reshape(3,3).T,np.array(m[9:])))
            for j in routes:
                gap=fcl.distance(obj(k),obj(j),fcl.DistanceRequest(),fcl.DistanceResult())
                if gap<=0:sample['mesh_contacts'].append(k+' '+j)
                key=k+' '+j
                if key not in gaps or gap<gaps[key]['mm']:
                    gaps[key]=dict(mm=round(gap,5),crank_deg=deg)
        for k,g in motion.items():
            hand=g[-1]
            r,t=move(hand,g[:-1],deg)
            sample[g]=[round(t,10) for t in [*r.T.ravel(),*t]]
            if k.startswith('SweepLip'):
                v,f=mesh(k)
                old=(v-glass)@W
                new=(v@r.T+t-glass)@W
                frame,p=placement(hand)['blade']
                mask=((v-p)@frame)[:,2]<-18.01
                new[mask,2]=old[mask,2]+crown(*new[mask,:2].T)-crown(*old[mask,:2].T)
                placed[k]=collision(new@W.T+glass,f)
            else:
                placed[k]=obj(k)
                placed[k].setTransform(fcl.Transform(r,t))
        for i,k in enumerate(motion):
            for j in fixed+list(motion)[:i]:
                if j in motion and motion[k]==motion[j]:continue
                other=placed[j] if j in placed else obj(j)
                if fcl.collide(placed[k],other,fcl.CollisionRequest(),fcl.CollisionResult()):
                    sample['mesh_contacts'].append(k+' '+j)
                if j in ['G01','U01','G04'] or j in motion and k[-1]!=j[-1]:
                    gap=fcl.distance(placed[k],other,fcl.DistanceRequest(),fcl.DistanceResult())
                    key=k+' '+j
                    if key not in gaps or gap<gaps[key]['mm']:
                        gaps[key]=dict(mm=round(gap,5),crank_deg=deg)
        out.append(sample)
    print('Mesh contacts',sorted({k for r in out for k in r['mesh_contacts']}))
    print(sorted(gaps.items(),key=lambda x:x[1]['mm'])[:10])
    assert all(not r['mesh_contacts'] for r in out)
    (here/'blade-gaps.json').write_text(json.dumps(gaps,indent=2)+'\n')
    (here/'blade-motion.json').write_text(json.dumps(dict(moving=motion,fixed=fixed,plane=plane,routes=routes,poses=out),indent=2)+'\n')
if __name__=='__main__':inspect()
