"""Check the new 1974 nose assembly and record inherited lighting issues separately."""
from tub_check import *
from gutter_check import volume

def planar(a,b):
    def planes(s):
        return [f for f in s.Faces if isinstance(f.Surface,Part.Plane)]
    first,second=planes(a),planes(b)
    def padded(f):
        box=f.BoundBox
        box.enlarge(.00001)
        return box
    return round(sum(f.common(g).Area for f in first for g in second
                     if padded(f).intersect(g.BoundBox)
                     and abs(f.Surface.Axis.dot(g.Surface.Axis))>.9999999),4)

def inspect():
    parts=read_set(dest/'FrontBay.FCStd')
    nose=read_set(dest/'NosePanel.FCStd')
    hood=read_set(dest/'HoodFit.FCStd')
    release=read_set(dest/'Release.FCStd')
    original={k:release.pop(k) for k in ('ReleaseTube','ReleaseWire')}
    ref={**nose,**release,**{k:s for k,s in hood.items() if not k.startswith('TroughBucket')}}
    pose=data(dest/'body-pose.json')
    lamps=['L%02d'%i+side for side in 'RL' for i in range(1,14)]
    fixed=['F05R','F05L','F08L','F08R','F04']
    for k in fixed+lamps+['BrowR','BrowL','F11','F12','F06L','F06R']:
        ref[k]=moved(shape(k),pose.get(k,0)*X)
    model={**parts,**ref}
    bounds={k:s.optimalBoundingBox(False) for k,s in model.items()}
    def gauge(r,l):
        return round(r.optimalBoundingBox(False).YMax-l.optimalBoundingBox(False).YMin,4)
    span=[gauge(*[src[base+s] for s in 'RL']) for src,base in
          [(hood,'TroughBucket'),(parts,'BayRail')]]
    print('Seat span',span,flush=True)
    pads={}
    for a,b in [('BayPan','NosePanel')]+[(i+s,j+s if j!='NosePanel' else j)
            for s in 'RL' for i,j in [('BayBrace','NosePanel'),('BayPocket','NosePanel'),
                    ('BayBrace','BayPocket'),('BayDrainInner','BayPocket'),('BayDrainOuter','BayPocket')]]:
        pads[a+' '+b]=planar(model[a],model[b])
    print('Face areas',pads,flush=True)
    def bores(s):
        return sorted({tuple(round(v,4) for v in (*f.Surface.Center,*f.Surface.Axis,f.Surface.Radius)) for f in s.Faces
                      if isinstance(f.Surface,Part.Cylinder)
                      and min(abs(f.Surface.Radius-r) for r in [5.75,7,39])<1e-5})
    before,after=bores(shape('F01')),bores(parts['BayPan'])
    print('Retained holes',before==after,after,flush=True)
    assert before==after and len(after)==9
    gaps={}
    for a,b in [('BayTube','BayPocketL'),('BayTube','F05L'),('BayTube','F06L'),('BayTube','L12L'),
                ('BayRailR','BayPocketR'),('BayRailL','BayPocketL'),('BayPan','F11')]:
        gaps[a+' '+b]=round(model[a].distToShape(model[b])[0],4)
    print('Gaps',gaps,flush=True)
    legacy={k:volume(v,parts['BayPocketL']) for k,v in original.items()}
    hits={}
    def check(a,b,results):
        if not bounds[a].intersect(bounds[b]):return
        v=volume(model[a],model[b])
        results[a+' '+b]=v
        if v>.001:print(a,b,v,flush=True)
    for a in parts:
        for b in ref:check(a,b,hits)
        print(a,'checked',flush=True)
    inherited={}
    for k in lamps:
        for b in ['NosePanel','F05'+k[-1]]:check(k,b,inherited)
    (dest/'frontbay-contact.json').write_text(json.dumps(dict(references=list(ref),
        previous_cable_mm3=legacy,gap_mm=gaps,seat_span_mm=span,bearing_mm2=pads,original_bores=before,pan_bores=after,
        tested_mm3=hits,existing_lamp_mm3=inherited),indent=2)+'\n')
    doc=App.newDocument('FrontBayFit')
    meta={**data(dest/'frontbay.json'),**data(dest/'nosepanel.json'),**data(dest/'gutter.json')}
    hidden=lamps+['BrowR','BrowL','E07R','E07L']
    keys=[*parts,*nose,'TroughNose','TroughStepR','TroughStepL','TroughSideR','TroughSideL',*fixed,*hidden]
    for k in keys:
        info=meta.get(k)
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+(info[0] if info else rows[k]['name'])
        o.Shape=model[k]
        for field,value in dict(Tracker=info[1] if info else rows[k]['row'],
                                DisplayColor=info[2] if info else rows[k]['color'],
                                CADCategory='image reference CAD' if info else rows[k]['category'],
                                EvidencePath='cad/ga/README.md#front-trunk-floor-and-lamp-wells').items():
            o.addProperty('App::PropertyString',field,'Open914')
            setattr(o,field,value)
        if k in hidden:o.Visibility=False
    doc.recompute()
    doc.saveAs(str(dest/'FrontBayFit.FCStd'))
    App.closeDocument(doc.Name)
    saved=read_set(dest/'FrontBayFit.FCStd')
    assert set(saved)==set(keys)
    for k,s in saved.items():
        assert s.isValid() and len(s.Solids)==len(model[k].Solids)==1,k
        assert (s.Solids[0].CenterOfMass-model[k].Solids[0].CenterOfMass).Length<.001,k
    print('Reopened',len(keys),'shapes',flush=True)

if __name__=='__main__':
    inspect()
