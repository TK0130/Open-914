"""Bound a straight withdrawal using the closest points on the installed hardware.
Confirm candidate contacts with the actual relaxed torus and turned tube solids.
"""
from port_fit import *
from front_comparison import check

def examine():
    fixed=read_set(dest/'HeadFix.FCStd')
    tubes=read_set(dest/'BankRods.FCStd')
    out={}
    for s,h in [(-1,'L'),(1,'R')]:
        for code,x,p,n in ways(bank_x):
            tag=code+h
            axis=V(s*n.x,s*n.y,n.z)
            start=datum+V(s*(p.x+bank_x),s*p.y,p.z)
            line=Part.makeLine(start+24*axis,start+501*axis)
            hold={k:q for k,q in fixed.items() if k.endswith(h)}
            candidates={};near=[]
            for k,q in hold.items():
                d,pairs,_=line.distToShape(q)
                u=(pairs[0][0]-start).dot(axis)
                near.append((d,k,u))
                if d<15.51:candidates[k]=q
            d,key,u=min(near)
            lip=u-223.75;seal=u-226.25
            rows={}
            for offset in sorted({0,65,75,269,*range(5,61,5),round(lip,2),round(seal,2)}):
                if not 0<=offset<=269:continue
                moving={'GAPath'+stem+tag:moved(tubes['GAPath'+stem+tag],offset*axis)
                        for stem in ('Tube','SealOuter','SealInner')}
                rows[offset]={k:v for k,v in check(moving,candidates).items() if v>.001}
            out[tag]=dict(nearest=key,axis_distance_mm=d,axis_station_mm=u,
                metal_bound_mm=d-14.1,outer_bound_mm=d-15.51,inner_bound_mm=d-13.61,
                candidates=list(candidates),poses_mm3=rows)
            print(tag,key,d,u,[t for t,v in rows.items() if v],flush=True)
    (dest/'grid-travel.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':examine()
