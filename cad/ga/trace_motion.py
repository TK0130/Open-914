"""Repeat only changed intersections in the saved pin-axis sweep."""
from tub_check import *
from gutter_check import volume

def inspect():
    baseline=data(dest/'hood-motion.json')
    q=read_set(dest/'HoodFit.FCStd')
    for k in ('G01','U03'):
        q[k]=moved(shape(k),data(dest/'body-pose.json')[k]*X)
    arms=read_set(dest/'HingeTrace.FCStd')
    for s in 'LR':del q['HingeArm'+s]
    q.update(arms)
    axis=V(*baseline['axis'])
    moving=[k.replace('HingeArm','TraceArm') for k in baseline['moving']]
    fixed=baseline['fixed']
    bounds={k:q[k].optimalBoundingBox(False) for k in fixed}
    result=dict(axis=list(axis),moving=moving,fixed=fixed,poses=[])
    for old in baseline['poses']:
        a=old['angle']
        trial={k:v for k,v in old['tested_mm3'].items() if not k.startswith('HingeArm')}
        for k,s in arms.items():
            turned=spun(s,Y,a,axis)
            b=turned.optimalBoundingBox(False)
            for j in fixed:
                if b.intersect(bounds[j]):trial[k+' '+j]=volume(turned,q[j])
        print(a,[(k,v) for k,v in trial.items() if v>.001],flush=True)
        result['poses'].append(dict(angle=a,top=old['top'],tested_mm3=trial))
    closed={}
    springs=read_set(dest/'Release.FCStd')
    for k,s in arms.items():
        for j,r in {**q,**springs}.items():
            if j in arms or j in fixed or not s.BoundBox.intersect(r.BoundBox):continue
            closed[k+' '+j]=volume(s,r)
    result['closed_mm3']=closed
    print('Closed',[(k,v) for k,v in closed.items() if v>.001],flush=True)
    (dest/'trace-motion.json').write_text(json.dumps(result,indent=2)+'\n')
    doc=App.newDocument('TraceMotion')
    catalog={**data(dest/'gutter.json'),**data(dest/'skins.json'),**data(dest/'hooddetail.json'),
             **data(dest/'hingetrace.json')}
    for k in moving+fixed+['HingePinR','HingePinL']:
        info=catalog.get(k)
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+(info[0] if info else rows[k]['name'])
        o.Shape=spun(q[k],Y,62,axis) if k in moving else q[k]
        for key,value in dict(Tracker=info[1] if info else rows[k]['row'],
                              DisplayColor=info[2] if info else rows[k]['color'],
                              CADCategory='image reference CAD' if info else rows[k]['category'],
                              EvidencePath='cad/ga/README.md#hinge-profile').items():
            o.addProperty('App::PropertyString',key,'Open914')
            setattr(o,key,value)
    doc.recompute()
    doc.saveAs(str(dest/'TraceMotion.FCStd'))
    App.closeDocument(doc.Name)
    saved=read_set(dest/'TraceMotion.FCStd')
    assert len(saved)==35
    for k,s in saved.items():
        other=spun(q[k],Y,62,axis) if k in moving else q[k]
        assert s.isValid() and (s.CenterOfMass-other.CenterOfMass).Length<.001
if __name__=='__main__':inspect()
