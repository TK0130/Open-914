"""Enclose the relative motion of each forged rocker and moving valve group."""
from box_fit import *
def run():
    gear=read_set(dest/'CupArms.FCStd')
    rows={}
    for tag in [k+st for st in cy.order for k in 'IE']:
        s=1 if tag[-1]=='R' else -1
        lever=gear['GAFormLever'+tag]
        names=['GA'+k+tag for k in ('Valve','Retainer','Lock1','Lock2')]
        rows[tag]=(lever,s,names)
    parts=read_set(dest/'BankService.FCStd',{k for _,_,keys in rows.values() for k in keys})
    report={}
    for tag,(lever,s,keys) in rows.items():
        group=Part.makeCompound([parts[k] for k in keys])
        peak=sum(cy.spec[tag[0]][:2])/2
        upper=cy.lift(tag,peak+cy.order[tag[1:]][1])[1]
        pivot=datum+V(0,318*s,-29)
        b=lever.optimalBoundingBox(False)
        # 45 mm/rad bounds the valve tip speed for the computed rocker
        # angles (under 0.29 rad), with either edge of the adjuster in contact.
        speed=45+max(math.hypot(y-pivot.y,z-pivot.z) for y in (b.YMin,b.YMax) for z in (b.ZMin,b.ZMax))
        spans=[]
        def check_interval(lo,hi):
            mid=(lo+hi)*.5
            l=max(0.,cy.travel(tag[0],mid,cy.spec[tag[0]][2]))
            a=spun(lever,X,s*math.degrees(mid),pivot)
            gap=a.distToShape(moved(group,-s*l*Y))[0]
            lower=gap-speed*(hi-lo)*.5
            if lower<=.001:
                assert gap>.001 and hi-lo>1.e-6,(tag,lo,hi,gap)
                check_interval(lo,mid)
                check_interval(mid,hi)
            else:spans.append([lo,hi,mid,gap,lower])
        check_interval(0,upper)
        print(tag,len(spans),min(r[-1] for r in spans),flush=True)
        report[tag]=dict(intervals=spans,max_rad=upper,speed_bound=speed,lower_mm=min(r[-1] for r in spans))
    (dest/'box-valves.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':run()
