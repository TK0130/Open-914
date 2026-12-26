"""Replace the six previous heater shapes only after the fit audit."""
from heater_flow import obsolete
from tub_check import *
installed=dest/'HangerDrive.FCStd'
expected=set(names(zipfile.ZipFile(installed)))
doc=App.openDocument(str(installed))
source='heater-air-path'
assert max(data(dest/'heater-flow-check.json')['common_mm3'].values())<.001
for title,caption in [('HeaterFlow','Lower heater supply')]:
    meta=data(dest/(title.lower()+'.json'))
    for k in sorted(obsolete):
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
doc.Label='1974 GA with paired heater branches'
doc.recompute()
saved={o.Name:(o.Shape.Volume,list(o.Shape.CenterOfMass)) for o in doc.Objects if o.TypeId=='Part::Feature'}
assert set(saved)==expected and len(expected)==983
doc.saveAs(str(dest/'FlowDrive.FCStd'))
App.closeDocument(doc.Name)
doc=App.openDocument(str(dest/'FlowDrive.FCStd'))
assert {o.Name for o in doc.Objects if o.TypeId=='Part::Feature'}==expected
for k,(volume,xyz) in saved.items():
    a=doc.getObject(k).Shape
    assert len(a.Solids)==1 and abs(a.Volume-volume)<.002 and (a.CenterOfMass-V(*xyz)).Length<1e-5,k
App.closeDocument(doc.Name)
print('Reopened',len(saved),'parts with heater supply',flush=True)
