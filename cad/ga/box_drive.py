"""Register the alternate engine in the existing vehicle datum at #4 firing TDC."""
from box_phase import *
def integrate():
    for name in ('box-motion','box-valves'):
        report=data(dest/(name+'.json'))
        assert len(report)==8 and all(r['lower_mm']>.001 for r in report.values())
    assert max(data(dest/'box-fit.json')['pairs_mm3'].values())<.001
    assert not data(dest/'box-installed.json')['conflicts_mm3']
    car,engine,remove,cable=parked()
    parked_engine={**engine,**cable}
    old_keys=set(names(car))
    carry=old_keys-remove
    assert len(carry)==634 and not carry.intersection(parked_engine)
    # Preserve installed hardware and the evidence fields of its native document.
    old=ElementTree.fromstring(car.read('Document.xml'))
    fields={o.get('name'):{p.get('name'):p[0].get('value') for p in o.findall('./Properties/Property')
                         if len(p) and p.get('type')=='App::PropertyString'} for o in old.findall('./ObjectData/Object')}
    metadata={}
    for tag in sources+extra+['cyclecam','boxcable']:metadata.update(data(dest/(tag+'.json')))
    doc=App.newDocument('BoxDrive')
    for k in sorted(carry|set(parked_engine)):
        obj=doc.addObject('Part::Feature',k)
        if k in carry:
            q=unpack(car,k)
            obj.Shape=rotate_pump(k,q) if k in ('GAPumpDrive','GAPumpIdler') else q
            label=fields[k]['Label']
            info={a:b for a,b in fields[k].items() if a in ('Tracker','CADCategory','EvidencePath','DisplayColor','StudyGroup')}
        else:
            obj.Shape=parked_engine[k]
            m=metadata.get(k)
            label=k+'  '+(m[0] if m else rows[k]['name'])
            info=dict(Tracker=m[1] if m else rows[k]['row'],DisplayColor=m[2] if m else rows[k]['color'],
                      CADCategory='image reference CAD' if m else rows[k]['category'],EvidencePath='cad/ga/README.md#ga-stamped-rocker-boxes')
        obj.Label=label
        for key,value in info.items():
            obj.addProperty('App::PropertyString',key,'Open914')
            setattr(obj,key,value or '')
    doc.recompute()
    doc.saveAs(str(dest/'BoxDrive.FCStd'))
    App.closeDocument(doc.Name)
    check=zipfile.ZipFile(dest/'BoxDrive.FCStd')
    assert set(names(check))==carry|set(parked_engine)
    for k in parked_engine:
        a=unpack(check,k)
        assert a.isValid() and (a.Solids[0].CenterOfMass-parked_engine[k].Solids[0].CenterOfMass).Length<.001,k
    print('BoxDrive',len(names(check)),flush=True)
if __name__=='__main__':integrate()
