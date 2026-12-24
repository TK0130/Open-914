"""Export the hand-specific panels, then a matched set of master replacements."""
from fit import *
from forms import index

def check_splines(path,key,src,recon,dv,dc):
    # Thin trimmed splines need adaptive mass integration. Validate the actual
    # spline definitions and all trimming edges here, then run mass.py.
    if key not in ('E01L','E01R','E02L','E02R','E08','E09','B06','E10','E11','E14L','E14R','G39'):return False
    from compile_panels import compare_geometry,bounds
    geom=compare_geometry(src,recon)
    geom['max_bounds_delta_mm']=float(np.max(abs(bounds(recon)-bounds(src))))
    geom['standard_volume_delta_mm3']=dv
    geom['standard_centroid_delta_mm']=dc
    print(path.stem,key,geom,flush=True)
    assert max(geom[n] for n in ['max_pole_delta_mm','max_edge_sample_delta_mm','max_bounds_delta_mm'])<.001
    assert geom['max_knot_delta']<1e-8
    tag=path.stem+'-'+key
    src.exportBrep(str(build/(tag+'-source.brp')))
    recon.exportBrep(str(build/(tag+'-reopened.brp')))
    (build/(tag+'.json')).write_text(json.dumps(geom))
    return True

def save(name,items,folder=folder):
    doc=App.newDocument(name)
    objs=[]
    for k,q in items.items():
        ob=doc.addObject('Part::Feature',k)
        if k.startswith('Brow'):
            row='P302-16' if k.endswith('L') else 'P302-19'
            label='Fixed headlamp eyebrow '+k[-1]
        else:
            row=index[k]['row'];label=index[k]['name']
        ob.Shape=q;ob.Label=k+'  '+label
        for attr,value in [('Tracker',row),('Evidence','Photo study / unmeasured'),('Frame','Open914 master, mm')]:
            ob.addProperty('App::PropertyString',attr,'Open914');setattr(ob,attr,value)
        objs.append(ob)
    doc.recompute()
    native=folder/(name+'.FCStd')
    doc.saveAs(str(native))
    export_checked(folder/(name+'.step'),objs,check_splines)
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(native))
    for k,q in items.items():
        a=check(doc.getObject(k).Shape,k)
        assert abs(a.Volume-q.Volume)<.002
    App.closeDocument(doc.Name)
if __name__=='__main__':
    base=original()
    modified=parts(base)
    for side in 'LR':
        key='E01'+side
        save('Fender'+side,{key:modified[key]})
    save('Bumper',{k:q for k,q in modified.items() if k.startswith('B0')})
    save('FrontSet',modified)
