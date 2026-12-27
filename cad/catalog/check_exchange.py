"""Standalone check of the published exchange files under FreeCAD Python."""
from records import here, read, register
from collections import Counter
from math import isfinite
import Part

def check():
    groups=Counter(r['group'] for r in register().values())
    groups['HoseLengths']=len(read(here/'hose-check.json')['lengths'])
    assert {p.stem for p in here.glob('*.step')}==set(groups)
    total=0
    for title,quantity in sorted(groups.items()):
        if title=='HoseLengths':
            expected=quantity
        else:
            manifest=read(here/(title+'.json'))
            assert len(manifest)==quantity,title
            expected=sum(len(r.get('components',[''])) for r in manifest.values())
        model=Part.read(str(here/(title+'.step')))
        solids=model.Solids
        assert model.isValid() and len(solids)==expected,(title,len(solids),expected)
        volumes=[q.Volume for q in solids]
        assert all(isfinite(v) and v>0 for v in volumes),title
        total+=len(solids)
        print(title,expected,'solids',flush=True)
    print('Checked',len(groups),'STEP files and',total,'positive-volume solids.')

if __name__=='__main__':check()
