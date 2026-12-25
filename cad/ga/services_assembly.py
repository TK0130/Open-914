"""Fit the rear services in the registered cabin assembly, retaining historic studies."""
from tub_check import *
previous=set(names(zipfile.ZipFile(dest/'SupportDrive.FCStd')))
report=data(dest/'services-check.json')
details=data(dest/'engineservices.json')
doc=App.openDocument(str(dest/'SupportDrive.FCStd'))
for k in set(report['omitted']) & previous:
    assert doc.getObject(k)
    doc.removeObject(k)
folder=doc.addObject('App::DocumentObjectGroup','RearServices')
folder.Label='1974 side shift linkage, fuel pump and heating'
z=zipfile.ZipFile(dest/'EngineServices.FCStd')
for k,(label,row,color,offset,group) in details.items():
    obj=doc.addObject('Part::Feature',k)
    obj.Label=k+'  '+label
    obj.Shape=unpack(z,k)
    for key,val in dict(Tracker=row,DisplayColor=color,StudyGroup=group,CADCategory='image reference CAD',
                        EvidencePath='cad/ga/README.md#rear-services').items():
        obj.addProperty('App::PropertyString',key,'Open914')
        setattr(obj,key,val)
    folder.addObject(obj)
doc.Label='1974 914 GA with rear services'
doc.recompute()
saved={o.Name:(o.Shape.Volume,list(o.Shape.CenterOfMass)) for o in doc.Objects if o.TypeId=='Part::Feature'}
assert set(saved)==(previous-set(report['omitted']))|set(details)
doc.saveAs(str(dest/'ServiceDrive.FCStd'))
App.closeDocument(doc.Name)
doc=App.openDocument(str(dest/'ServiceDrive.FCStd'))
assert {o.Name for o in doc.Objects if o.TypeId=='Part::Feature'}==set(saved)
for k,(volume,xyz) in saved.items():
    a=doc.getObject(k).Shape
    assert len(a.Solids)==1 and abs(a.Volume-volume)<.002 and (a.CenterOfMass-V(*xyz)).Length<1e-5,k
App.closeDocument(doc.Name)
print('Reopened',len(saved),'parts with rear services',flush=True)
