"""Measure the saved master. Distances describe the closed CAD pose only."""
from core import *
master=folder.parent/'master'
info=json.loads((master/'parts.json').read_text())
doc=App.openDocument(str(master/'Open914.FCStd'))
car={r['key']:doc.getObject(r['native']) for r in info if r['base']}
native=App.openDocument(str(folder/'Cabin.FCStd'))
for o in native.Objects:
    q=car[o.Name].Shape
    assert len(q.Faces)==len(o.Shape.Faces) and abs(q.Volume-o.Shape.Volume)<.001,o.Name
App.closeDocument(native.Name)
measurements={}
for a,b in [('DialPlate','CrashPad'),('DialPlate','SwitchShell'),('TachRim','SwitchShell'),
            ('TachRubber','SwitchShell'),('TachLens','SwitchShell'),('CrashPad','G01'),
            ('GloveDoor','DashCarrier'),('GloveBin','DashShelf'),
            ('DoorSkinL','G34L'),('DoorSkinR','G34R'),('DoorPullR','SeatShellR'),
            ('MapLidL','SeatShellL'),('DoorRailR','E04R'),('DoorRailL','E04L')]:
    d=car[a].Shape.distToShape(car[b].Shape)[0]
    measurements[a+' '+b]=round(d,5)
    print(a,b,d,flush=True)
    assert d>0
cases={}
for k,d in [('Tach',115),('Combi',100),('Speed',100)]:
    q=car[k+'Can'].Shape
    b=q.optimalBoundingBox(False)
    assert abs(b.YLength-d)<1e-4 and abs(b.ZLength-d)<1e-4
    cases[k]=dict(case_od_mm=d,center_y_mm=round(b.Center.y,3),center_z_mm=round(b.Center.z,3))
# Conservative 360-degree check. Revolve the entire crank's bounding box
# about the installed G27 axis. This cylinder contains every crank position,
# even at the handle knob. Compare it with all 89 cabin components.
sweeps={}
for side in 'LR':
    spindle=car['G27'+side].Shape.optimalBoundingBox(False)
    x,z=spindle.Center.x,spindle.Center.z
    assert abs(x-313)<.01 and abs(z-485)<.01
    b=car['G33'+side].Shape.optimalBoundingBox(False)
    for part in ('WinderKnob','WinderScrew'):
        b.add(car[part+side].Shape.optimalBoundingBox(False))
    radius=max(math.hypot(a-x,c-z) for a in (b.XMin,b.XMax) for c in (b.ZMin,b.ZMax))
    sweep=Part.makeCylinder(radius,b.YLength,V(x,b.YMin,z),Y)
    nearest=(1e6,'')
    for key in json.loads((folder/'parts.json').read_text()):
        target=car[key].Shape
        # Use the component's conservative bounding box for early rejection.
        bb=target.BoundBox
        lower=max(0,bb.XMin-x-radius,x-radius-bb.XMax,bb.YMin-b.YMax,
                  b.YMin-bb.YMax,bb.ZMin-z-radius,z-radius-bb.ZMax)
        if lower>nearest[0]:continue
        if lower==0:assert sum(abs(s.Volume) for s in target.common(sweep).Solids)<1e-6
        nearest=min(nearest,(target.distToShape(sweep)[0],key))
    print('Crank sweep',side,radius,nearest,flush=True)
    assert nearest[0]>0
    sweeps[side]=dict(radius_mm=round(radius,4),minimum_mm=round(nearest[0],4),nearest=nearest[1])
App.closeDocument(doc.Name)
(folder/'dimensions.json').write_text(json.dumps(dict(clearance_mm=measurements,instruments=cases,crank_envelopes=sweeps),indent=2)+'\n')
