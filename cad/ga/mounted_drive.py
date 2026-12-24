"""Compose a standalone comparison assembly from the original native B-reps.
Preserve the current master until the body-to-axle transform is measured.
"""
from datums import *

def read(path):return json.loads(path.read_text(encoding='utf8'))
doc=App.newDocument('MountedDrive')
keys={}
def include(path,meta,group,omit=()):
    folder=doc.addObject('App::DocumentObjectGroup',group)
    shapes=read_set(path,set(meta)-set(omit))
    assert set(shapes)==set(meta)-set(omit),(path,set(meta)-set(omit)-set(shapes))
    for k,q in shapes.items():
        assert k not in keys
        label,row,color,offset,family=meta[k]
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+label
        o.Shape=q
        assert o.Name==k
        for key,v in dict(Tracker=row,DisplayColor=color,StudyGroup=family,
                          CADCategory='image reference CAD',EvidencePath='cad/ga/README.md').items():
            o.addProperty('App::PropertyString',key,'Open914')
            setattr(o,key,v)
        folder.addObject(o)
        keys[k]=q.Volume
    print(group,len(shapes),flush=True)
include(dest/'Datums.FCStd',read(dest/'datums.json'),'MountingStudy')
include(dest/'Transmission.FCStd',read(dest/'transmission.json'),'RearSupport')
include(dest/'Cooling.FCStd',read(dest/'cooling.json'),'AirCooling')
include(dest/'GA20.FCStd',read(dest/'parts.json'),'TypeFour',('GACaseL','GACaseR'))
include(dest.parent/'drive/Drivetrain.FCStd',read(dest.parent/'drive/parts.json'),'ManualDrivetrain',('TailCase',))
rows={r['key']:[r['name'],r['row'],r['color'],r['offset'],r['group']]
      for r in read(dest.parent/'master/parts.json') if r['key'] in ('R02','R05')}
include(dest.parent/'seams/Seams.FCStd',{'R02':rows['R02']},'RearFloor')
include(dest.parent/'review/chassis/RearSides/RearSides.FCStd',{'R05':rows['R05']},'HeatShield')
doc.recompute()
doc.saveAs(str(dest/'MountedDrive.FCStd'))
App.closeDocument(doc.Name)
doc=App.openDocument(str(dest/'MountedDrive.FCStd'))
objects={o.Name:o for o in doc.Objects if o.TypeId=='Part::Feature'}
assert objects.keys()==keys.keys()
for k,o in objects.items():
    assert len(o.Shape.Solids)==1 and abs(keys[k]-o.Shape.Volume)<.002,k
print('Reopened',len(keys),'native parts',flush=True)
App.closeDocument(doc.Name)
