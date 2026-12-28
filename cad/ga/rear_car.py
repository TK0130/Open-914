"""Compare the registered rear module with the complete car in its browser pose."""
from mount_check import bounds_of,volume,save
from tub_check import *

files=['Mounts','Arms','AxlePivots','OuterMounts','WheelEnds','Returns','Arches']
def use(k,g=None):
    return k!='JigR07R' and not k.startswith(('TAEnd','TALink','JigR08','FitR06','FitR07','FitR08'))

def module():
    return {k:q for src in files for k,q in read_set(dest/(src+'.FCStd')).items() if use(k)}

def service_bounds():
    # Browser catalog and pose from rear_car.cjs. InductionDrive applies
    # cabin shifts. Master-only members receive their pose in original().
    scene=data(build/'rearservice.json')
    omitted={a+s for a in ('TubR06','R07','R08','R12','R13','R14','U14','U15') for s in 'LR'}
    assert len(scene)==1782 and omitted<={k for k,*_ in scene}
    ext={k:(np.array(p)-1+[u[0],0,0],np.add(p,d)+1+[u[0],0,0]) for k,g,p,d,u in scene if k not in omitted}
    native=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    installed=set(names(native))
    # The revised wheel ends postdate the registered induction assembly.
    axle={k for k,r in rows.items() if r['group'] in ('Half-shafts','Rear hubs','Rear wheel bearings')}
    # Bound the actual parked CAD. Some display meshes (boot and deck)
    # have smaller extrema. DashStrip is a front-only browser addition.
    @lru_cache(None)
    def get(k):
        a=unpack(native,k) if k in installed and k not in axle else original(body,k)
        return a,bounds_of(a)
    for k in ext:
        if k=='DashStrip':
            assert ext[k][1][0]<900
            continue
        a=unpack(native,k) if k in installed and k not in axle else original(body,k)
        b=a.BoundBox
        ext[k]=([b.XMin,b.YMin,b.ZMin],[b.XMax,b.YMax,b.ZMax])
    print('Native car bounds ready',flush=True)
    return ext,get

def vehicle():
    ext,get=service_bounds()
    trial=module()
    pairs={};hits={}
    for k,q in sorted(trial.items(),key=lambda it: not it[0].startswith(("Fit","JigR06"))):
        b=bounds_of(q)
        for j,(lo,hi) in ext.items():
            if lo[0]>b.XMax or lo[1]>b.YMax or lo[2]>b.ZMax or hi[0]<b.XMin or hi[1]<b.YMin or hi[2]<b.ZMin:continue
            a,c=get(j)
            if not b.intersect(c):continue
            v=volume(a.common(q))
            pairs[k+' '+j]=round(v,6)
            if v>.001:
                print('HIT',k,j,v,flush=True)
                hits[k+' '+j]=round(v,6)
        print(k,len(pairs),flush=True)
    result=dict(omitted=sorted(omitted),new_count=len(trial),car_count=len(ext)+len(trial),
        external_pairs=len(trial)*len(ext),common_mm3=pairs,conflicts_mm3=hits)
    (dest/'rear-car.json').write_text(json.dumps(result,indent=2)+'\n')
    print('conflicts',len(hits),flush=True)
if __name__=='__main__':vehicle()
