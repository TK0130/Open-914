"""Register the checked fuel, air and throttle set on the heater-equipped engine."""
from tub_check import *
installed=dest/'FlowDrive.FCStd'
expected=set(names(zipfile.ZipFile(installed)))
loop=data(dest/'loop-check.json')
fit=data(dest/'induction-fit-check.json')
for report in [loop,fit]:
    for key in ['local_mm3','external_mm3']:
        assert max(report[key].values())<.001
shapes=read_set(dest/'BreathingFit.FCStd')
meta={}
for title in ['induction','injection','throttle','fuelloop','airbox','aircontrols']:
    meta.update(data(dest/(title+'.json')))
assert set(shapes)-set(meta)=={'GAHeadL','GAHeadR'}
doc=App.openDocument(str(installed))
for k in loop['removed']:
    expected.remove(k)
    doc.removeObject(k)
folders={}
for k,q in shapes.items():
    if k in ['GAHeadL','GAHeadR']:
        head=doc.getObject(k).Shape
        assert (head.CenterOfMass-q.CenterOfMass).Length<.001 and abs(head.Volume-q.Volume)<.01
        continue
    assert k not in expected
    expected.add(k)
    label,row,color,_,group=meta[k]
    if group not in folders:
        folder=doc.addObject('App::DocumentObjectGroup','InductionSet')
        folder.Label=group
        folders[group]=folder
    obj=doc.addObject('Part::Feature',k)
    obj.Label=k+'  '+label
    obj.Shape=q
    for key,val in dict(Tracker=row,DisplayColor=color,StudyGroup=group,CADCategory='image reference CAD',
                        EvidencePath='cad/ga/README.md#ga-air-cleaner-and-controls').items():
        obj.addProperty('App::PropertyString',key,'Open914')
        setattr(obj,key,val)
    folders[group].addObject(obj)
doc.Label='1974 GA intake, fuel circuit and heater study'
doc.recompute()
saved={o.Name:(o.Shape.Volume,list(o.Shape.CenterOfMass)) for o in doc.Objects if o.TypeId=='Part::Feature'}
assert set(saved)==expected and len(saved)==1084
dst=dest/'InductionDrive.FCStd'
doc.saveAs(str(dst))
App.closeDocument(doc.Name)
doc=App.openDocument(str(dst))
assert {o.Name for o in doc.Objects if o.TypeId=='Part::Feature'}==expected
for k,(volume,xyz) in saved.items():
    a=doc.getObject(k).Shape
    assert len(a.Solids)==1 and abs(a.Volume-volume)<.002 and (a.CenterOfMass-V(*xyz)).Length<1e-5,k
App.closeDocument(doc.Name)
print('Reopened',len(saved),'parts with GA induction',flush=True)
