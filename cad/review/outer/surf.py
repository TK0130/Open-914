"""Cubic tensor-product panels, built from interpolation nets in millimetres."""
import sys,json,math
from pathlib import Path
import numpy as np
import FreeCAD as App, Part, Import, MeshPart
from math import sqrt,cos,sin,pi
here=Path(__file__).resolve().parent
root=here.parents[2]
build=root/'build'
build.mkdir(exist_ok=True)
sys.path.insert(0,str(here.parent/'chassis'))
from forms import V,O,X,Y,Z,spun,moved,slab,profile,cyl,box,strip,index,lathe

def basis(x,t,d):
    x=np.asarray(x).reshape(-1,1)
    a=np.array((t[:-1]<=x)&(x<t[1:]),float)
    for k in range(1,d+1):
        n=len(t)-k-1
        a=a[:,:n]*(x-t[:n])/np.maximum(t[k:-1]-t[:n],1.e-16)+a[:,1:]*(t[k+1:]-x)/np.maximum(t[k+1:]-t[1:n+1],1.e-16)
    a[x[:,0]==t[-1],-1]=1
    return a

def matrix(n,axis=None):
    x=np.linspace(0,1,n) if axis is None else np.array(axis,dtype=float)
    x=(x-x[0])/(x[-1]-x[0])
    d=min(3,n-1)
    t=np.r_[np.zeros(d+1),[np.mean(x[i:i+d]) for i in range(1,n-d)],np.ones(d+1)]
    u,m=np.unique(t,return_counts=True)
    return np.linalg.inv(basis(x,t,d)),u.tolist(),m.tolist(),d

def surface(a,u=None,v=None):
    p,uk,um,ud=matrix(len(a),u);q,vk,vm,vd=matrix(len(a[0]),v)
    ctrl=np.einsum('ij,jkc,lk->ilc',p,a,q,optimize=True)
    s=Part.BSplineSurface()
    s.buildFromPolesMultsKnots([[V(*b) for b in row] for row in ctrl],um,vm,uk,vk,False,False,ud,vd)
    return s
def tab(points):
    a=np.asarray(points,float);x=a[:,0];y=a[:,1:];m,k,counts,d=matrix(len(a),x)
    knots=np.repeat(k,counts);p=m@y
    def sample(t):
        v=np.clip((np.atleast_1d(t)-x[0])/(x[-1]-x[0]),0,1)
        q=basis(v,knots,d)@p
        return q[0] if np.ndim(t)==0 else q
    return sample

def close(faces,key):
    sh=Part.makeCompound(faces)
    sh.sewShape()
    assert len(sh.Shells)==1 and sh.Shells[0].isClosed(),(key,len(sh.Shells),len(sh.Faces),'open shell')
    solid=Part.makeSolid(sh.Shells[0])
    if solid.Volume<0:solid.reverse()
    assert solid.isValid() and solid.Volume>0,(key,'invalid solid',solid.Volume)
    return solid

class Panel:
    def __init__(self,key):
        self.key=key;self.patches=[];self.outside=[]
    def add(self,a,u=None,v=None,reverse=False,back=None,t=1,tag=''):
        a=np.asarray(a,dtype=float)
        if back is None:
            du=np.gradient(a,axis=0,edge_order=2);dv=np.gradient(a,axis=1,edge_order=2)
            n=np.cross(du,dv)
            n/=np.linalg.norm(n,axis=2,keepdims=True)
            back=a+n*t*(1 if reverse else -1)
        back=np.array(back)
        self.patches.append((a,back,u,v,tag))
    def make(self):
        inputs={};faces=[]
        for a,b,u,v,tag in self.patches:
            s=surface(a,u,v);r=surface(b,u,v)
            front=s.toShape();back=r.toShape()
            self.outside.append((tag,front))
            faces.extend([front,back])
            for i,j in [(0,0),(0,-1),(1,0),(1,-1)]:
                # Common boundaries are sewn directly. All free borders close onto the reverse.
                aa=a[j] if i==0 else a[:,j]
                bb=b[j] if i==0 else b[:,j]
                edge=tuple(sorted([tuple(np.round(aa[k],5)) for k in [0,-1]]))
                if edge in inputs:
                    del inputs[edge]
                else:inputs[edge]=(np.stack([aa,bb],axis=1),v if i==0 else u)
        for a,u in inputs.values():faces.append(surface(a,u).toShape())
        return close(faces,self.key)

def check(q,key):
    assert len(q.Solids)==1 and q.Volume>0 and q.isValid(),(key,len(q.Solids),q.Volume)
    return q.Solids[0]

def store_panel(key,q):
    q=check(q,key)
    q.exportBrep(str(build/(key+'-outer.brp')))
    print(key,'volume',round(q.Volume),q.optimalBoundingBox(False),flush=True)
def fetch(key):
    return Part.read(str(build/(key+'-outer.brp')))

