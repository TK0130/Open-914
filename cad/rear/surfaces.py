"""Bidirectional checks of 3D trims and supporting surfaces when volume integration is sensitive."""
from pathlib import Path
import json
import FreeCAD as App,Part
import numpy as np
here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
def signature(face):
    # Match by physical boundary data independently of the order of STEP entities.
    pts=[]
    for edge in face.Edges:
        a,b=edge.ParameterRange
        pts.extend([list(edge.valueAt(t)) for t in (a,(a+b)*.5,b)])
    return np.array(pts).mean(axis=0)
def samples(face):
    # Evaluate on the exact surface at UV locations inside the trim. A 3D mesh
    # provides additional coordinates for narrow strips that a regular grid can miss.
    surf=face.Surface
    u,v,s,t=face.ParameterRange
    for a in np.linspace(u,v,7)[1:-1]:
        for b in np.linspace(s,t,7)[1:-1]:
            if face.isPartOfDomain(a,b):yield surf.value(a,b)
    vertices,tris=face.tessellate(.18)
    for i,j,k in tris[::max(1,len(tris)//20)]:
        p=(vertices[i]+vertices[j]+vertices[k])/3.
        yield surf.value(*surf.parameter(p))
def distance(a,b):
    surface=b.Surface
    return [(p-surface.value(*surface.parameter(p))).Length for p in samples(a)]
def compare(tag):
    a,b=[Part.read(str(build/(tag+'-'+k+'.brp'))) for k in ('source','reopened')]
    assert a.isValid() and b.isValid() and len(a.Faces)==len(b.Faces)
    rest=[(signature(f),f) for f in b.Faces]
    maximum=0.;total=0;weight=0.
    for face in a.Faces:
        c=signature(face)
        gap,j=min((np.linalg.norm(c-ctr),j) for j,(ctr,f) in enumerate(rest))
        assert gap<.001,(tag,gap)
        _,other=rest.pop(j)
        errors=distance(face,other)+distance(other,face)
        assert errors and max(errors)<.001,(tag,max(errors,default=None))
        total+=len(errors)
        maximum=max(maximum,max(errors))
        weight+=max(errors)*face.Area
    assert not rest and weight<.1,(tag,weight)
    return dict(faces=len(a.Faces),samples=total,max_surface_distance_mm=maximum,area_weighted_distance_mm3=weight)
if __name__=='__main__':
    report={}
    for key,part in [('E09','Deck'),('B06','RearPad')]:
        for name in (part,'RearSet','Open914'):
            tag=name+'-'+key
            report[tag]=compare(tag)
            print(tag,report[tag],flush=True)
    (here/'surfaces.json').write_text(json.dumps(report,indent=2)+'\n')
