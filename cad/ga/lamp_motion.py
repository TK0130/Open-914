"""Screen the revised four-bar lift. Requires numpy, python-fcl and built browser meshes."""
from pathlib import Path
import numpy as np
import json, math
import fcl
from functools import lru_cache
here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
def data(file):return json.loads(file.read_text())
pose=data(here/'body-pose.json')
study=data(here.parent/'lighting-dimensions.json')['study']
def point(key):return np.array([study[key+'_x']+pose['L06R'],0.,study[key+'_z']])
P,M=point('axle'),point('crank')
C=P+np.array([study['rocker_dx'],0.,study['rocker_dz']])
def rot(a):
    c,s=np.cos(np.radians(a)),np.sin(np.radians(a))
    return np.array([[c,0,s],[0,1.,0],[-s,0,c]])
def angle(v):return math.degrees(math.atan2(v[2],v[0]))
norm=np.linalg.norm
stop=study['lift_deg']
D=P+rot(stop)@(C-P)
throw=(norm(D-M)-norm(C-M))/2
span=norm(C-M)+throw
phase=angle(C-M)+180
sweep=phase-angle(D-M)
B0=M+rot(-phase)@np.array([throw,0,0])
@lru_cache(None)
def obj(k):
    folder='ga' if k.startswith(('Lift','Bay','Trough','Fit')) else 'master-mesh'
    with np.load(build/folder/(k+'.npz')) as m:
        v=m['v'].astype(float)+[pose.get(k,0),0,0]
        f=m['f'].astype(np.int32)
    b=fcl.BVHModel()
    b.beginModel(len(f),len(v))
    b.addSubModel(v,f)
    b.endModel()
    return fcl.CollisionObject(b)
def location(a,p,d=(0,0,0)):
    t=p-rot(a)@p+d
    return [round(a,8),round(t[0],8),round(t[2],8)]
def solve(u):
    B=M+rot(u*sweep)@(B0-M)
    v=B-P
    h=(norm(C-P)**2-span**2+norm(v)**2)/(2*norm(v))
    axis=v/norm(v)
    joint=P+axis*h+np.cross([0,1,0],axis)*math.sqrt(norm(C-P)**2-h*h)
    delta=(angle(C-P)-angle(joint-P)+180)%360-180
    rod=angle(C-B0)-angle(joint-B)
    assert abs(norm(joint-B)-span)<1e-6 and abs(norm(joint-P)-norm(C-P))<1e-6
    return dict(angle=round(delta,5),pod=location(delta,P),motor=location(u*sweep,M),
                link=location(rod,B0,B-B0))

def inspect():
    meta=data(here/'lampmount.json')
    motion={}
    for s in 'RL':
        for k in ['LiftL0%d'%i for i in range(1,6)]+['E07']:motion[k+s]='pod'
        motion['L06'+s]='motor'
        for i in (7,8,9):motion['L0%d'%i+s]='link'
    fixed=['LiftNose','B01','B02','FitE05','BayTube','BayWire']
    for s in 'RL':
        fixed.extend(k+s for k in ['F05','Brow','BayRail','L12','L13','TroughStep','FitE01'])
        fixed.extend(k for k in meta if k.endswith(s) and k not in motion)
    samples=[]
    for i in range(31):
        r=solve(i/30)
        for k,group in motion.items():
            a,tx,tz=r[group]
            obj(k).setTransform(fcl.Transform(rot(a),np.array([tx,0.,tz])))
        hits=[]
        for k,group in motion.items():
            for j in fixed+[h for h,g in motion.items() if g!=group and h<k]:
                if fcl.collide(obj(k),obj(j),fcl.CollisionRequest(),fcl.CollisionResult()):
                    hits.append(k+' '+j)
        r['mesh_contacts']=hits
        samples.append(r)
        if i in [0,10,20,30]:print(i,r['angle'],hits,flush=True)
    out=dict(axis=list(P),motor_axis=list(M),rod_mm=span,throw_mm=throw,moving=motion,fixed=fixed,poses=samples)
    (here/'lamp-motion.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Contacts',sorted({k for r in samples for k in r['mesh_contacts']}))
if __name__=='__main__':inspect()
