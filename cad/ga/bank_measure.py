"""Recover cylindrical axes from the solids and compare the two bank orders."""
from bank_check import *
from front_bay_check import planar
from math import hypot

def projected(centers):
    # Under weak perspective each same-phase pair has the same depth.
    # Opposite-phase span ratio cancels the common axial projection.
    span=lambda a,b:hypot(a[0]-b[0],a[1]-b[1])
    outer=span(centers[0],centers[3])
    inner=span(centers[1],centers[2])
    return dict(picks_px=centers,outer_px=round(outer,2),inner_px=round(inner,2),
                estimate_mm=round(2*half_pitch*(outer-inner)/(outer+inner),2))
def axes_x(q,r):
    return sorted(set(round(f.Surface.Center.x,4) for f in q.Faces
        if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Axis.y)>.999999
        and abs(f.Surface.Radius-r)<.0001))
def measure():
    m,_=assemble()
    q=m['GAOffsetCrank']
    journals=sorted(set(round(f.BoundBox.Center.x,4) for f in q.Faces
        if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Axis.x)>.999999
        and abs(f.Surface.Radius-25)<.0001 and f.BoundBox.XLength>22))
    print('crank',journals,flush=True)
    centers={}
    area={}
    for x,s,k in pins:
        h=k[0]
        at=round(x+datum.x,4)
        case=m['GAOffsetCase'+h]
        head=m['GAOffsetHead'+h]
        barrel=m['GAOffsetBarrel'+k]
        centers[k]=dict(pin=min(journals,key=lambda c:abs(c-at)),
            piston=axes_x(m['GAPiston'+k],46.92)[0],barrel=axes_x(barrel,47)[0],
            case=min(axes_x(case,50.13),key=lambda c:abs(c-at)),
            head=min(axes_x(head,52.65),key=lambda c:abs(c-at)))
        print(k,centers[k],flush=True)
        area['base'+k]=planar(case,barrel)
        ear=('A' if k[1]=='F' else 'B')+h
        area['seal'+k]=planar(head,m['HXSeal'+ear])
        area['pipe'+k]=planar(m['GAOffsetHXPipe'+ear],m['HXSeal'+ear])
    q=m['GAOffsetBox']
    gauges={'pcv':cyl(1487,-5,452,5.18,54),'idle':axle(1430,40,438,5.1,70),
            'throttle':cyl(1558,0,440,22.45,60),'start':axle(1628,-12,425,8.5,35)}
    for x,y,r in [(1496,40,2.95),(1516,46,3.95),(1631,22,1.45)]:
        gauges[str(x)]=cyl(x,y,440,r,55)
    axes={}
    for s,h in [(-1,'L'),(1,'R')]:
        area['flange'+h]=planar(m['GAOffsetHead'+h],m['InFlange'+h])
        for t,e in [(-1,'F'),(1,'A')]:
            x=1558+s*bank_x+40*t
            gauges[h+e]=Part.makeCylinder(17.9,68,V(x,s*41,425),s*Y)
            boot=axes_x(m['InBoot'+e+h],19.92)
            runner=axes_x(m['InRunner'+h],18)
            axes[h+e]=[x,boot[0],min(runner,key=lambda c:abs(c-x)),min(axes_x(q,18),key=lambda c:abs(c-x))]
    blocked={k:volume(q,g) for k,g in gauges.items()}
    print('intake',axes,blocked,flush=True)
    print('contact',area,flush=True)
    photos=[projected(p) for p in [
        [(145,305),(276,191),(440,210),(545,346)],[(171,247),(252,120),(366,129),(436,247)]]]
    ports_x={h:dict(previous=ports(s),trial=outlets(s)) for s,h in [(-1,'L'),(1,'R')]}
    data_out=dict(photos=photos,cylinder_axes_mm=centers,runner_axes_mm=axes,obstruction_mm3=blocked,
                  seats_mm2=area,exhaust_axes_mm=ports_x)
    (dest/'bank-check.json').write_text(json.dumps(data_out,indent=2)+'\n')
    assert len(journals)==4 and all(set(centers[k].values())=={datum.x+x} for x,s,k in pins)
    assert not any(blocked.values()) and min(area.values())>0 and all(len(set(a))==1 for a in axes.values())
if __name__=='__main__':measure()
