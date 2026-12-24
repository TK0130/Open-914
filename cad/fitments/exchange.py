"""Recheck differences above standard quadrature limits with OCP and trimmed edge samples."""
from pathlib import Path
import json,sys
here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
glass_keys={'G01','G02','G03L','G03R','G04','G05L','G05R','G06','U01','U02','U03','U04','G38','G45L','G45R','PostRailL','PostRailR'}
tail_keys={'B13','B05','B06','B07L','B07R','B08','B10','B19','B16L','B16R','B21L','B21R'}
axle_keys=set(json.loads((here.parent/'axle/parts.json').read_text()))
def check_fit(path,key,a,b,dv,dc):
    if key=='B06' and path.stem=='Open914':return False
    if key not in glass_keys and dv<=.1 and dc<=.001:return False
    if key not in glass_keys|tail_keys|axle_keys and not key.startswith(('L15','Sport','Rubber','Lug','Cap','Seat','B11')):return False
    assert len(a.Faces)==len(b.Faces) and len(a.Edges)==len(b.Edges),(key,len(a.Faces),len(b.Faces))
    import numpy as np
    def edges(q):
        return np.array([[list(e.valueAt(float(t))) for t in np.linspace(*e.ParameterRange,13)] for e in q.Edges])
    aa,bb=edges(a),edges(b)
    mid=bb.mean(axis=1)
    err=0
    for e in aa:
        idx=np.where(np.linalg.norm(mid-e.mean(axis=0),axis=1)<.002)[0]
        assert len(idx),(key,e[0])
        d,j=min((min(np.linalg.norm(e-z,axis=1).max() for z in (bb[j],bb[j][::-1])),j) for j in idx)
        mid[j]=np.inf;err=max(err,float(d))
    print('Adaptive audit',key,dv,dc,err,flush=True)
    assert err<.001
    tag=path.stem+'-'+key
    for label,q in [('source',a),('reopened',b)]:q.exportBrep(str(build/(tag+'-'+label+'.brp')))
    (build/(tag+('.axle' if key in axle_keys else '.glass' if key in glass_keys else '.tail' if key in tail_keys else '.fit'))).write_text(json.dumps(dict(edge_mm=err,original_volume_delta_mm3=dv,original_centroid_delta_mm=dc)))
    return True
if __name__=='__main__':
    sys.path.insert(0,str(here.parent/'rear'))
    from mass import volume
    def measure(q):
        from OCP.BRepGProp import BRepGProp
        from OCP.GProp import GProp_GProps
        g=GProp_GProps()
        err=BRepGProp.VolumeProperties_s(q,g,1e-10,True,False)
        assert g.Mass()>0 and err>=0
        return g.Mass(),g.CentreOfMass(),err
    report={}
    glazing='Windshield' in sys.argv
    tail='Hatch' in sys.argv or 'Bumper' in sys.argv
    axle='FrontAxle' in sys.argv
    pattern='-*.axle' if axle else '-*.glass' if glazing else '-*.tail' if tail else '-*.fit'
    for name in sys.argv[1:]:
        for src in sorted(build.glob(name+pattern)):
            tag=src.stem;row=json.loads(src.read_text())
            a,x,_=volume(tag,'-source',measure);b,y,_=volume(tag,'-reopened',measure)
            row.update(volume_mm3=a,adaptive_delta_mm3=abs(a-b),centroid_delta_mm=x.Distance(y))
            print(tag,row,flush=True);report[tag]=row
    if 'Open914' in sys.argv:
        if glazing:
            assert set(report)=={doc+'-'+k for doc in ('Windshield','Open914') for k in glass_keys}
        output=here.parent/'axle' if axle else here.parent/'windshield' if glazing else here.parent/'tail' if tail else here
        (output/'exchange.json').write_text(json.dumps(report,indent=2)+'\n')
