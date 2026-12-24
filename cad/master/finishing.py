"""Display normals only. Do not move the frame, fill holes or soften the cut edges."""
import numpy as np

def normals(v,f):
    tri=v[f].astype(float)
    a,b,c=tri.transpose(1,0,2)
    raw=np.cross(b-a,c-a)
    length=np.linalg.norm(raw,axis=1)
    unit=raw/np.maximum(length[:,None],1e-16)
    # Angle weighting keeps long, skinny triangles from dominating the highlights.
    n=np.zeros((len(v),3))
    for i in range(3):
        x=tri[:,(i+1)%3]-tri[:,i]
        y=tri[:,(i+2)%3]-tri[:,i]
        angle=np.arctan2(length,(x*y).sum(1))
        np.add.at(n,f[:,i],angle[:,None]*unit)
    def normalize(m):
        return m/np.maximum(np.linalg.norm(m,axis=1)[:,None],1e-16)
    n=normalize(n)
    # Smooth across short edges on the same curved face, excluding opposing
    # surfaces of the wall and the edges of bores and return lips.
    left=f.ravel()
    right=np.roll(f,1,axis=1).ravel()
    weight=np.clip(((n[left]*n[right]).sum(1)-.92)/.08,0,1)**2
    weight/=1+((v[left]-v[right])**2).sum(1)/25
    for _ in range(3):
        out=n*2
        np.add.at(out,left,n[right]*weight[:,None])
        np.add.at(out,right,n[left]*weight[:,None])
        n=normalize(out)
    return n
