"""Independent static checks using reopened rear brake, rotor and vehicle solids."""
from rear_car import service_bounds,module,bounds_of,volume
from tub_check import *

def study():
    pieces=read_set(dest/'RearBrakes.FCStd')
    equal=pieces.pop('RBEqual')
    metrics={}
    for side,s in [('R',1),('L',-1)]:
        q={k[2:-1]:v for k,v in pieces.items() if k.endswith(side)}
        disc=original(body,'RearDisc'+side)
        seat=read_set(dest/'WheelEnds.FCStd',{'WESeat'+side})['WESeat'+side]
        gaps={}
        for a,b in [('Leaf','Heavy'),('Leaf','Slim'),('Leaf','Saddle'),
                    ('Rivet','Saddle'),('Rivet','Leaf'),('ClipSlim','Slim'),('ClipHeavy','Heavy')]:
            gaps[a+' '+b]=round(q[a].distToShape(q[b])[0],5)
        for end,n in [('In',-1),('Out',1)]:
            plate=q['Plate'+end]
            block=q['Pad'+end]
            for tag in ('Saddle','Slim','Heavy','Pad'+end):
                gaps['Plate'+end+' '+tag]=round(plate.distToShape(q[tag])[0],5)
            gaps[end+' carrier']=round(plate.distToShape(seat)[0],5)
            gaps[end+' disc']=round(block.distToShape(disc)[0],5)
            closer=moved(block,-.1*s*n*Y)
            gaps[end+' alternate']=round(closer.distToShape(disc)[0],5)
            # Translate the entire contact face onto the disc. Check that
            # every planar contact patch is supported, including both lobes.
            plane=s*(663.75+4.95*n)
            patches=[f for f in block.Faces if abs(f.CenterOfMass.y-plane)<1e-5
                     and f.BoundBox.YLength<.00001]
            assert len(patches)==2
            area=sum(f.Area for f in patches)
            supported=sum(moved(f,-.2*s*n*Y).common(disc).Area for f in patches)
            gaps[end+' contact_mm2']=round(area,4)
            gaps[end+' outside_mm2']=round(area-supported,5)
        print(side,gaps,flush=True)
        metrics[side]=gaps
    # Negative control. Align the unkeyed comparator with the outboard
    # backing plate. The thin pin should pass and the thick one should foul.
    blank=moved(equal,(pieces['RBPlateOutR'].BoundBox.YMin-equal.BoundBox.YMin)*Y)
    negative={k:round(volume(blank.common(pieces[k])),5) for k in ('RBHeavyR','RBSlimR')}
    print('Equal-hole trial',negative,flush=True)
    ext,get=service_bounds()
    rear=module()
    for k,q in rear.items():
        b=bounds_of(q)
        ext[k]=([b.XMin,b.YMin,b.ZMin],[b.XMax,b.YMax,b.ZMax])
    assert len(ext)==1860
    pairs={}
    for k,a in pieces.items():
        b=bounds_of(a)
        for j,(lo,hi) in ext.items():
            if lo[0]>b.XMax or lo[1]>b.YMax or lo[2]>b.ZMax or hi[0]<b.XMin or hi[1]<b.YMin or hi[2]<b.ZMin:continue
            t,c=(rear[j],bounds_of(rear[j])) if j in rear else get(j)
            if not b.intersect(c):continue
            v=volume(a.common(t))
            if v>.001:print('HIT',k,j,v,flush=True)
            pairs[k+' '+j]=round(v,6)
        print(k,len(pairs),flush=True)
    report=dict(distances_mm=metrics,equal_holes_mm3=negative,
                vehicle_pairs=len(pieces)*len(ext),common_mm3=pairs)
    (dest/'rearbrakes-check.json').write_text(json.dumps(report,indent=2)+'\n')
    assert max(pairs.values())<.001 and negative['RBHeavyR']>1 and negative['RBSlimR']==0
    assert metrics['R']==metrics['L']
    for end in ('In','Out'):
        assert gaps[end+' disc']==.2 and gaps[end+' alternate']==.1
        assert abs(gaps[end+' outside_mm2'])<.001

if __name__=='__main__':study()
