"""Review build and interchange checks."""
import FreeCAD as App
# Part reads this integer when the module loads. Restore the user's setting afterwards.
prefs=App.ParamGet('User parameter:BaseApp/Preferences/Mod/Part/General')
original=prefs.GetInt('WriteSurfaceCurveMode',-1)
try:
    prefs.SetInt('WriteSurfaceCurveMode',1)
    from mesh import *
finally:
    if original<0:prefs.RemInt('WriteSurfaceCurveMode')
    else:prefs.SetInt('WriteSurfaceCurveMode',original)
NAMES={'E01':'Front fender','E02':'Rear quarter','E03':'Door skin','E07':'Headlamp cover','Brow':'Fixed eyebrow','B16':'Deck side cover',
       'E05':'Front luggage lid','E08':'Rear luggage lid','B13':'Engine lid leading skin','U01':'Cowl top'}
SINGLE=['E05','E08','B13','U01']
PAIRS=['E01','E02','E03','E07','Brow','B16']
def collect():
    out=[]
    for k in SINGLE:out.append((k,fetch(k)))
    for name in PAIRS:
        q=fetch(name+'R')
        out.extend([(name+'R',q),(name+'L',q.mirror(O,Y))])
    return out
def delta(k):
    sign=1 if k.endswith('R') else -1
    if k in SINGLE:return {'U01':Z*180,'E05':Z*400-X*145,'E08':Z*403+X*203,'B13':Z*251}[k]
    return {'E01':355*sign*Y-220*X,'E02':355*sign*Y+260*X,'E03':475*sign*Y,'E07':Z*340-X*310,
            'Brow':Z*100-X*397,'B16':120*Z+125*sign*Y}[k[:-1]]
def tessellate(out):
    data=[]
    for key,q in out:
        data.append(mesh(key,q,delta(key)))
    (build/'Outer-review.json').write_text(json.dumps(data))
def collisions(out):
    hits=[]
    for i,(k,q) in enumerate(out):
        for a,b in out[:i]:
            if q.BoundBox.intersect(b.BoundBox):
                c=q.common(b)
                if abs(c.Volume)>.01:
                    hits.append([k,a,round(c.Volume,3),str(c.BoundBox)])
                    print('overlap',hits[-1],flush=True)
    print('overlap count',len(hits),flush=True)
    return hits
def bounds(q):
    b=q.optimalBoundingBox(False)
    return np.array([b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax])
def compare_geometry(a,b):
    # Directly compare the spline definitions and the 3D trimming edges independent of
    # quadrature over trimmed thin solids. Allow reversal of edge traversal.
    def nets(shape):
        for f in shape.Faces:
            s=f.Surface
            if isinstance(s,Part.BSplineSurface):
                yield (s.UDegree,s.VDegree,s.getUMultiplicities(),s.getVMultiplicities()),np.asarray(s.getPoles(),float),np.r_[s.getUKnots(),s.getVKnots()]
    def samples(shape):
        for e in shape.Edges:
            yield np.array([list(e.valueAt(t)) for t in np.linspace(*e.ParameterRange,25)])
    assert len(a.Faces)==len(b.Faces) and len(a.Edges)==len(b.Edges)
    rest=list(nets(b));dp=dk=de=0.
    for spec,p,t in nets(a):
        d,j=min((np.linalg.norm(p-q,axis=-1).max(),j) for j,(kind,q,k) in enumerate(rest) if spec==kind)
        _,_,k=rest.pop(j)
        dp=max(dp,d);dk=max(dk,float(np.max(abs(t-k))))
    assert not rest
    # Filter by the orientation-independent sample mean before the full comparison.
    rest=list(samples(b))
    centers=np.array([row.mean(axis=0) for row in rest])
    for e in samples(a):
        nearby=np.where(np.linalg.norm(centers-e.mean(axis=0),axis=1)<.001)[0]
        assert len(nearby), 'unmatched trim curve'
        d,j=min((min(np.linalg.norm(e-z,axis=1).max() for z in (rest[j],rest[j][::-1])),j) for j in nearby)
        de=max(de,d);centers[j]=np.inf
    return dict(max_pole_delta_mm=float(dp),max_knot_delta=float(dk),max_edge_sample_delta_mm=float(de))
def export(out,hits):
    assert not hits,hits
    d=App.newDocument('Outer')
    objects=[];rows=[]
    for k,q in out:
        q=check(q,k)
        name=NAMES[k] if k in SINGLE else NAMES[k[:-1]]+' '+k[-1]
        ob=d.addObject('Part::Feature',k);ob.Shape=q;ob.Label=k+'  '+name
        # PET 905-00 item 3 is the moving top. The fixed brow is assigned
        # provisionally to 801-20 item 9, listed alongside the six grommets.
        rows_by_key={'E07L':'P444-24','E07R':'P444-26','BrowL':'P302-16','BrowR':'P302-19'}
        row=rows_by_key[k] if k in rows_by_key else index[k]['row']
        for prop,val in [('BOM',row),('Source','Photographic reconstruction'),('Status','Unmeasured / review only')]:
            ob.addProperty('App::PropertyString',prop,'Open914');setattr(ob,prop,str(val))
        objects.append(ob)
        b=bounds(q)
        rows.append(dict(key=k,name=name,bom=row,bounds_mm=b.round(4).tolist(),size_mm=(b[3:]-b[:3]).round(4).tolist(),faces=len(q.Faces)))
    d.recompute()
    native=here/'Outer.FCStd'
    step=here/'Outer.step'
    d.saveAs(str(native))
    Import.export(objects,str(step))
    assert 'PCURVE(' in step.read_text(),'Run compile_panels in a fresh FreeCAD Python process'
    assert all(o.Label in step.read_text() for o in objects)
    App.closeDocument(d.Name)
    d=App.openDocument(str(native))
    for k,q in out:
        t=check(d.getObject(k).Shape,k)
        assert abs(t.Volume-q.Volume)<.002,(k,t.Volume-q.Volume)
    App.closeDocument(d.Name)
    compound=Part.read(str(step))
    residual=list(compound.Solids)
    print('STEP',len(residual),compound.isValid(),flush=True)
    assert len(residual)==len(out)
    for (k,q),row in zip(out,rows):
        q=q.Solids[0]
        center=q.CenterOfMass
        j=min(range(len(residual)),key=lambda i:(center-residual[i].CenterOfMass).Length)
        t=residual.pop(j)
        dv,dc=abs(q.Volume-t.Volume),(center-t.CenterOfMass).Length
        db=float(np.max(abs(bounds(t)-bounds(q))))
        print(k,t.isValid(),len(t.Faces),dv,dc,db,flush=True)
        geom=compare_geometry(q,t)
        print(k,geom,flush=True)
        row.update(geom,standard_mass_check=bool(dv<=.1 and dc<=.001),step_valid=t.isValid(),volume_delta_mm3=dv,centroid_delta_mm=dc,max_bounds_delta_mm=db)
    assert compound.isValid() and all(r['step_valid'] and r['max_bounds_delta_mm']<=.001 and r['max_pole_delta_mm']<=.001 and r['max_knot_delta']<=1e-8 and r['max_edge_sample_delta_mm']<=.001 for r in rows)
    report=dict(status='CAD interchange checks only. Physical deviations and production tolerances unknown.',
                standard_mass_check_exceptions=[r['key'] for r in rows if not r['standard_mass_check']],solids=len(out),pairwise_overlap_above_0_01_mm3=hits,parts=rows)
    (here/'check.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':
    out=collect()
    if 'fit' in sys.argv or 'export' in sys.argv:hits=collisions(out)
    if 'export' in sys.argv:export(out,hits)
    if 'mesh' in sys.argv:tessellate(out)
