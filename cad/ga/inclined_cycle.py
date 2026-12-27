"""Check shaft clearance across the whole spring and retainer travel.
A radial enclosure of each closed assembly covers pure axial motion.
The old lift law is used as a displacement input, not a new cam design.
"""
from inclined_fit import *
from valves import types,coil_radius,wire,spring_base,tip
from math import sin
import cycle as cy

def inspect():
    group=get('ShaftBench')
    fix=get('HeadFix')
    valves=get('InclinedGear')
    radius=17.1  # R17 retainer, 14.585 mean coil radius and 4.89 wire, plus 0.07
    assert radius>max(17,coil_radius+wire/2)
    output={}
    for h,s in [('R',1),('L',-1)]:
        for key,x,p,n in tracks(bank_x):
            tag=key+h
            y=V(0,s*cos(radians(inclination)),-sin(radians(inclination)))
            start=seat_axis(s)+s*(bank_x+x)*X
            lifts=[cy.lift(tag,t)[3] for t in range(720)]
            peak=max(lifts)
            assert peak<10 and 312.45-peak>spring_base
            shaft=group['GABenchShaft'+tag[1:]]
            axis=Part.makeLine(start+y*(spring_base-face_plane),start+y*(tip-face_plane))
            # Bound the complete stroke independently of 1-degree samples.
            body={k:q for k,q in group.items() if k.endswith(h)}
            head={k:q for k,q in fix.items() if k.endswith(h)}
            def bound(pieces):
                d,k=min((axis.distToShape(q)[0],k) for k,q in pieces.items())
                return dict(part=k,radial_margin_mm=d-radius)
            cap=valves['GASlopeRetainer'+tag]
            gap={str(t):moved(cap,-t*y).distToShape(shaft)[0] for t in (0.,peak/2,peak)}
            output[tag]=dict(unit=list(y),radius_mm=radius,peak_mm=peak,
                support=bound(body),head_hardware=bound(head),retainer_to_shaft_mm=gap,
                angles=len(lifts),peak_deg=lifts.index(peak))
            print(tag,output[tag]['support'],output[tag]['head_hardware'],gap,flush=True)
    (dest/'inclined-cycle.json').write_text(json.dumps(output,indent=2)+'\n')
if __name__=='__main__':inspect()
