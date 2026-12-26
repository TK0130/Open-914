"""Spot checks for the right forward crank throw. No continuous swept test."""
from common import *
doc=App.openDocument(str(dest/'GA20.FCStd'))
shapes={o.Name:o.Shape for o in doc.Objects}
rows=[]
for degrees in range(0,361,45):
    t=math.radians(degrees)
    center=datum+throw*Y
    z=throw*sin(t)
    angle=-math.degrees(math.asin(z/rod))
    change=throw*(cos(t)-1)
    dy=change+sqrt(rod**2-z**2)-rod
    r=moved(spun(shapes['GARodRF'],X,angle,center),V(0,change,z))
    crank=spun(shapes['GACrank'],X,degrees,datum)
    p=moved(shapes['GAPistonRF'],dy*Y)
    pin=moved(shapes['GAPinRF'],dy*Y)
    target=moved(spun(shapes['GABushRF'],X,angle,center),V(0,change,z))
    assert (pin.CenterOfMass-target.CenterOfMass).Length<.001
    trials=[(r,p),(r,crank),(r,shapes['GABarrelAR']),(p,shapes['GACaseR']),(p,crank)]
    overlaps=[sum(abs(s.Volume) for s in a.common(b).Solids) for a,b in trials]
    print(degrees,dy,overlaps,flush=True)
    rows.append(dict(crank_deg=degrees,rod_deg=round(angle,6),pin_travel_mm=round(dy,6),max_overlap_mm3=max(overlaps)))
assert all(row['max_overlap_mm3']<.001 for row in rows)
(dest/'motion.json').write_text(json.dumps(rows,indent=2)+'\n')
App.closeDocument(doc.Name)
