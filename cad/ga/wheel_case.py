"""The seven parts in the viewer at nominal camber, with the upper mount.
Common volume in this file shows the unresolved interference on purpose.
"""
from tub_check import *
doc=App.newDocument('RearWheelCheck')
stack=read_set(dest/'Strut.FCStd')
sm=data(dest/'strut.json')
groups={}
saved={}
for k in ['RubberRR','SportRR','TubR06R','R08R','R12R','R13R','R14R']+[
        k for k,v in sm.items() if v[-1]=='Rear damper mount']:
    if k in sm or k in panel:
        title,row,color,off,family=(sm if k in sm else panel)[k]
        category='image reference CAD'
    else:
        r=rows[k]
        title,row,color,category=(r[a] for a in ('name','row','color','category'))
    if k in sm:
        q=stack[k]
        group='Upper mount'
    elif k in ('RubberRR','SportRR'):
        q=spun(shape(k),X,.5,V(1940,691.5,150))
        group='Camber minus 30 minutes'
    else:
        q=shape(k)
        group='Interfering structure'
    if group not in groups:
        folder=doc.addObject('App::DocumentObjectGroup','Assembly')
        folder.Label=group
        groups[group]=folder
    o=doc.addObject('Part::Feature',k)
    o.Label=k+'  '+title
    o.Shape=q
    o.addProperty('App::PropertyString','Tracker','Open914').Tracker=row
    o.addProperty('App::PropertyString','CADCategory','Open914').CADCategory=category
    o.addProperty('App::PropertyString','DisplayColor','Open914').DisplayColor=color
    o.addProperty('App::PropertyString','EvidencePath','Open914').EvidencePath='cad/ga/README.md#rear-wheel-validation'
    saved[k]=q.Solids[0].CenterOfMass,q.Volume
    groups[group].addObject(o)
doc.recompute()
doc.saveAs(str(dest/'RearWheelCheck.FCStd'))
App.closeDocument(doc.Name)
doc=App.openDocument(str(dest/'RearWheelCheck.FCStd'))
assert len(saved)==17
for k,(c,v) in saved.items():
    q=doc.getObject(k).Shape
    assert len(q.Solids)==1 and (q.Solids[0].CenterOfMass-c).Length<.0001 and abs(v-q.Volume)<.005,k
App.closeDocument(doc.Name)
print(len(saved),'inspection solids reopened')
