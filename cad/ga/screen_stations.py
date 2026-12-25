"""Recheck actual glass and ledge stations in the inclined windshield plane."""
from tub_check import *
from sweep_layout import glass
def inspect():
    z=zipfile.ZipFile(dest/'CircuitFit.FCStd')
    # Work in the 34 degree frame, without presuming that the outer glass
    # dimensions are those of the clear aperture.
    model={k:spun(moved(unpack(z,k),-V(*glass)),Y,34) for k in ['G01','U04','G02']}
    def section(k,axis,t):
        v=[p.Point for c in model[k].slice(axis,t) for p in c.Vertexes]
        return sorted(set(round(p.x if axis==Y else p.y,4) for p in v))
    out={}
    for k in model:
        mid=section(k,Y,0)
        upper=section(k,X,670.)
        print(k,mid[:7],mid[-7:],upper[:7],upper[-7:])
        out[k]=dict(centre_mm=mid,upper_mm=upper)
    def opening(axis):
        v=out['U04'][axis]
        split=0 if axis=='upper_mm' else 350
        return min(x for x in v if x>split)-max(x for x in v if x<split)
    out['opening_mm']=[opening('centre_mm'),opening('upper_mm')]
    print(out['opening_mm'])
    (dest/'screen-stations.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':inspect()
