"""Package both brake corners with only the selected wheel and casting variants."""
from brake_corner import pieces,sources
from tub_check import *

def build_corners():
    q=pieces()
    meta={k:v for title in sources for k,v in data(dest/(title.lower()+'.json')).items() if k in q}
    for side in 'LR':
        k='RearDisc'+side
        q[k]=shape(k)
        r=rows[k]
        meta[k]=[r['name'],r['row'],r['color'],[],r['group']]
    assert len(q)==136 and q.keys()==meta.keys()
    doc=App.newDocument('BrakeCorner')
    for side in 'RL':
        parent=doc.addObject('App::DocumentObjectGroup','Corner')
        parent.Label='Rear brake '+side
        groups={}
        for k,a in q.items():
            if not k.endswith(side):continue
            name,row,col,_,group=meta[k]
            if group not in groups:
                g=doc.addObject('App::DocumentObjectGroup','Assembly')
                g.Label=group+' '+side
                parent.addObject(g)
                groups[group]=g
            o=doc.addObject('Part::Feature',k)
            o.Label=k+'  '+name
            o.Shape=a
            for prop,val in dict(Tracker=row,CADCategory='image reference CAD',DisplayColor=col,
                                 EvidencePath='cad/ga/README.md#rear-brake-installation').items():
                o.addProperty('App::PropertyString',prop,'Open914')
                setattr(o,prop,val)
            groups[group].addObject(o)
    doc.recompute()
    path=dest/'BrakeCorner.FCStd'
    doc.saveAs(str(path))
    App.closeDocument(doc.Name)
    check=read_set(path,set(q))
    assert check.keys()==q.keys()
    for k,a in check.items():
        verify(a,k)
        assert abs(a.Volume-q[k].Volume)<.001 and (a.Solids[0].CenterOfMass-q[k].Solids[0].CenterOfMass).Length<.0001,k
    print('Verified',len(q),'solid occurrences',flush=True)
if __name__=='__main__':build_corners()
