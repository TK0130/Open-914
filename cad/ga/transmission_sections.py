"""Section the saved right hanger through all three screw axes. Measure
coplanar contact between the fork and the right washer for the viewer.
"""
from common import *
doc=App.openDocument(str(dest/'Transmission.FCStd'))
shapes={a.Name:a.Shape for a in doc.Objects}
data=json.loads((dest/'transmission.json').read_text())
cuts={}
for k,q in shapes.items():
    if k.endswith('L') or k=='HangChannel':continue
    loops=[]
    for wire in q.slice(Y,197):
        assert wire.isClosed(),k
        loops.append([[round(p.x-2264,4),round(p.z,4)] for p in wire.discretize(Deflection=.008)])
    if loops:cuts[k]=loops
print(cuts.keys(),flush=True)
(stage/'transmission-sections.json').write_text(json.dumps(cuts))
washer=max(shapes['HangWasherR'].Faces,key=lambda f:f.CenterOfMass.z)
z=washer.CenterOfMass.z
lands=[f for f in shapes['ForkCover'].Faces if f.BoundBox.ZLength<.0001 and
       abs(f.CenterOfMass.z-z)<.0001 and f.CenterOfMass.y>0]
assert lands
dx=json.loads((dest/'carrier-space.json').read_text())['trial_shift_x']
samples=[round(sum(f.Area for land in lands for f in moved(land,i*X).common(washer).Faces),3)
         for i in range(int(dx)+1)]
print(samples[:43],flush=True)
(dest/'transmission-contact.json').write_text(json.dumps(samples,indent=2)+'\n')
App.closeDocument(doc.Name)
