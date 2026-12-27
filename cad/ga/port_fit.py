"""Gauge the tube pull-through path and seat support before accepting the new heads."""
from port_motion import *
from timing import ways,tunnel

def local(q,s):
    a=moved(q,X*bank_x)
    return moved(a if s>0 else spun(a,Z,180),datum)

def examine():
    parts=hardware()
    refs=read_set(dest/'BoxFit.FCStd')
    previous={k:refs.pop(original(k)) for k in parts}
    seat={};gauge={}
    for h,s in [('L',-1),('R',1)]:
        head=parts['GAPortHead'+h]
        seal=refs['GAFormCork'+h]
        face=max((f for f in seal.Faces if abs(abs(f.CenterOfMass.y)-308)<.00001),key=lambda f:f.Area)
        band=local(Part.Face(rim(308,1)).cut(Part.Face(rim(308,4))),s)
        seat[h]=dict(contact_mm2=face.common(head).Area,unbacked_band_mm2=band.cut(head).Area)
        print('seat',h,seat[h],flush=True)
        for key,x,p,n in ways(bank_x):
            g=local(tunnel(p,n,221,70,15.51),s)
            # Pass the entire relaxed outer ring OD out through the bare head.
            prior=previous['GAPortHead'+h]
            gap=g.distToShape(head)[0]
            hits={k:volume(g,q) for k,q in refs.items() if k.startswith(('GAStud','GANut','GAWasher')) and
                  k.endswith(h) and g.BoundBox.intersect(q.BoundBox)}
            gauge[key+h]=dict(old_mm3=volume(g,prior),new_mm3=volume(g,head),gap_mm=gap,
                installed_obstructions_mm3={k:v for k,v in hits.items() if v>.001})
            print(key+h,gauge[key+h],flush=True)
    tests={}
    bounds={k:q.optimalBoundingBox(False) for k,q in {**refs,**parts}.items()}
    for k,q in parts.items():
        for j,r in refs.items():
            if not bounds[k].intersect(bounds[j]):continue
            try:v=volume(q,r)
            except Exception:
                print('check failed',k,j,q.isValid(),r.isValid(),flush=True)
                raise
            if v>.001:print('collision',k,j,v,flush=True)
            tests[k+' '+j]=v
        print('tested',k,len(tests),flush=True)
    report=dict(seats=seat,gauges=gauge,pairs_mm3=tests)
    (dest/'port-fit.json').write_text(json.dumps(report,indent=2)+'\n')
    print('tested',len(tests),max(tests.values()),flush=True)
    assert max(tests.values())<.001 and all(v['unbacked_band_mm2']<.001 for v in seat.values())
    assert all(v['gap_mm']>.13 and v['new_mm3']<.001 for v in gauge.values())
if __name__=='__main__':examine()
