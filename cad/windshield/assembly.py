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
    overrides=json.loads((here/'frame.json').read_text())
    meta={r['key']:r for r in meta}
    catalog={r['id']:r['number'] for r in map(json.loads,(here.parents[1]/'bom/8.jsonl').read_text(encoding='utf-8-sig').splitlines())}
    for k in parts:
        r=meta.get(k,{})
        if k in overrides:
            r['name'],r['row'],r['color'],_=overrides[k]
            if k.startswith('PostRail'):r['number']=catalog[r['row']]
        obj=doc.addObject('Part::Feature',k)
        obj.Label=k+'  '+r['name']
        obj.Shape=parts[k]
        for field,value in [('Tracker',r['row']),('PorscheNumber','' if k in ('U02','U04') else r['number']),('DisplayColor',r['color']),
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
