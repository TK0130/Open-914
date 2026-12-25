"""Reopen the corrected panels and the seal study. All dimensions in mm."""
from tub_check import *
from gutter import dx_d,dx_f

def volume(a,b):
    return round(sum(abs(s.Volume) for s in a.common(b).Solids),5)
def level(q,x,y):
    line=Part.makeLine(V(x,y,300),V(x,y,700))
    return [round(p.Point.z,4) for p in q.section(line).Vertexes]
def inspect():
    parts=read_set(dest/'Gutter.FCStd')
    skins=read_set(dest/'Skins.FCStd',{'FitE01R','FitE01L','FitE05'})
    for k in ['U01','E07R','E07L']:
        skins[k]=moved(shape(k),X*(dx_d if k=='U01' else dx_f))
    doc=App.newDocument('GutterFit')
    details={**data(dest/'gutter.json'),**data(dest/'skins.json')}
    reference={**skins,'F04':shape('F04')}
    for k,q in {**parts,**reference}.items():
        r=rows.get(k)
        label,row,color=details[k][:3] if k in details else (r['name'],r['row'],r['color'])
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+label
        o.Shape=q
        for field,value in dict(Tracker=row,DisplayColor=color,CADCategory='image reference CAD' if k in details else r['category'],
                                EvidencePath='cad/ga/README.md#front-trunk-seals').items():
            o.addProperty('App::PropertyString',field,'Open914')
            setattr(o,field,value)
        if k=='FitE05':o.Visibility=False
    doc.recompute()
    doc.saveAs(str(dest/'GutterFit.FCStd'))
    App.closeDocument(doc.Name)
    saved=read_set(dest/'GutterFit.FCStd')
    assert len(saved)==23
    for k,q in {**parts,**reference}.items():
        assert saved[k].isValid() and abs(saved[k].Volume-q.Volume)<.001
        assert (saved[k].Solids[0].CenterOfMass-q.Solids[0].CenterOfMass).Length<.0001
    ext=parts['TankDivider'].optimalBoundingBox(False)
    assert ext.XMin>=-533 and ext.XMax<=-422 and ext.ZMin>=524 and ext.ZMax<=569
    assert abs(ext.YMin+656)<.001 and abs(ext.YMax-656)<.001
    hits={}
    for k,q in parts.items():
        for j,r in skins.items():
            if not q.optimalBoundingBox(False).intersect(r.optimalBoundingBox(False)):continue
            v=volume(q,r)
            hits[k+' '+j]=v
            print('check',k,j,v,flush=True)
    out={}
    for k,x,y in [('SealNose',-1215+dx_f+4+4,0),('SealBucketR',-950,371),
                  ('SealStepR',-962+dx_f+17,500),('SealSideR',-560,663),
                  ('SealCowl',-249,0),('TankDivider',-477,0)]:
        a=level(parts[k],x,y)
        b=level(skins['FitE05'],x,y)
        print(k,x,y,a,b,flush=True)
        out[k]=dict(x=round(x,4),y=y,seal=a,skin=b,vertical_gap=round(min(b)-max(a),3) if a and b else None)
    out['bulkhead']=dict(steel=level(shape('F04'),-480,0),seal=level(parts['TankDivider'],-480,0),
                         common_mm3=volume(shape('F04'),parts['TankDivider']))
    print(out['bulkhead'],flush=True)
    assert max(hits.values())<.001 and out['bulkhead']['common_mm3']<.001
    (dest/'gutter-check.json').write_text(json.dumps(dict(panels_mm3=hits,sections=out,divider_span=round(ext.YLength,4)),indent=2)+'\n')
if __name__=='__main__':inspect()
