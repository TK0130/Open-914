"""Compare the new brake and wheel solids in the parked rear-car registration."""
from rear_car import module,service_bounds,bounds_of,volume
from tub_check import *
from rim_trial import install,rim

sources=['BrakeControls','BrakeShields','RimTrial','RearCalipers','RearBrakes']
def pieces():
    return {k:q for title in sources for k,q in read_set(dest/(title+'.FCStd')).items()
            if k!='RBEqual' and not k.startswith('RCBodyIn')}

def audit():
    group=pieces()
    assert len(group)==134
    bb={k:bounds_of(q) for k,q in group.items()}
    print('Loaded',len(group),flush=True)
    # Fill the ventilation holes and include a conservative, fully revolved
    # bound on the four formed ribs. Prove clearance independent of wheel angle.
    blank,limit=rim(True,True)
    sweep={}
    for side,n in [('R',1),('L',-1)]:
        wheel=group['BWCenter'+side]
        a,b=install(blank,n),install(limit,n)
        for k,q in group.items():
            if not k.endswith(side) or k.startswith('BW'):continue
            if not bb[k].intersect(bb['BWCenter'+side]):continue
            v=[round(volume(q.common(t)),6) for t in (a,b)]
            sweep[k]=v
            if max(v)>.001:print('SWEEP',k,v,flush=True)
        print('Wheel',side,len(sweep),flush=True)
    (dest/'brakecorner-sweep.json').write_text(json.dumps(sweep,indent=2)+'\n')
    # Skip previously verified pairs in each saved subassembly.
    pairs={}
    def test(k,j,a,b):
        v=volume(a.common(b))
        pairs[k+' '+j]=round(v,6)
        if v>.001:print('HIT',k,j,v,flush=True)
    for k,q in group.items():
        if not k.startswith(('BC','BS')):continue
        for j,t in group.items():
            if (k[:2]>=j[:2] or j.startswith('BW') or not bb[k].intersect(bb[j])):continue
            test(k,j,q,t)
        if k.endswith('R'):print(k,len(pairs),flush=True)
    ext,get=service_bounds()
    local=module()
    for side in 'RL':
        del ext['SportR'+side]
        del local['WESeat'+side]
    for k,q in local.items():
        b=q.BoundBox
        ext[k]=([b.XMin,b.YMin,b.ZMin],[b.XMax,b.YMax,b.ZMax])
    assert len(ext)==1856
    for j,(lo,hi) in ext.items():
        possible=[k for k,b in bb.items() if k.startswith(('BC','BS','BW')) and not (
             lo[0]>b.XMax or lo[1]>b.YMax or lo[2]>b.ZMax or hi[0]<b.XMin or hi[1]<b.YMin or hi[2]<b.ZMin)]
        if not possible:continue
        q,c=(local[j],bounds_of(local[j])) if j in local else get(j)
        close=[k for k in possible if c.intersect(bb[k])]
        if not close:continue
        for k in close:
            if k.startswith('BW'):test(k,j,group[k],q)
        close=[k for k in close if not k.startswith('BW')]
        if len(close)>3:
            env=App.BoundBox()
            for k in close:env.add(bb[k])
            block=box(env.XMin-.1,env.YMin-.1,env.ZMin-.1,env.XLength+.2,env.YLength+.2,env.ZLength+.2)
            if volume(q.common(block))==0:continue
        for k in close:test(k,j,group[k],q)
        print(j,len(pairs),flush=True)
    out=dict(parked_count=len(ext)+len(group),new_parts=90,retained=len(ext),
             common_mm3=pairs,conflicts_mm3={k:v for k,v in pairs.items() if v>.001})
    (dest/'brakecorner-check.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Final solid pairs',len(pairs),'Conflicts',out['conflicts_mm3'],flush=True)
    assert not out['conflicts_mm3'] and max(max(v) for v in sweep.values())<.001

if __name__=='__main__':audit()
