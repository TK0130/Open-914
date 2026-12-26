"""Append the GA exhaust and filter plus four existing tunnel parts to the late assembly."""
from tub_check import *
previous=set(names(zipfile.ZipFile(dest/'ServiceDrive.FCStd')))
doc=App.openDocument(str(dest/'ServiceDrive.FCStd'))
expected=set(previous)
for title,source in [('GAExhaust','ga-exhaust-and-fuel-filter'),('FrontCircuits','wiper-sweep-and-front-circuits')]:
    folder=doc.addObject('App::DocumentObjectGroup',title)
    folder.Label='GA exhaust and fuel filter' if title=='GAExhaust' else 'Tunnel feed, return and sleeves'
    z=zipfile.ZipFile(dest/(title+'.FCStd'))
    for k,(label,row,color,offset,group) in data(dest/(title.lower()+'.json')).items():
        if title=='FrontCircuits' and k not in ('TunnelFeed','TunnelReturn','SleeveFeed','SleeveReturn'):continue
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
doc.Label='1974 GA with side shift, heat exchangers, muffler and fuel filter'
doc.recompute()
saved={o.Name:(o.Shape.Volume,list(o.Shape.CenterOfMass)) for o in doc.Objects if o.TypeId=='Part::Feature'}
assert set(saved)==expected and len(expected)==927
doc.saveAs(str(dest/'ExhaustDrive.FCStd'))
App.closeDocument(doc.Name)
doc=App.openDocument(str(dest/'ExhaustDrive.FCStd'))
assert {o.Name for o in doc.Objects if o.TypeId=='Part::Feature'}==expected
for k,(volume,xyz) in saved.items():
    a=doc.getObject(k).Shape
    assert len(a.Solids)==1 and abs(a.Volume-volume)<.002 and (a.CenterOfMass-V(*xyz)).Length<1e-5,k
App.closeDocument(doc.Name)
print('Reopened',len(saved),'parts with GA exhaust and fuel filter',flush=True)
