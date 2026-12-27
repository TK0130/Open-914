"""Bound each full rocker stroke against the box, gasket, bail and revised head."""
from box_fit import *
def audit(metal=None,prefix='box'):
    if metal is None:metal=kit()
    active=read_set(dest/'BankService.FCStd',{prefix+kind+st for prefix in ('GAAdjust','GALocknut','GAPathPush') for kind in 'IE' for st in cy.order})
    events=data(dest/'cycle-events.json')
    out={}
    for st,(_,offset,num) in cy.order.items():
        s=1 if st[1]=='R' else -1
        body={key:metal['GAForm'+key+st[1]] for key in ('Cork','Cover','Bail','Head')}
        for kind in 'IE':
            tag=kind+st
            pivot=datum+V(0,318*s,-29)
            lever=metal['GAFormLever'+tag]
            arm=Part.makeCompound([lever,active['GAAdjust'+tag],active['GALocknut'+tag]])
            rod=active['GAPathPush'+tag]
            hi=cy.lift(tag,offset+events[tag[:2]]['peak_deg'])[1]
            def sweep(a):
                rise,b=cy.arm(tag,a)
                q=spun(arm,X,s*math.degrees(a),pivot)
                p=moved(spun(rod,X,s*math.degrees(b),datum+V(0,s*50,-98)),s*rise*Y)
                return Part.makeCompound([q,p])
            # Endpoint speed for the pushrod is bounded by 55 mm/rad from
            # the ball-center equations, including the two drilled tips.
            # Use the larger of that bound and the farthest rocker box corner.
            bbox=arm.optimalBoundingBox(False)
            radius=max(55.,max(math.hypot(y-pivot.y,z-pivot.z)
                for y in (bbox.YMin,bbox.YMax) for z in (bbox.ZMin,bbox.ZMax)))
            samples={}
            def distances(a):
                if a not in samples:
                    q=sweep(a)
                    samples[a]={key:q.distToShape(r)[0] for key,r in body.items()}
                return samples[a]
            first=distances(0.)
            last=distances(hi)
            print(tag,'rest',first,'peak',last,flush=True)
            intervals=[]
            def verify_arc(start,end):
                mid=(start+end)/2
                gap=min(distances(mid).values())
                lower=gap-radius*(end-start)/2
                if lower>.001 or gap<=.001 or end-start<1.e-5:
                    intervals.append([start,end,mid,gap,lower])
                else:
                    verify_arc(start,mid)
                    verify_arc(mid,end)
            if min(*first.values(),*last.values())>.001:verify_arc(0.,hi)
            out[tag]=dict(cylinder=num,max_rad=hi,speed_bound=radius,intervals=intervals,
                samples=[dict(angle_rad=a,gap_mm=d) for a,d in sorted(samples.items())],
                lower_mm=min((r[-1] for r in intervals),default=0))
            print('bounded',tag,len(samples),out[tag]['lower_mm'],flush=True)
    (dest/(prefix+'-motion.json')).write_text(json.dumps(out,indent=2)+'\n')
    assert min(r['lower_mm'] for r in out.values())>.001
if __name__=='__main__':audit()
