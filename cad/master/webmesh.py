"""Preserve folds on the main and bench-view meshes."""
import numpy as np
def split_creases(v,f):
    # Keep the browser's interpolated normals from crossing sharp folded edges.
    # Copy only indices/vertices for shading. All triangle positions stay fixed.
    tri=v[f].astype(float)
    n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    n/=np.maximum(np.linalg.norm(n,axis=1)[:,None],1e-15)
    faces=np.empty(f.shape,dtype=np.int64)
    vertices=[]
    groups=[[] for _ in v]
    for i,face in enumerate(f):
        direction=n[i]
        for j,k in enumerate(face):
            for normal,idx in groups[k]:
                if direction @ normal > .90:break
            else:
                idx=len(vertices)
                vertices.append(v[k])
                groups[k].append((direction,idx))
            faces[i,j]=idx
    out=np.asarray(vertices)
    assert np.array_equal(out[faces],v[f])
    return out,faces
