"""Reopen saved studies, measure shared solid volume, and export registered comparison sets."""
from tub_check import *
from gutter_check import volume

def check(items,refs):
    b={k:s.optimalBoundingBox(False) for k,s in {**items,**refs}.items()}
    out={}
    for k,s in items.items():
        for j,q in refs.items():
            if not b[k].intersect(b[j]):continue
            v=volume(s,q)
            out[k+' '+j]=v
            if v>.001:print(k,j,v,flush=True)
    return out

def save(title,items,tables,anchor,hidden=()):
    meta={}
    for tag in tables:meta.update(data(dest/(tag+'.json')))
    doc=App.newDocument(title)
    for k,s in items.items():
        info=meta.get(k)
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+(info[0] if info else rows[k]['name'])
        o.Shape=s
        for field,value in dict(Tracker=info[1] if info else rows[k]['row'],
                                DisplayColor=info[2] if info else rows[k]['color'],
                                CADCategory='image reference CAD' if info else rows[k]['category'],
                                EvidencePath='cad/ga/README.md#'+anchor).items():
            o.addProperty('App::PropertyString',field,'Open914')
            setattr(o,field,value)
        if k in hidden:o.Visibility=False
    doc.recompute()
    doc.saveAs(str(dest/(title+'.FCStd')))
    App.closeDocument(doc.Name)
    saved=read_set(dest/(title+'.FCStd'))
    assert set(saved)==set(items)
    for k,s in saved.items():
        assert s.isValid() and len(s.Solids)==len(items[k].Solids)==1,k
        assert (s.Solids[0].CenterOfMass-items[k].Solids[0].CenterOfMass).Length<.001,k
    print(title,len(items),flush=True)
