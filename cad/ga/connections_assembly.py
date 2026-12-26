"""Install the rear connections and relieved trial socket. Keep hanger conflicts separate."""
from tub_check import *
expected=set(names(zipfile.ZipFile(dest/'ExhaustDrive.FCStd')))
doc=App.openDocument(str(dest/'ExhaustDrive.FCStd'))
for k in ('PumpShelf','TunnelReturn','LinkCup'):
    expected.remove(k)
    doc.removeObject(k)
folder=doc.addObject('App::DocumentObjectGroup','RearConnections')
folder.Label='Rear plumbing, heater blower and shift socket study'
z=zipfile.ZipFile(dest/'RearConnections.FCStd')
source='rear-connections-and-shift-travel'
for k,(label,row,color,offset,group) in data(dest/'rearconnections.json').items():
    if group=='Hanger trial':continue
    assert k not in expected
    expected.add(k)
    obj=doc.addObject('Part::Feature',k)
    obj.Label=k+'  '+label
    obj.Shape=unpack(z,k)
    for key,val in dict(Tracker=row,DisplayColor=color,StudyGroup=group,CADCategory='image reference CAD',
                        EvidencePath='cad/ga/README.md#'+source).items():
        obj.addProperty('App::PropertyString',key,'Open914')
        setattr(obj,key,val)
    folder.addObject(obj)
doc.Label='1974 GA with heater blower, rear plumbing and relieved trial socket'
doc.recompute()
saved={o.Name:(o.Shape.Volume,list(o.Shape.CenterOfMass)) for o in doc.Objects if o.TypeId=='Part::Feature'}
assert set(saved)==expected and len(expected)==946
doc.saveAs(str(dest/'ConnectedDrive.FCStd'))
App.closeDocument(doc.Name)
doc=App.openDocument(str(dest/'ConnectedDrive.FCStd'))
assert {o.Name for o in doc.Objects if o.TypeId=='Part::Feature'}==expected
for k,(volume,xyz) in saved.items():
    a=doc.getObject(k).Shape
    assert len(a.Solids)==1 and abs(a.Volume-volume)<.002 and (a.CenterOfMass-V(*xyz)).Length<1e-5,k
App.closeDocument(doc.Name)
print('Reopened',len(saved),'parts with rear connections',flush=True)
