"""Test offset orientation before piercing, then cut sections of the saved solids."""
from surround import *

def grid(s):
    u,v,p,q=s.bounds()
    return np.array([[list(s.value(t,w)) for t in np.linspace(u,v,251)]
                     for w in np.linspace(p,q,int(q*10)+1)])

def wall_check():
    rows=half_stations()
    a,b=[grid(tube([section(r,w) for r in rows])) for w in (0,1.05)]
    stats=[]
    for surface in [a,b]:
        x,y=np.gradient(surface,axis=(0,1))
        n=np.cross(x,y)
        n/=np.linalg.norm(n,axis=2)[:,:,None]
        h=np.sum(n*(b-a),axis=2)
        if np.median(h)<0:h=-h
        assert h.min()>.5
        stats.append(dict(samples=h.size,min_mm=round(float(h.min()),4),max_mm=round(float(h.max()),4)))
    return stats

def cuts(shapes,u):
    result={}
    for k,q in shapes.items():
        edges=spun(moved(q,-V(34,0,637)),Y,34).slice(X,u)
        result[k]=Part.makeCompound([e for w in edges for e in w.Edges if e.BoundBox.YMax>500])
    return result

if __name__=='__main__':
    old=read_doc(here.parent/'review/chassis/Vehicle/Vehicle.FCStd')
    new=read_doc(here/'Windshield.FCStd')
    # Keep only the superseded shapes for the same-camera comparison.
    import MeshPart
    prior=build/'frame-before'
    prior.mkdir(exist_ok=True)
    for k in ('U03','G38','G45R','G45L'):
        v,f=MeshPart.meshFromShape(Shape=old[k],LinearDeflection=.20,AngularDeflection=.235,Relative=False).Topology
        np.savez(prior/(k+'.npz'),v=np.array(v,dtype=float),f=np.array(f,dtype=np.int32))
    report=dict(projected_wall=wall_check(),right_post_sections=[])
    for u in (210,260,390,520,590):
        a=cuts({k:old[k] for k in ('U03','G45R')},u)
        b=cuts({k:new[k] for k in ('U03','G45R','PostRailR','U04')},u)
        def distance(m,k,l):
            assert m[k].Edges and m[l].Edges,(u,k,l)
            return round(m[k].distToShape(m[l])[0],4)
        sample=dict(u_mm=u,prior_frame_to_rubber_mm=distance(a,'U03','G45R'),
                    frame_to_rail_mm=distance(b,'U03','PostRailR'),
                    rail_to_rubber_mm=distance(b,'PostRailR','G45R'),
                    frame_to_ledge_mm=distance(b,'U03','U04'))
        print(sample,flush=True)
        report['right_post_sections'].append(sample)
    for sample in report['right_post_sections']:
        assert 0 < sample['frame_to_rail_mm'] < .2
        assert 0 < sample['rail_to_rubber_mm'] < .5
        assert 0 < sample['frame_to_ledge_mm'] < .1
    detail=cuts({k:new[k] for k in ('U03','U04','PostRailR','G45R','G01','G02','G03R')},390)
    lines={k:[[[p.y,p.z] for p in e.discretize(Deflection=.005)] for e in q.Edges] for k,q in detail.items()}
    (build/'surround-section.json').write_text(json.dumps(lines))
    (here/'frame-check.json').write_text(json.dumps(report,indent=2)+'\n')
