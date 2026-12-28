"""Reopen the calipers and check them against both rear corners in the pad trial."""
from rear_car import module,service_bounds,bounds_of,volume
from mount_check import axes
from tub_check import *

def run():
    cal=read_set(dest/'RearCalipers.FCStd')
    pads=read_set(dest/'RearBrakes.FCStd')
    del pads['RBEqual']
    assert len(cal)==24 and len(pads)==22
    wheel={k:shape(k) for k in ('SportRR','SportRL')}
    seat=read_set(dest/'WheelEnds.FCStd',{'WESeatR','WESeatL'})
    alt={}
    interfaces={}
    for side,s in [('R',1),('L',-1)]:
        inner=cal['RCBodyIn'+side]
        carrier=seat['WESeat'+side]
        rim=wheel['SportR'+side]
        mount=axes(inner,Y,6.2)
        assert len(mount)==2 and mount==axes(carrier,Y,6.4)
        gaps={'mount_pitch':abs(mount[1][2]-mount[0][2]),
              'seat':round(inner.distToShape(carrier)[0],6)}
        for end in ('In','Out'):
            p=cal['RCPiston'+end+side]
            b=bounds_of(p)
            gaps['piston_'+end]=[round(v,5) for v in (b.XLength,b.YLength,b.ZLength)]
            assert gaps['piston_'+end]==[33,30,33]
            assert (1820.3,0,150) in axes(p,Y,16.5)
            gaps['backing_'+end]=round(p.distToShape(pads['RBPlate'+end+side])[0],5)
        interfaces[side]=gaps
        # Independent sensitivity test. Keep the wheel mounting face fixed.
        # Moving the stack by the 7 mm catalog height difference separates
        # the caliper lugs from the carrier. It is not an installation.
        alt[side]={'mount_face_delta_mm':7}
        for key in ['PistonOut','BodyOut']:
            a=cal['RC'+key+side]
            alt[side][key]=[round(volume(rim.common(moved(a,-d*s*Y))),5) for d in (0,7)]
        print(side,gaps,alt[side],flush=True)
    ext,get=service_bounds()
    local={**module(),**pads}
    local_boxes={k:bounds_of(q) for k,q in local.items()}
    for k,b in local_boxes.items():
        ext[k]=([b.XMin,b.YMin,b.ZMin],[b.XMax,b.YMax,b.ZMax])
    assert len(ext)==1882
    boxes={k:bounds_of(a) for k,a in cal.items()}
    pairs={}
    for j,(lo,hi) in ext.items():
        possible=[k for k,b in boxes.items() if not (lo[0]>b.XMax or lo[1]>b.YMax or lo[2]>b.ZMax
                    or hi[0]<b.XMin or hi[1]<b.YMin or hi[2]<b.ZMin)]
        if not possible:continue
        q,c=(local[j],local_boxes[j]) if j in local else get(j)
        close=[k for k in possible if c.intersect(boxes[k])]
        if not close:continue
        # One conservative box can reject an entire set of large, hollow
        # wheelhouse or tire candidates without repeating the same Boolean.
        if len(close)>3:
            env=App.BoundBox()
            for k in close:env.add(boxes[k])
            block=box(env.XMin-.1,env.YMin-.1,env.ZMin-.1,env.XLength+.2,env.YLength+.2,env.ZLength+.2)
            if volume(q.common(block))==0:continue
        for k in close:
            v=volume(q.common(cal[k]))
            pairs[k+' '+j]=round(v,6)
            if v>.001:print('HIT',k,j,v,flush=True)
        print(j,len(pairs),flush=True)
    hits={k:v for k,v in pairs.items() if v>.001}
    out=dict(interfaces_mm=interfaces,height_trial=alt,vehicle_pairs=len(ext)*len(cal),
             common_mm3=pairs,conflicts_mm3=hits)
    (dest/'rearcalipers-check.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Conflicts',hits,flush=True)
    assert interfaces['L']==interfaces['R']
    assert all(k.split()[1].startswith('SportR') for k in hits)

if __name__=='__main__':run()
