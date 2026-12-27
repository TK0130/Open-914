"""Compare both support patterns and check a straight tube pull on each bank."""
from port_fit import *
from head_grid import grid
from front_comparison import check

def examine():
    hardware=read_set(dest/'HeadFix.FCStd')
    bench=read_set(dest/'ShaftBench.FCStd')
    old=read_set(dest/'PortFit.FCStd',{k for k in data(dest/'parts.json') if k.startswith('GARockerStud')})
    tubes=read_set(dest/'BankRods.FCStd')
    out={}
    for label,trial in [('bench',bench),('old',old)]:
        tests=check(trial,hardware)
        out[label]={k:v for k,v in tests.items() if v>.001}
        print(label,len(out[label]),flush=True)
    pulls={}
    for s,h in [(-1,'L'),(1,'R')]:
        for code,x,p,n in ways(bank_x):
            tag=code+h
            axis=V(s*n.x,s*n.y,n.z)
            hold={k:q for k,q in hardware.items() if k.endswith(h)}
            body=Part.makeCompound(list(hold.values()))
            gauge=local(tunnel(p,n,221,280,15.51),s)
            gap=gauge.distToShape(body)[0]
            rows={}
            for d in (0,65,75):
                moving={'GAPath'+stem+tag:moved(tubes['GAPath'+stem+tag],d*axis) for stem in ('Tube','SealOuter','SealInner')}
                tests=check(moving,hold)
                rows[d]={k:v for k,v in tests.items() if v>.001}
            area=volume(gauge,body) if gap<.001 else 0.
            pulls[tag]=dict(gap_mm=gap,gauge_mm3=area,positions_mm3=rows)
            print(tag,gap,area,rows,flush=True)
    out['pull']=pulls
    (dest/'grid-service.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':examine()
