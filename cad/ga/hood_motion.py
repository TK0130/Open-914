"""Static poses of the upper assembly, about the two physical shoulder bolts."""
from tub_check import *
from gutter_check import volume

angles=[0,2,5,10,15,20,30,40,50,60,62,64,66,68,70,72,74,76,78,80]
def inspect():
    q=read_set(dest/'HoodFit.FCStd')
    for k in ('G01','U03'):
        q[k]=moved(shape(k),data(dest/'body-pose.json')[k]*X)
    def center(k):
        f=next(f for f in q[k].Faces if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-4.98)<.001)
        assert abs(f.Surface.Axis.y)>.99999
        v=f.Surface.Center
        return V(v.x,0,v.z)
    axis=center('HingePinR')
    assert (axis-center('HingePinL')).Length<1.e-5
    moving=[k for k in q if k.startswith(('Hood','HingeArm')) or k=='FitE05']
    # Closed lamp doors, cowl, both wings, glazing and frame, divider,
    # stationary hinge plates and formed troughs. Elastic seals excluded.
    fixed=[k for k in q if k not in moving and not k.startswith(('Seal','HingePin','TankDivider'))]
    assert len(moving)==16 and len(fixed)==17
    bounds={k:s.optimalBoundingBox(False) for k,s in q.items()}
    out=dict(axis=list(axis),moving=moving,fixed=fixed,poses=[])
    for a in angles:
        trial={}
        for k in moving:
            s=spun(q[k],Y,a,axis)
            b=s.optimalBoundingBox(False)
            if k=='FitE05':top=b.ZMax
            for j in fixed:
                if not b.intersect(bounds[j]):continue
                trial[k+' '+j]=volume(s,q[j])
        row=dict(angle=a,top=round(top,3),tested_mm3=trial)
        out['poses'].append(row)
        print(a,round(top,3),len(trial),[(k,x) for k,x in trial.items() if x>.001],flush=True)
        (stage/'opening-progress.json').write_text(json.dumps(out))
    doc=App.newDocument('HoodMotion')
    catalog={**data(dest/'gutter.json'),**data(dest/'skins.json'),**data(dest/'hooddetail.json')}
    for k in moving+fixed+['HingePinR','HingePinL']:
        info=catalog.get(k)
        o=doc.addObject('Part::Feature',k)
        o.Label=k+'  '+(info[0] if info else rows[k]['name'])
        o.Shape=spun(q[k],Y,60,axis) if k in moving else q[k]
        for key,value in dict(Tracker=info[1] if info else rows[k]['row'],
                              DisplayColor=info[2] if info else rows[k]['color'],
                              CADCategory='image reference CAD' if info else rows[k]['category'],
                              EvidencePath='cad/ga/README.md#hood-opening').items():
            o.addProperty('App::PropertyString',key,'Open914')
            setattr(o,key,value)
    doc.recompute()
    doc.saveAs(str(dest/'HoodMotion.FCStd'))
    App.closeDocument(doc.Name)
    saved=read_set(dest/'HoodMotion.FCStd')
    assert len(saved)==35
    for k,s in saved.items():
        other=spun(q[k],Y,60,axis) if k in moving else q[k]
        assert s.isValid() and (s.CenterOfMass-other.CenterOfMass).Length<.001
    (dest/'hood-motion.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':inspect()
