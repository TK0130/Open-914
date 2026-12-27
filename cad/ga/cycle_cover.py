"""Locate and bracket first rocker/cover interference from the registered solids."""
from cycle_check import *

def inspect():
    model,items=inputs()
    selected={k:pose(k,q,465) for k,q in model.items()
              if re.match(r'^GA((PathLever|Adjust|Locknut)[IE]AL|RockerShaftAL)$',k)}
    selected.update({k:items[k] for k in ('GACoverL','GACorkL')})
    save('CycleCover',selected,sources,'ga-valve-motion')
    results={}
    for k in ('I','E'):
        for st,(p,phase,num) in cy.order.items():
            tag=k+st
            name='GAPathLever'+tag
            def part(t):return pose(name,model[name],phase+t)
            cover=items['GACover'+tag[-1]]
            gasket=items['GACork'+tag[-1]]
            peak=sum(cy.spec[k][:2])/2
            q=part(peak)
            hit=q.common(cover)
            v=sum(abs(s.Volume) for s in hit.Solids)
            info=dict(cylinder=num,peak_overlap_mm3=round(v,6),
                gasket_peak_mm3=round(volume(q,gasket),6))
            if v>.001:
                b=hit.optimalBoundingBox(False)
                info['bounds_mm']=[round(z,4) for z in [b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax]]
                # Bracket the first detectable contact on the opening flank.
                lo,hi=peak-138,peak
                for _ in range(12):
                    mid=(lo+hi)/2
                    if volume(part(mid),cover)>.001:hi=mid
                    else:lo=mid
                info['first_contact_deg']=[round(lo,4),round(hi,4)]
            results[tag]=info
            print(tag,info,flush=True)
    (dest/'cycle-cover.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':inspect()
