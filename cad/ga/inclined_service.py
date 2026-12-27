"""Measure straight withdrawal envelopes with rocker hardware removed."""
from inclined_fit import *
from timing import tunnel
from port_fit import local

def examine():
    heads=get('InclinedHeads')
    fixed=get('HeadFix')
    tubes=get('InclinedTubes')
    result={}
    for h,s in [('R',1),('L',-1)]:
        metal=Part.makeCompound([q for k,q in fixed.items() if k.endswith(h)])
        head=heads['GASlopeHead'+h]
        for code,x,p,n in tracks(bank_x):
            k=code+h
            axis=V(s*n.x,s*n.y,n.z)
            line=local(Part.makeLine(p+24*n,p+501*n),s)
            gap=line.distToShape(metal)[0]-15.51
            gauge=local(tunnel(p,n,221,280,15.51),s)
            clearance=gauge.distToShape(head)[0]
            row=dict(axis=list(axis),fastener_bound_mm=gap,casting_mm=clearance,
                     gauge_mm3=volume(gauge,head) if clearance<.001 else 0)
            if row['gauge_mm3']>.001:
                # Translate the lip and the loose torus to the limiting return.
                for stem,t in [('Tube',228.8),('SealOuter',226.25)]:
                    travel=(307-p.y)/n.y-t
                    q=moved(tubes['GASlope'+stem+k],axis*travel)
                    row[stem]=dict(pull_mm=travel,overlap_mm3=volume(q,head))
            print(k,row,flush=True)
            result[k]=row
    (dest/'inclined-service.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':examine()
