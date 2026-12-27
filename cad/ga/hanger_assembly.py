"""Register the GA exhaust and the rear pump fittings after the two fit audits."""
from tub_check import *
installed=dest/'ConnectedDrive.FCStd'
expected=set(names(zipfile.ZipFile(installed)))
doc=App.openDocument(str(installed))
source='ga-hanger-and-pump-hardware'
for title,caption,check in [('HungExhaust','GA exhaust hanger and port spacing','hanger-check'),
                            ('PumpHardware','Pump and hose hardware','pump-fitting-check')]:
    meta=data(dest/(title.lower()+'.json'))
    replacements=data(dest/(check+'.json'))['replacements']
    assert set(replacements)<=set(meta)
    for k in replacements.values():
        expected.remove(k)
        doc.removeObject(k)
    folder=doc.addObject('App::DocumentObjectGroup',title)
    folder.Label=caption
    z=zipfile.ZipFile(dest/(title+'.FCStd'))
    for k,(label,row,color,offset,group) in meta.items():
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
doc.Label='1974 GA with revised exhaust hanger and rear pump hardware'
doc.recompute()
saved={o.Name:(o.Shape.Volume,list(o.Shape.CenterOfMass)) for o in doc.Objects if o.TypeId=='Part::Feature'}
assert set(saved)==expected and len(expected)==973
doc.saveAs(str(dest/'HangerDrive.FCStd'))
App.closeDocument(doc.Name)
doc=App.openDocument(str(dest/'HangerDrive.FCStd'))
assert {o.Name for o in doc.Objects if o.TypeId=='Part::Feature'}==expected
for k,(volume,xyz) in saved.items():
    a=doc.getObject(k).Shape
    assert len(a.Solids)==1 and abs(a.Volume-volume)<.002 and (a.CenterOfMass-V(*xyz)).Length<1e-5,k
App.closeDocument(doc.Name)
print('Reopened',len(saved),'parts with hanger and fuel hardware',flush=True)
