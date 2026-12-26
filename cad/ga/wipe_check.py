"""Cross-check the tightest sampled lever and tie gaps on saved solid geometry."""
from front_comparison import *
from wipe_path import *
def inspect():
    items=read_set(dest/'CowlBay.FCStd')
    sampled=data(dest/'wipe-gaps.json')
    groups=data(dest/'wipe-motion.json')['moving']
    u=V(cos(radians(alpha)),0,sin(radians(alpha)))
    report={}
    for pair in ('WipeLeverL U03','WipeLeverR U03','WipeTie AirBox','WipeLeverL U01','WipeLeverR U01'):
        a,b=pair.split()
        deg=sampled[pair]['crank_deg']
        angle,x,y,dx,dy=positions(deg)[groups[a]]
        centre=V(*origin)+x*u+y*Y
        q=moved(spun(items[a],u.cross(Y),angle,centre),dx*u+dy*Y)
        gap,p,_=q.distToShape(items[b])
        v=volume(q,items[b])
        report[pair]=dict(crank_deg=deg,gap_mm=round(gap,5),common_mm3=v,
                          nearest_mm=[[round(x,4) for x in vtx] for vtx in p[0]])
        print(pair,deg,gap,v,flush=True)
        assert gap>0 and abs(gap-sampled[pair]['mm'])<.15 and v<.001
    (dest/'wipe-solid.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':inspect()
