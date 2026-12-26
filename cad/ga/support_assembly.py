"""Fit the late supports in the registered cabin assembly, retaining historic studies."""
from tub_check import *
report=data(dest/'supports-check.json')
details=data(dest/'supportdetails.json')
doc=App.openDocument(str(dest/'CabinDrive.FCStd'))
for k in report['omitted']:
    assert doc.getObject(k)
    doc.removeObject(k)
folder=doc.addObject('App::DocumentObjectGroup','RevisedSupports')
folder.Label='1974 side shift engine bar and transmission mounts'
z=zipfile.ZipFile(dest/'SupportDetails.FCStd')
for k,(label,row,color,offset,group) in details.items():
    obj=doc.addObject('Part::Feature',k)
    obj.Label=k+'  '+label
    obj.Shape=unpack(z,k)
    for key,val in dict(Tracker=row,DisplayColor=color,StudyGroup=group,CADCategory='image reference CAD',
                        EvidencePath='cad/ga/README.md#installed-engine-and-gearbox-supports').items():
        obj.addProperty('App::PropertyString',key,'Open914')
        setattr(obj,key,val)
    folder.addObject(obj)
doc.Label='1974 914 GA with late drivetrain mounts'
doc.recompute()
saved={o.Name:(o.Shape.Volume,list(o.Shape.CenterOfMass)) for o in doc.Objects if o.TypeId=='Part::Feature'}
assert set(saved)==(set(data(dest/'tub-assembly.json'))-set(report['omitted']))|set(details)
doc.saveAs(str(dest/'SupportDrive.FCStd'))
App.closeDocument(doc.Name)
doc=App.openDocument(str(dest/'SupportDrive.FCStd'))
assert {o.Name for o in doc.Objects if o.TypeId=='Part::Feature'}==set(saved)
for k,(volume,xyz) in saved.items():
    a=doc.getObject(k).Shape
    assert len(a.Solids)==1 and abs(a.Volume-volume)<.002 and (a.CenterOfMass-V(*xyz)).Length<1e-5,k
App.closeDocument(doc.Name)
print('Reopened',len(saved),'parts with the revised support set',flush=True)
