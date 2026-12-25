"""Probe exported threads, check assembly dimensions against saved reference solids."""
from tub_check import *

def dims(q):return q.optimalBoundingBox(False)
def overlap(a,b):return round(sum(abs(u.Volume) for u in a.common(b).Solids),6)
def probe(q,r,z0,z1):
    # Section clear of seam of revolution, through both pitch flanks.
    path=q.common(line(V(0,r,z0),V(0,r,z1)))
    hits=sorted(e.BoundBox.ZMin for e in path.Edges if .4<e.BoundBox.ZLength<1.1)
    if len(hits)>2:hits=hits[1:-1]
    assert len(hits)>=3 and max(abs(b-a-1.5) for a,b in zip(hits,hits[1:]))<.002,hits
    return [round(z,5) for z in hits]

def audit():
    saved=read_set(dest/'RearHardware.FCStd')
    exported=Part.read(str(dest/'RearHardware.step')).Solids
    assert len(saved)==len(exported)==18
    by_key={}
    for k,q in saved.items():
        i=min(range(len(exported)),key=lambda i:(exported[i].CenterOfMass-q.Solids[0].CenterOfMass).Length)
        a=exported.pop(i)
        assert (a.CenterOfMass-q.Solids[0].CenterOfMass).Length<.005 and a.isValid()
        by_key[k]=a
    arms=read_set(dest/'Arms.FCStd')
    trial=data(dest/'mount-check.json')
    report={}
    for hand,n in [('R',1),('L',-1)]:
        def localize(src):
            out={}
            for key,q in src.items():
                if not key.endswith(hand):continue
                k=key[:-1]
                if k.startswith('Shock'):
                    q=spun(moved(q,V(55,-42*n,0)),Y,-90)
                    if k=='ShockNut':q=moved(q,34*Z)
                else:q=moved(q,V({'PivotFlat':-40,'PivotNut1':40,'PivotRing1':40}.get(k,0),-15*n,0))
                out[k]=q
            return out
        q=localize(saved)
        step=localize(by_key)
        record={}
        for k,r,z0,z1 in [('ShockPin',8.51,2.75,19.6),('ShockNut',8.51,1,14),
                         ('PivotNut1',6.51,1,8.5),('PivotNut2',6.51,1,8.5)]:
            a=probe(q[k],r,z0,z1)
            b=probe(step[k],r,z0,z1)
            print(k,a,b,flush=True)
            error=max(abs(x-y) for x,y in zip(a,b))
            assert len(a)==len(b) and error<.002
            record[k]=dict(native_crossings=a,step_crossings=b)
        pin=q['ShockPin']
        def stations(a):return sorted(round(abs(y),4) for y in (dims(a).YMin,dims(a).YMax))
        eye=arms['TAEye'+hand]
        a,b=stations(eye)
        bore=min(f.Surface.Radius for f in eye.Faces if isinstance(f.Surface,Part.Cylinder)
                   and abs(f.Surface.Axis.y)>.999 and f.Surface.Radius>5)
        axis=next(f.Surface.Center for f in eye.Faces if isinstance(f.Surface,Part.Cylinder)
                  and abs(f.Surface.Radius-bore)<.0001)
        length=b-a
        grip=round(dims(pin.common(line(V(0,12,100),V(0,12,150)))).ZMin,4)
        # Standalone sleeve comparison. Keep the body and shock out of this fixture.
        fixture=spun(moved(eye,-V(axis.x,n*b,axis.z)),X,90*n)
        fixture=moved(fixture,121*Z)
        washer=moved(q['ShockFlat'],4*Z)
        touches=dict(pin_sleeve=overlap(pin,fixture),pin_flat=overlap(pin,washer),
                     sleeve_flat=overlap(fixture,washer))
        print('sleeve',hand,grip,length,bore,touches,flush=True)
        # Half-turn indexing puts the internal grooves at the male crests.
        nut=q['ShockNut']
        aligned=moved(nut,3.75*Z)
        touches['pin_nut']=overlap(pin,aligned)
        print('mesh',touches,flush=True)
        assert max(touches.values())<.001
        gap=round(pin.distToShape(fixture)[0],4)
        assert abs(gap-.65)<.001
        assert washer.distToShape(fixture)[0]<.001 and washer.distToShape(pin)[0]<.001
        lock=dims(q['ShockLock'])
        lock_t=round(dims(q['ShockLock'].common(line(V(0,11,-15),V(0,11,0)))).ZLength,4)
        nut_h=round(dims(nut).ZLength,4)
        washer_t=round(dims(washer).ZLength,4)
        inner,outer=trial[hand]['stud_exposure_mm']
        h=round(dims(q['PivotNut1']).ZLength,4)
        w=round(dims(q['PivotFlat']).ZLength,4)
        report[hand]=dict(threads=record,overlap_mm3=touches,grip_mm=grip,sleeve_length_mm=length,
            sleeve_bore_mm=round(2*bore,4),sleeve_radial_gap_mm=gap,washer_mm=washer_t,
            free_ring_mm=round(lock.ZLength,4),ring_section_mm=lock_t,nut_mm=nut_h,
            balance_before_eye_and_tip_mm=round(grip-length-washer_t-lock_t-nut_h,4),
            pivot_nut_mm=h,pivot_flat_mm=w,stud_minus_example_stack_mm=[inner-h-w,outer-h])
        if hand=='R':
            cuts={}
            for k,solid in dict(pin=pin,nut=aligned,flat=washer,sleeve=fixture,
                body=q['PivotNut1'],insert=q['PivotRing1'],a15=moved(q['PivotFlat'],-2.5*Z)).items():
                cuts[k]=[[[p.z,p.y] for p in w.discretize(Deflection=.008)] for w in solid.slice(X,0)]
            (stage/'hardware-sections.json').write_text(json.dumps(cuts))
    (dest/'hardware-check.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':audit()
