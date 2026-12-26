"""Compare the saved nose with the registered front lid and the old understructure."""
from tub_check import *
from gutter_check import volume

def inspect():
    p=read_set(dest/'NosePanel.FCStd')
    hood=read_set(dest/'HoodFit.FCStd')
    release=read_set(dest/'Release.FCStd')
    ref={**hood,**release}
    pose=data(dest/'body-pose.json')
    for k in ['B01','B02','B09','B03R','B03L','B04R','B04L','F01','F07L','F07R']:
        ref[k]=moved(shape(k),pose.get(k,0)*X)
    bounds={k:r.optimalBoundingBox(False) for k,r in ref.items()}
    hits={}
    for k,q in p.items():
        b=q.optimalBoundingBox(False)
        for j,r in ref.items():
            if not b.intersect(bounds[j]):continue
            v=volume(q,r)
            hits[k+' '+j]=v
            if v>.001:print(k,j,v,flush=True)
    catalog={**p,**ref}
    gaps={}
    pairs=[('NoseSeat','ReleaseCase'),('NoseSeat','NosePanel'),('NosePanel','TroughNose'),
           ('NosePanel','F01'),('NosePanel','B01'),('NosePanel','B02'),('NoseSeat','ReleaseWire')]
    for a,b in pairs:
        gaps[a+' '+b]=round(catalog[a].distToShape(catalog[b])[0],4)
        print(a,b,gaps[a+' '+b],flush=True)
    # Surface contact is a common of planar faces. A solid common has
    # zero volume on a seated washer and cannot report the bearing area.
    def planar(a,b):
        return round(sum(f.common(g).Area for f in a.Faces for g in b.Faces
                         if isinstance(f.Surface,Part.Plane) and isinstance(g.Surface,Part.Plane)
                         and f.BoundBox.intersect(g.BoundBox)),4)
    pads={}
    for tag in ['L','R','Foot']:
        pads[tag]=planar(p['NoseFlat'+tag],release['ReleaseCase'])
        assert pads[tag]>0
    pads['saddle']=planar(p['NoseSeat'],release['ReleaseCase'])
    pads['flange']=planar(p['NosePanel'],p['NoseSeat'])
    print('bearing',pads,flush=True)
    (dest/'nose-contact.json').write_text(json.dumps(dict(references=list(ref),tested_mm3=hits,
            gap_mm=gaps,bearing_mm2=pads),indent=2)+'\n')
    doc=App.newDocument('NoseFit')
    meta={**data(dest/'nosepanel.json'),**data(dest/'release.json'),**data(dest/'hooddetail.json'),
          **data(dest/'gutter.json')}
    keys=[*p,*[k for k,r in meta.items() if r[4] in ('Lower hood lock','Front lid latch')],
          'TroughNose','ReleaseTube','ReleaseWire']
    for k in keys:
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+meta[k][0]
        o.Shape=catalog[k]
        for field,value in dict(Tracker=meta[k][1],DisplayColor=meta[k][2],
                                CADCategory='image reference CAD',
                                EvidencePath='cad/ga/README.md#front-cross-panel').items():
            o.addProperty('App::PropertyString',field,'Open914')
            setattr(o,field,value)
        if k in ('ReleaseTube','ReleaseWire'):o.Visibility=False
    doc.recompute()
    doc.saveAs(str(dest/'NoseFit.FCStd'))
    App.closeDocument(doc.Name)
    saved=read_set(dest/'NoseFit.FCStd')
    assert len(saved)==len(keys)==44
    for k,s in saved.items():
        assert s.isValid() and (s.CenterOfMass-catalog[k].CenterOfMass).Length<.001

def comparison():
    p=read_set(dest/'NosePanel.FCStd')
    q=read_set(dest/'HoodFit.FCStd',{'TroughNose','E07L','E07R'})
    q.update(p)
    for k in ['F07L','F07R','F01']:q[k]=shape(k)
    meta={**data(dest/'nosepanel.json'),**data(dest/'gutter.json')}
    doc=App.newDocument('NoseCheck')
    for k,s in q.items():
        info=meta.get(k)
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+(info[0] if info else rows[k]['name'])
        o.Shape=s
        for field,value in dict(Tracker=info[1] if info else rows[k]['row'],
                                DisplayColor=info[2] if info else rows[k]['color'],
                                CADCategory='image reference CAD' if info else rows[k]['category'],
                                EvidencePath='cad/ga/README.md#front-cross-panel').items():
            o.addProperty('App::PropertyString',field,'Open914')
            setattr(o,field,value)
    doc.recompute()
    doc.saveAs(str(dest/'NoseCheck.FCStd'))
    App.closeDocument(doc.Name)
    saved=read_set(dest/'NoseCheck.FCStd')
    assert len(saved)==len(q)==26
    for k,s in saved.items():
        assert s.isValid() and len(s.Solids)==len(q[k].Solids)==1
        assert (s.Solids[0].CenterOfMass-q[k].Solids[0].CenterOfMass).Length<.001

if __name__=='__main__':
    inspect()
    comparison()
