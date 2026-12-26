"""One static inspection assembly with the carrier, existing bearing, hub and disc."""
from tub_check import *
kit=read_set(dest/'WheelEnds.FCStd')
meta=data(dest/'wheelends.json')
doc=App.newDocument('RearCorner')
groups={}
saved={}
keys=[k for k in kit if k.endswith('L')]+[k for k,r in rows.items() if k.endswith('L') and
        r['group'] in ('Rear hubs','Rear wheel bearings')]+['RearDiscL']
for k in keys:
    if k in kit:
        label,row,color,offset,group=meta[k]
        category='image reference CAD'
        q=kit[k]
    else:
        label,row,color,group,category=(rows[k][a] for a in ('name','row','color','group','category'))
        q=shape(k)
    if group not in groups:
        folder=doc.addObject('App::DocumentObjectGroup','Assembly')
        folder.Label=group
        groups[group]=folder
    o=doc.addObject('Part::Feature',k)
    o.Label=k+'  '+label
    o.Shape=q
    for key,value in dict(Tracker=row,CADCategory=category,DisplayColor=color,
                          EvidencePath='cad/ga/README.md#rear-bearing-carriers').items():
        o.addProperty('App::PropertyString',key,'Open914')
        setattr(o,key,value)
    saved[k]=q.Solids[0].CenterOfMass,q.Volume
    groups[group].addObject(o)
doc.recompute()
doc.saveAs(str(dest/'RearCorner.FCStd'))
App.closeDocument(doc.Name)
doc=App.openDocument(str(dest/'RearCorner.FCStd'))
assert len(saved)==49
for k,(c,v) in saved.items():
    q=doc.getObject(k).Shape
    assert q.isValid() and len(q.Solids)==1 and abs(q.Volume-v)<.001
    assert (q.Solids[0].CenterOfMass-c).Length<.0001
App.closeDocument(doc.Name)
print('Verified',len(saved),'left corner components')
