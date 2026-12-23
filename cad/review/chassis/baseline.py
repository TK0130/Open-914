"""Export the earlier 58-member floor layout for visual comparison only."""
from forms import *
keys=set()
for g in ('Structure','RailL','RailR','Trunk'):
    keys.update(r['key'] for r in json.loads((here/g/'check.json').read_text())['parts'])
keys.remove('F02N')
mesh=[]
for mod in ['center','front','rear','trim']:
    doc=App.openDocument(str(root/'cad'/(mod+'.FCStd')))
    for ob in doc.Objects:
        if ob.Name not in keys:continue
        s=ob.Shape
        m=MeshPart.meshFromShape(Shape=s,LinearDeflection=.06,AngularDeflection=.16,Relative=False)
        pts,fs=m.Topology
        mesh.append([ob.Name,index[ob.Name]['name'],steel,[[round(c,4) for c in p] for p in pts],fs,[0,0,0]])
    App.closeDocument(doc.Name)
assert {r[0] for r in mesh}==keys
(build/'Earlier-review.json').write_text(json.dumps(mesh))
print('Matched earlier keys',len(mesh))
