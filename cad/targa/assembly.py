"""Build the roof set and compare the closed, unloaded assembly to its neighbors."""
from panel import *
import json
sys.path.insert(0,str(here.parent/'fenders'))
from export_set import save
from forms import index
from fit import original
from mesh import mesh
members=json.loads((here/'members.json').read_text(encoding='utf-8-sig'))
for k,(row,label,col,d) in members.items():index[k]=dict(row=row,name=label)
def collect():
    parts={}
    for k in members:
        if k in ('E12L','E13L'):
            parts[k]=Part.read(str(build/('top-'+k[:-1]+'R.brp'))).mirror(O,Y)
        else:parts[k]=Part.read(str(build/('top-'+k+'.brp')))
    return parts
def preview(parts,name):
    data=[mesh(k,q,color=members[k][2]) for k,q in parts.items()]
    (build/('targa-'+name+'.json')).write_text(json.dumps(data))
def installed():
    src=original()
    doc=App.openDocument(str(here.parent/'windshield/Windshield.FCStd'))
    src.update({o.Name:o.Shape.copy() for o in doc.Objects if o.TypeId=='Part::Feature'})
    App.closeDocument(doc.Name)
    return src

def audit(src,new):
    body={**src,**new}
    tests={};hits=[]
    bounds={k:q.optimalBoundingBox(False) for k,q in body.items() if q.BoundBox.ZMax>1030}
    for k,q in new.items():
        for key,b in bounds.items():
            if key==k or key+' '+k in tests or not bounds[k].intersect(b):continue
            common=q.common(body[key])
            volume=sum(abs(piece.Volume) for piece in common.Solids)
            tests[k+' '+key]=round(volume,8)
            if volume>.01:
                hits.append((k,key,volume))
                print(k,key,volume,common.optimalBoundingBox(False),flush=True)
    print(len(tests),'pairs',len(hits),'overlaps',flush=True)
    assert not hits,hits
    (here/'interference.json').write_text(json.dumps(tests,indent=2)+'\n')
if __name__=='__main__':
    parts=collect()
    if 'export' in sys.argv:
        save('Targa',parts,here)
    if 'preview' in sys.argv:preview(parts,'new')
    if 'audit' in sys.argv or 'before' in sys.argv:
        src=installed() if 'audit' in sys.argv else original()
        if 'before' in sys.argv:preview({k:src[k] for k in parts if k in src},'old')
        if 'audit' in sys.argv:audit(src,parts)
