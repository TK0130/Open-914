"""Reopen the hood, pockets and seal bed. Vehicle coordinates in millimetres."""
from gutter_check import *
def comparison(title,objects,start=None):
    doc=App.openDocument(str(dest/(start+'.FCStd'))) if start else App.newDocument(title)
    details=data(dest/'hooddetail.json')
    for k,q in objects.items():
        r=rows.get(k)
        label,row,color=details[k][:3] if k in details else (r['name'],r['row'],r['color'])
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+label
        o.Shape=q
        for field,value in dict(Tracker=row,DisplayColor=color,CADCategory='image reference CAD' if k in details else r['category'],
                                EvidencePath='cad/ga/README.md#front-lid-hardware').items():
            o.addProperty('App::PropertyString',field,'Open914')
            setattr(o,field,value)
    doc.recompute()
    doc.saveAs(str(dest/(title+'.FCStd')))
    App.closeDocument(doc.Name)
    check=read_set(dest/(title+'.FCStd'))
    for k,q in objects.items():
        assert check[k].isValid() and abs(check[k].Volume-q.Volume)<.001
        assert (check[k].Solids[0].CenterOfMass-q.Solids[0].CenterOfMass).Length<.0001
    return check

def inspect_lid():
    parts=read_set(dest/'HoodDetail.FCStd')
    drains={k:q for k,q in parts.items() if k.startswith('BucketDrain')}
    hood={k:q for k,q in parts.items() if k not in drains}
    sets=comparison('DrainFit',{**drains,'F07R':shape('F07R'),'F07L':shape('F07L')})
    results={}
    for k,q in drains.items():
        p=sets['F07'+k[-1]]
        b=q.optimalBoundingBox(False)
        x,y,z=b.Center
        axis=Part.makeLine(V(x,y,b.ZMin-1),V(x,y,b.ZMax+3))
        bore=2*min(f.Surface.Radius for f in q.Faces if isinstance(f.Surface,Part.Cylinder))
        # The shoulder sits on F07. The bore and a ray beyond both ends stay open.
        holes=[f.Surface.Radius for f in p.Faces if isinstance(f.Surface,Part.Cylinder)
               and (f.Surface.Center-V(x,y,f.Surface.Center.z)).Length<.01]
        assert len(holes)==1 and abs(holes[0]-5)<.001
        assert not p.section(axis).Vertexes and not q.section(axis).Vertexes
        results[k]=dict(center=[round(x,3),round(y,3)],hole=round(2*holes[0],3),
                        bore=round(bore,3),common_mm3=volume(q,p),gap=round(q.distToShape(p)[0],4))
        print(k,results[k],flush=True)
        assert results[k]['common_mm3']<.001 and results[k]['gap']==0
    assembly=comparison('HoodFit',hood,'GutterFit')
    assert len(assembly)==42
    frame=assembly['HoodWeb']
    # Cut saved parts with the same vertical probes used for the outer skin.
    probes={}
    sections=data(dest/'gutter-check.json')['sections']
    for k,r in sections.items():
        if k=='bulkhead':continue
        x,y=r['x'],r['y']
        web_hits=level(frame,x,y)
        z=min(web_hits+r['skin'])
        probes[k]=dict(web=web_hits,underside=round(z,4),gap=round(z-max(r['seal']),3))
        print(k,probes[k],flush=True)
    # Precise housing comparisons. The translating headlamp itself is excluded.
    hits={}
    boxes={k:q.optimalBoundingBox(False) for k,q in assembly.items()}
    for k,q in hood.items():
        for j,r in assembly.items():
            if j in hood or not boxes[k].intersect(boxes[j]):continue
            hits[k+' '+j]=volume(q,r)
            print(k,j,hits[k+' '+j],flush=True)
    # The old centreline sample misses the rubber contact towards the
    # outer ends. Record both contact regions independently in XYZ.
    contacts=[]
    overlap=frame.common(assembly['SealCowl'])
    for s in overlap.Solids:
        b=s.optimalBoundingBox(False)
        contacts.append(dict(box=[round(x,3) for x in [b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax]],
                             common_mm3=round(abs(s.Volume),4)))
    print('cowl',contacts,flush=True)
    assert max(v for k,v in hits.items() if k!='HoodWeb SealCowl')<.001
    drawings={}
    for title,axis,pos,keys in [('side',X,-560,['FitE05','HoodWeb','TroughSideR','SealSideR']),
                               ('middle',Y,0,['FitE05','HoodWeb','F04','TankDivider']),
                               ('cowl',Y,335,['FitE05','HoodWeb','U01','SealCowl','Overlap'])]:
        drawings[title]={}
        for k in keys:
            q=overlap if k=='Overlap' else assembly[k]
            paths=q.slice(axis,pos)
            assert paths,k
            drawings[title][k]=[[[round(p.y if axis==X else p.x,5),round(p.z,5)]
                for p in w.discretize(Deflection=.004)] for w in paths]
    (stage/'hood-sections.json').write_text(json.dumps(drawings))
    report=dict(drains=results,sections=probes,common_mm3=hits,cowl_contacts=contacts)
    (dest/'hood-check.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':inspect_lid()
