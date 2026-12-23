"""Export the windshield, curved ledge and cowl and check both formats."""
from shape914 import *
from exchange import check_fit,glass_keys
from body_tools import export_checked

def load():
    return {k:verify(Part.read(str(build/('glass-'+k+'.brp'))),k) for k in sorted(glass_keys)}

if __name__=='__main__':
    parts=load()
    meta=json.loads((here.parent/'master/parts.json').read_text())
    doc=App.newDocument('Windshield')
    for r in meta:
        k=r['key']
        if k not in parts:continue
        obj=doc.addObject('Part::Feature',k)
        obj.Label=k+'  '+r['name']
        obj.Shape=parts[k]
        for field,value in [('Tracker',r['row']),('PorscheNumber','' if k in ('U02','U04') else r['number']),('DisplayColor','#b93b2e' if k=='U01' else r['color']),
                            ('Evidence','Photo study. Glass surface and installation unverified.')]:
            obj.addProperty('App::PropertyString',field,'Open914')
            setattr(obj,field,value)
    doc.recompute()
    path=here/'Windshield.FCStd'
    doc.saveAs(str(path))
    export_checked(here/'Windshield.step',doc.Objects,check_fit)
    App.closeDocument(doc.Name)
    restored=read_doc(path)
    assert restored.keys()==parts.keys()
    for k,q in restored.items():
        verify(q,k)
        assert abs(q.Volume-parts[k].Volume)<.01
    print('Reopened and checked',len(restored),'windshield solids')
