"""Assemble the revised solids in vehicle coordinates. No duplicated patches."""
from returns import *
sys.path.insert(0,str(folder.parent/'fitments'))
from common914 import read_doc
from exchange import check_fit,seam_keys

if __name__=='__main__':
    rows={r['key']:r for r in json.loads((folder.parent/'master/parts.json').read_text())}
    doc=App.newDocument('Seams')
    for k in sorted(seam_keys):
        r=rows[k]
        q=verify(Part.read(str(work/(k+'.brp'))),k)
        obj=doc.addObject('Part::Feature',k)
        obj.Shape=q
        obj.Label=k+'  '+r['name']
        for name,value in [('Tracker',r['row']),('PorscheNumber',r['number']),('DisplayColor',r['color']),
                           ('CADCategory','image reference CAD'),('EvidencePath','cad/seams/README.md')]:
            obj.addProperty('App::PropertyString',name,'Open914')
            setattr(obj,name,value)
    doc.recompute()
    path=folder/'Seams.FCStd'
    doc.saveAs(str(path))
    export_checked(folder/'Seams.step',doc.Objects,check_fit)
    App.closeDocument(doc.Name)
    parts=read_doc(path)
    assert set(parts)==seam_keys
    for k,q in parts.items():verify(q,k)
    print('Reopened',len(parts),'solids')
