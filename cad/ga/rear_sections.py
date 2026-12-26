"""Section the rear tire, rim and rail. Measure the upper bearing stack
independently of the free spring position. All probes use saved B-reps.
"""
from tub_check import *
from strut import register
def trace(q):
    return [[[round(p.y,4),round(p.z,4)] for p in wire.discretize(Deflection=.025)]
            for wire in q.slice(X,1940)]
def slice_at(q,z,lo=570,hi=672):
    cut=q.common(line(V(1940,lo,z),V(1940,hi,z)))
    assert cut.Edges
    return cut.optimalBoundingBox(False)
def wheel_section():
    tire=shape('RubberRR')
    rim=shape('SportRR')
    web=shape('TubR06R')
    axis=V(1940,691.5,150)
    y=slice_at(web,400).YMax
    samples={}
    poses={'rail':trace(web)}
    for m in (0,10,30,50):
        def tilt(q):return spun(q,X,m/60,axis)
        q=tilt(tire)
        gap=slice_at(q,400).YMin-y
        samples[str(m)]=round(gap,5)
        print(m,y,gap,flush=True)
        if m in (0,30):
            poses['tire'+str(m)]=trace(q)
            poses['rim'+str(m)]=trace(tilt(rim))
    (stage/'wheel-cuts.json').write_text(json.dumps(poses))
    assert abs(y-608)<1e-4 and samples['10']>0>samples['30']
    return samples
def inspect(tower=None):
    parts=read_set(dest/'Strut.FCStd')
    if tower is None:tower=shape('R12R')
    skin=tower.common(line(V(register.x+20,register.y,540),V(register.x+20,register.y,612)))
    # An opening and a pair of opposing annular lands in the tower.
    seat=skin.optimalBoundingBox(False)
    holes={round(f.Surface.Radius,5) for f in tower.Faces if isinstance(f.Surface,Part.Cylinder)
      and abs(f.Surface.Axis.z)>.9999 and abs(f.Surface.Center.x-register.x)<.001
      and abs(f.Surface.Center.y-register.y)<.001}
    gaps={}
    for k,q in parts.items():
        if k in ('StrutCup','StrutCoil'):continue
        volume=sum(abs(s.Volume) for s in tower.common(q).Solids)
        gap=q.distToShape(tower)[0]
        print(k,volume,gap,flush=True)
        assert volume<.001
        gaps[k]=round(gap,5)
    coil=parts['StrutCoil']
    b=coil.optimalBoundingBox(False)
    contact={k:round(coil.distToShape(parts[k])[0],5) for k in ['StrutHat','StrutCup']}
    assert all(d<.001 for d in contact.values()) and abs(b.ZLength-471)<.001
    assert gaps['StrutLower']==gaps['StrutUpper']==0 and 15 in holes
    # Count crossings of the positive X half plane through the helix.
    path=line(register+47.5*X-2*Z,register+47.5*X+473*Z)
    cuts=sorted([[round(e.BoundBox.ZMin-register.z,4),round(e.BoundBox.ZMax-register.z,4)]
                 for e in coil.common(path).Edges])
    print(cuts,flush=True)
    return dict(tower_xy=list(register)[:2],seat_z=[round(seat.ZMin,4),round(seat.ZMax,4)],
                pilot_radius_mm=sorted(holes),tower_gaps_mm=gaps,free_height=round(b.ZLength,4),
                spring_contacts_mm=contact,wire_crossings=cuts)
if __name__=='__main__':
    a={'rail_gap_at_z400':wheel_section(),'mount':inspect()}
    (dest/'rear-sections.json').write_text(json.dumps(a,indent=2)+'\n')
