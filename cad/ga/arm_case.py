"""Standalone corner pairs and separate overlay of unresolved console geometry."""
from tub_check import *
def save(title,files,select):
    doc=App.newDocument(title)
    groups={}
    saved={}
    for source in files:
        meta=data(dest/(source.lower()+'.json'))
        for k,q in read_set(dest/(source+'.FCStd')).items():
            label,row,color,offset,group=meta[k]
            if not select(k,group):continue
            if group not in groups:
                folder=doc.addObject('App::DocumentObjectGroup','Assembly')
                folder.Label=group
                groups[group]=folder
            o=doc.addObject('Part::Feature',k)
            o.Label=k+'  '+label
            o.Shape=q
            for key,value in dict(Tracker=row,CADCategory='image reference CAD',DisplayColor=color,
                                  EvidencePath='cad/ga/README.md#'+('outer-mount-fit' if title=='RearModule' else 'rear-pivot-fit' if title=='PivotAssembly' else 'rear-mount-study' if title=='MountComparison' else 'trailing-arms')).items():
                o.addProperty('App::PropertyString',key,'Open914')
                setattr(o,key,value)
            saved[k]=q.Solids[0].CenterOfMass,q.Volume
            groups[group].addObject(o)
    doc.recompute()
    doc.saveAs(str(dest/(title+'.FCStd')))
    App.closeDocument(doc.Name)
    shapes=read_set(dest/(title+'.FCStd'),set(saved))
    assert set(saved)==set(shapes)
    for k,(c,v) in saved.items():
        q=shapes[k]
        assert q.isValid() and len(q.Solids)==1 and abs(q.Volume-v)<.001
        assert (q.Solids[0].CenterOfMass-c).Length<.0001
    print('Verified',title,len(saved),flush=True)
    return len(saved)
if __name__=='__main__':
    assert save('TrailingArms',['Arms','WheelEnds'],lambda k,g:True)==54
    assert save('ArmRail',['Arms','Returns'],lambda k,g:
        k in ('TAInnerR','TAOuterR','TATubeR','FitR06R'))==4
    assert save('PivotComparison',['Arms','Returns'],lambda k,g:
        k.endswith('R') and (g in ('Arm pivot','Arm mounts') or k in ('FitR07R','FitR08R')))==10
