"""Compare both versions through the same left arm station in vehicle coordinates."""
from tub_check import *

def inspect():
    old=read_set(dest/'HoodFit.FCStd',{'U01','HingeArmL'})
    new=read_set(dest/'HingeTrace.FCStd')['TraceArmL']
    axis=V(*data(dest/'hood-motion.json')['axis'])
    cowl=old['U01']
    results=[]
    for a in [62,74]:
        arms=[spun(s,Y,a,axis) for s in [old['HingeArmL'],new]]
        overlaps=[s.common(cowl) for s in arms]
        # Use the centroid of the just-contacting solid for each pair.
        hit=max(overlaps[int(a==74)].Solids,key=lambda s:abs(s.Volume))
        c=hit.CenterOfMass
        def cut(s):
            loops=s.slice(Y,c.y)
            assert all(w.isClosed() for w in loops)
            return [[[round(p.x,4),round(p.z,4)] for p in w.discretize(Deflection=.005)] for w in loops]
        print(a,c,flush=True)
        results.append(dict(angle=a,center=list(c),cowl=cut(cowl),
                            arms=[cut(s) for s in arms],hits=[cut(s) if s.Solids else [] for s in overlaps]))
    (stage/'trace-sections.json').write_text(json.dumps(results))
if __name__=='__main__':inspect()
