"""Load the same occurrences and placements used in the CAD interference check."""
from tub_check import *
doc=App.openDocument(str(dest/'MountedDrive.FCStd'))
for k in ('RegWall','RegRailL','RegRailR'):doc.removeObject(k)
assert {o.Name for o in doc.Objects if o.TypeId=='Part::Feature'}==drive
groups={}
def include(k,name,row,color,group,category):
    if group not in groups:
        g=doc.addObject('App::DocumentObjectGroup','FitGroup')
        g.Label=group
        groups[group]=g
    o=doc.addObject('Part::Feature',k)
    assert o.Name==k
    o.Label=k+'  '+name
    o.Shape=shape(k)
    for key,v in dict(Tracker=row,DisplayColor=color,StudyGroup=group,
                      CADCategory=category,EvidencePath='cad/ga/README.md').items():
        o.addProperty('App::PropertyString',key,'Open914')
        setattr(o,key,v)
    groups[group].addObject(o)
for k,(label,row,color,offset,group) in panel.items():
    include(k,label,row,color,group,'image reference CAD')
for k in sorted(retained):
    r=rows[k]
    if r['group'] in ('Seats','Seat runners','Gearshift','Parking brake','Center structure') or k[:3] in ('R07','R08'):
        include(k,r['name'],r['row'],r['color'],r['group'],r['category'])
doc.Label='914 cabin and mounted GA'
doc.recompute()
saved={o.Name:(o.Shape.Volume,list(o.Shape.CenterOfMass)) for o in doc.Objects if o.TypeId=='Part::Feature'}
assert set(transfers)<=set(saved)
doc.saveAs(str(dest/'CabinDrive.FCStd'))
App.closeDocument(doc.Name)
doc=App.openDocument(str(dest/'CabinDrive.FCStd'))
assert {o.Name for o in doc.Objects if o.TypeId=='Part::Feature'}==saved.keys()
for k,(volume,center) in saved.items():
    q=doc.getObject(k).Shape
    assert len(q.Solids)==1 and abs(q.Volume-volume)<.002 and (q.CenterOfMass-V(*center)).Length<1e-5,k
App.closeDocument(doc.Name)
(dest/'tub-assembly.json').write_text(json.dumps(sorted(saved),indent=2)+'\n')
print('Reopened',len(saved),'native parts',flush=True)
