"""Compare the valve rim with the crown plane at 0.25 degree increments.
Recheck the limiting poses directly on the dished piston and inclined valve.
"""
from inclined_fit import *
import cycle as cy
from cycle_check import pose
from math import sin

def inspect():
    pistons=read_set(dest/'BankService.FCStd',{'GAPiston'+v[0] for v in cy.order.values()})
    gear=get('InclinedGear')
    results={}
    for st,(p,phase,num) in cy.order.items():
        s=1 if st[-1]=='R' else -1
        axis=V(0,s*cos(radians(inclination)),-sin(radians(inclination)))
        for kind in 'IE':
            tag=kind+st
            valve=gear['GASlopeValve'+tag]
            b=valve.optimalBoundingBox(False)
            edge=b.YMin if s>0 else -b.YMax
            def separation(t):
                return edge-abs(axis.y)*cy.lift(tag,t+phase)[3]-cy.crown(t)
            samples=[separation(i/4) for i in range(2880)]
            i=samples.index(min(samples))
            a=i/4-.25;b=i/4+.25
            for _ in range(25):
                u=(2*a+b)/3;v=(2*b+a)/3
                if separation(u)<separation(v):b=v
                else:a=u
            t=(a+b)/2
            angle=(t+phase)%720
            key='GAPiston'+p
            piston=pose(key,pistons[key],angle)
            lift=cy.lift(tag,angle)[3]
            limit=moved(valve,-lift*axis)
            gap=limit.distToShape(piston)[0]
            results[tag]=dict(cylinder=num,piston=p,angle_deg=angle,lift_mm=lift,edge_mm=edge,
                sampled_plane_gap_mm=min(samples),refined_plane_gap_mm=separation(t),
                solid_gap_mm=gap,overlap_mm3=volume(piston,limit))
            print(tag,results[tag],flush=True)
    (dest/'inclined-piston.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':inspect()
