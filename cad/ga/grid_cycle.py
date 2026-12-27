"""Track an interior point on each moving retainer against the raised shaft.
Membership certifies an overlap. Absence of this point cannot certify clearance.
"""
from grid_limits import *
import cycle as cy

def examine():
    shafts=read_set(dest/'GridFit.FCStd')
    caps=read_set(dest/'BankService.FCStd',{'GARetainer'+k+h for h in cy.order for k in 'IE'})
    results={}
    for k,cap in caps.items():
        tag=k[-3:]
        s=1 if tag[-1]=='R' else -1
        x=s*(bank_x+(40 if tag[0]=='I' else 84)*(-1 if tag[1]=='A' else 1)+1.3)
        y=317.35*s
        sections=intervals(cap,(x,y,-25),(x,y,25),2)
        z=sections[0][0]+.1
        assert cap.isInside(datum+V(x,y,z),1e-6,False)
        shaft=shafts['GABenchShaft'+tag[1:]]
        spans=intervals(shaft,(x,290*s,z),(x,340*s,z),1)
        hits=[];travel=[]
        for t in range(720):
            lift=cy.lift(tag,t)[3]
            travel.append(lift)
            ay=y-s*lift
            if any(lo+1e-5<ay<hi-1e-5 for lo,hi in spans):hits.append(t)
        for t in (hits[0],hits[-1],hits[len(hits)//2]):
            assert shaft.isInside(datum+V(x,y-s*travel[t],z),1e-6,False)
        results[tag]=dict(point_mm=[x,y,z],shaft_intervals_y_mm=spans,
            peak_lift_mm=max(travel),overlap_samples=len(hits),witness_at_360=360 in hits,
            witness_spans_deg=[[a,b] for a,b in zip([i for i in hits if i-1 not in hits],
                                                   [i for i in hits if i+1 not in hits])])
        print(tag,len(hits),results[tag]['witness_spans_deg'],flush=True)
    (dest/'grid-cycle.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':examine()
