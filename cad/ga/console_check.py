"""Verify M10 seating, flank phase and altered interfaces in native and STEP files."""
from rear_car import *
from mount_check import axes

def threads(bolt,pad,p):
    # Use the boundary crossings, since a solid/line common can drop
    # short intervals along a seam even when both endpoints are present.
    rays=[p+r*u for u in (X,Y,-X,-Y) for r in (4.45,4.83)]
    tool=Part.makeCompound([line(a+1.61*Z,a+15.31*Z) for a in rays])
    bands=[[] for a in rays]
    for j,q in enumerate([bolt,pad]):
        by_ray=[[] for a in rays]
        for v in q.section(tool).Vertexes:
            hit=v.Point
            ray=min(range(len(rays)),key=lambda i:(hit-rays[i]).cross(Z).Length)
            assert (hit-rays[ray]).cross(Z).Length<.0001
            by_ray[ray].append(hit.z-p.z)
        for i,crossings in enumerate(by_ray):
            z=sorted(crossings)
            assert 17<=len(z)<=20,(i,j,z)
            inside=q.isInside(rays[i]+Z*((z[0]+z[1])/2),1.e-6,False)
            for n,(l,h) in enumerate(zip(z,z[1:])):
                if inside==(n%2==0):bands[i].append((l,h,j))
    gaps=[]
    for row in bands:
        row.sort()
        assert len(row)>=15
        for (l,h,i),(x,y,j) in zip(row,row[1:]):
            assert i!=j and .03<x-h<.055,(i,j,h,x)
            gaps.append(x-h)
    return dict(samples=len(gaps),axial_mm=[round(f(gaps),5) for f in (min,max)])

def audit():
    q=module()
    boxmap={k:bounds_of(a) for k,a in q.items()}
    # Identify reopened STEP products by position and volume, not file order.
    parts=Part.read(str(dest/'OuterMounts.step')).Solids
    imported={}
    for k,a in q.items():
        if not k.startswith('OC'):continue
        p=a.Solids[0].CenterOfMass
        b=min(parts,key=lambda s:(p-s.CenterOfMass).Length)
        assert (p-b.CenterOfMass).Length<.001 and abs(a.Volume-b.Volume)<.1
        imported[k]=b
        parts.remove(b)
    assert not parts
    checks={}
    for s in 'RL':
        plate=q['TAPlate'+s]
        carrier=q['OCCarrier'+s]
        pad=q['OCPad'+s]
        shim=q['JigShim'+s]
        sites=axes(plate,Z,5.6)
        assert len(sites)==3
        for i,(x,y,_) in enumerate(sites,1):
            suffix=str(i)+s
            bolt='OCBolt'+suffix
            lock='OCLock'+suffix
            p=V(x,y,122)
            bl=boxmap[bolt]
            assert abs(bl.ZMax-162.8)<.001 and abs(bl.ZMin-101.4)<.001
            assert abs(boxmap[lock].ZMin-107.8)<.001 and abs(boxmap[lock].ZMax-110)<.001
            report={}
            for name,solids in [('native',q),('step',imported)]:
                report[name]=threads(solids[bolt],solids['OCPad'+s],p)
            # Verify distances between adjacent members in the stack.
            stack=[q[bolt],q[lock],plate,carrier,shim,pad]
            gaps=[round(a.distToShape(b)[0],6) for a,b in zip(stack,stack[1:])]
            assert max(gaps)<.001,gaps
            sweep=cyl(x,y,101.4,17/sqrt(3),6.4)
            assert volume(sweep.common(carrier))<.001
            report.update(axis_mm=[x,y],seat_gaps_mm=gaps,
                head_to_tube_mm=round(sweep.distToShape(q['TATube'+s])[0],5),
                tip_above_boss_mm=round(bl.ZMax-138.2,4))
            assert report['head_to_tube_mm']>0
            print(suffix,report,flush=True)
            checks[suffix]=report
    pairs={}
    for k,a in imported.items():
        for j,b in q.items():
            if j in imported or not boxmap[k].intersect(boxmap[j]):continue
            vol=volume(q[k].common(b))
            assert vol<.001,(k,j,vol)
            pairs[k+' '+j]=round(vol,6)
    pump={}
    drive=zipfile.ZipFile(dest/'InductionDrive.FCStd')
    before=read_set(dest/'Mounts.FCStd')['JigR07R']
    for k in ['PumpCan','PumpBand1','StrapScrew1','StrapSquare1']:
        b=unpack(drive,k)
        gap=q['OCInnerR'].distToShape(b)[0]
        assert gap>2
        pump[k]=dict(prior_mm3=round(volume(before.common(b)),5),gap_mm=round(gap,5))
    (dest/'outermounts-check.json').write_text(json.dumps(dict(
        bolts=checks,internal_neighbors_mm3=pairs,pump=pump),indent=2)+'\n')

if __name__=='__main__':audit()
