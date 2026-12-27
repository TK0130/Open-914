"""First-order in-plane bending mode and sampled downward release of the wire."""
from service_pivot import *
from clip_set import get,volume,json
from service_paths import context
import MeshPart
import numpy as np

def mode(count):
    # Idealized slender frame on the tangent-intersection polygon, symmetry at X=0.
    # Hold the pin and bend root fixed. Load both seats equally in the local Y direction.
    points=np.array(outline_points(),float)
    points=np.insert(points,6,[-69,364.05],axis=0)
    a=points[1:]
    ds=np.repeat(np.diff(a,axis=0)/count,count,axis=0)
    nodes=np.vstack([a[0],a[0]+ds.cumsum(axis=0)])
    mid=nodes[:-1]+ds/2
    lengths=np.linalg.norm(ds,axis=1)
    # Unit load moment. Project out the end moment and horizontal reaction so
    # the center has zero rotation and zero horizontal displacement.
    moment=np.maximum(-69-mid[:,0],0)
    basis=np.column_stack((np.ones(len(ds)),mid[:,1]-282))
    projection=basis.T*lengths
    moment-=basis@np.linalg.solve(projection@basis,projection@moment)
    da=moment*lengths
    angle=da.cumsum()-da/2
    u=np.column_stack((-ds[:,1],ds[:,0]))*angle[:,None]
    offsets=np.vstack([np.zeros((2,2)),u.cumsum(axis=0)[count-1::count]])
    compliance=offsets[6,1]
    assert compliance>0 and abs(offsets[-1,0]/compliance)<1.e-8
    offsets/=compliance
    return np.delete(offsets,6,axis=0),dict(compliance_over_inverse_EI_mm3=float(compliance),
        surface_strain_per_mm=float(bail_r*abs(moment).max()/compliance),
        rotation_rad_per_mm=float(abs(angle).max()/compliance))

def flexure(delta):
    u,metrics=mode(128)
    # Second-order length correction. Let the straight pins slide equally in the
    # bores, without changing the orientation or the prescribed rise at the pads.
    def points(slide):
        p=np.array(outline_points())+delta*u
        p[:-1,0]+=slide
        return p
    def length(p):
        d=np.diff(np.vstack([p,[-p[-2,0],p[-2,1]]]),axis=0)
        lengths=np.linalg.norm(d,axis=1)
        t=d/lengths[:,None]
        turns=np.arccos(np.clip(np.sum(t[:-1]*t[1:],axis=1),-1,1))
        return lengths[:-1].sum()+np.dot(radii+[58],turns-2*np.tan(turns/2))
    target=length(np.array(outline_points()))
    slide=0.
    for _ in range(6):
        residual=length(points(slide))-target
        slide+=residual
    assert abs(length(points(slide))-target)<1.e-6 and abs(slide)<1.5
    return profile(points(slide).tolist()),float(slide)

# The lift schedule is a trial input. These are independent poses, not an elastic limit.
poses=[(0,0),(1,1.5),(3,2.5),(6,3),(10,4),(15,6),(20,9),(23,10.5),
       (26,10),(29,10),(32,9),(35,7),(40,5),(45,3),(50,0),(55,0),(60,0),(70,0),(80,0),(90,0)]
def inspect():
    base={**get('PivotBox'),**get('RailBox')}
    u,metrics=mode(128)
    metrics['convergence_mm_per_mm']=float(np.abs(u-mode(64)[0]).max())
    print(metrics,u,flush=True)
    result=dict(metrics=metrics,unit_offsets=u.tolist(),banks={})
    cache={lift:flexure(lift) for lift in set(d for a,d in poses)}
    external=context()
    bounds={k:q.optimalBoundingBox(False) for k,q in external.items()}
    for lift,(q,slide) in cache.items():
        left=moved(spun(moved(q,bank_x*X),Z,180),datum)
        mesh=MeshPart.meshFromShape(Shape=left,LinearDeflection=.032,AngularDeflection=.12,Relative=False)
        assert mesh.isSolid()
        v,f=mesh.Topology
        np.savez(stage/('pivot-'+str(lift)+'.npz'),v=np.asarray(v),f=np.asarray(f,dtype=np.int32))
    for h,s in [('R',1),('L',-1)]:
        head=base['GAPivotHead'+h]
        cover=base['GARailCover'+h]
        seal=base['GARailCork'+h]
        pivot=datum+V(s*bank_x,s*282,hinge)
        contacts=[]
        for side in (-1,1):
            box=Part.makeBox(12,10,10,pivot+V(side*135-6,-5,-5))
            saddle=Part.makeBox(30,11,20,pivot+V(side*69-15,s*82-5,-10))
            pin=base['GAPivotBail'+h].common(box)
            contacts.append(dict(pin_mm=pin.distToShape(head)[0],
                seat_mm=base['GAPivotBail'+h].distToShape(cover.common(saddle))[0]))
        rows=[]
        for a,d in poses:
            def placed(lift):
                q=moved(cache[lift][0],bank_x*X)
                return spun(moved(q if s>0 else spun(q,Z,180),datum),X,-s*a,pivot)
            flex=placed(d)
            assert flex.isValid() and len(flex.Solids)==1
            hits={name:volume(flex,q) for name,q in [('cover',cover),('seal',seal),('head',head)]}
            box=flex.optimalBoundingBox(False)
            service={k:volume(flex,q) for k,q in external.items() if k.endswith(h) and box.intersect(bounds[k])}
            row=dict(deg=a,lift_mm=d,pin_slide_mm=cache[d][1],service_mm3=service,overlap_mm3=hits,rigid_cover_mm3=volume(placed(0),cover) if d else hits['cover'],
                     peak_strain=d*metrics['surface_strain_per_mm'],length_change_mm=(flex.Volume-cache[0][0].Volume)/(np.pi*bail_r**2))
            print(h,a,d,hits,row['rigid_cover_mm3'],round(row['length_change_mm'],3),flush=True)
            rows.append(row)
        result['banks'][h]=dict(contacts=contacts,poses=rows)
        (stage/'pivot-motion.json').write_text(json.dumps(result,indent=2))
    (dest/'pivot-motion.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':inspect()
