"""Tessellate the checked surfaces at display resolution."""
from surf import *
def mesh(k,q,offset=O,color='#c43420'):
    m=MeshPart.meshFromShape(Shape=q,LinearDeflection=.22,AngularDeflection=.14,Relative=False)
    vs,fs=m.Topology
    print(k,len(vs),len(fs),flush=True)
    return [k,k,color,[[round(c,4) for c in p] for p in vs],fs,list(offset)]
if __name__=='__main__':
    keys=sys.argv[1:] or ['E01R','E03R','E02R']
    out=[mesh(k,fetch(k)) for k in keys]
    (build/'Outer-review.json').write_text(json.dumps(out))
