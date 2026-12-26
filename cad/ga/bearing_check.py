"""Validate the nominal rear corner in the existing uncambered wheel frame."""
from tub_check import *
from bearing_seats import face_z

def audit():
    new=read_set(dest/'WheelEnds.FCStd')
    common_mm3={}
    gaps={}
    for side in 'LR':
        local={k:q for k,q in new.items() if k.endswith(side)}
        context={k:shape(k) for k,r in rows.items() if
              (k.endswith(side) and r['group'] in ('Rear hubs','Rear wheel bearings')) or
              (k.endswith('Out'+side) and k.startswith('CV')) or
              k.startswith('Retainer'+side) or k in ['SportR'+side,'RubberR'+side,'RearDisc'+side]+
              ['Lug'+n+'R'+side for n in '1234']}
        context['RearAlt'+side]=unpack(body,'RearAlt'+side)
        for k,q in local.items():
            # For external collisions use a cylinder enclosing the entire
            # screw including all six head corners. Internal kit checks use
            # the actual helices. The envelope overstates occupied space.
            if k.startswith('WEFix'):
                bb=q.optimalBoundingBox(False)
                q=cyl(bb.Center.x,bb.YMin-.01,bb.Center.z,7.52,bb.YLength+.02,Y)
            b=q.optimalBoundingBox(False)
            for n,other in context.items():
                if not b.intersect(other.optimalBoundingBox(False)):continue
                v=sum(abs(s.Volume) for s in q.common(other).Solids)
                if v>.001:print('OVERLAP',k,n,v,flush=True)
                common_mm3[k+' '+n]=round(v,6)
            print(k,len(common_mm3),flush=True)
        both={**local,**context}
        for a,b in [('WEPlate','RBOuter'),('WESeat','RBOuter'),('WESeat','RearStub'),
                    ('WEPlate','RearHub'),('WEFix1','RearHub'),('WESeat','RearDisc'),
                    ('WESeat','RearAlt'),('WEPlate','RBSeal2'),('WESeat','RBSeal1'),
                    ('WESeat','WEPlate'),('WEPlate','WERing1'),('WERing1','WEFix1')]:
            gap=both[a+side].distToShape(both[b+side])[0]
            gaps[a+side+' '+b+side]=round(gap,5)
            print(a,b,gap,flush=True)
    # Measure pitch along a witness near the thread pitch radius on the
    # native and the re-imported screw, without relying on face indices.
    bolt=new['WEFix2R']
    step=Part.read(str(dest/'WheelEnds.step'))
    twin=min(step.Solids,key=lambda q:(q.CenterOfMass-bolt.Solids[0].CenterOfMass).Length)
    def section(q):
        q=moved(spun(moved(q,-station),X,-90),V(-32.5,-32.5,face_z+4))
        linework=q.common(line(V(3.6,0,1),V(3.6,0,14.8)))
        return sorted(round(e.BoundBox.ZMin,5) for e in linework.Edges if e.BoundBox.ZLength>.35)
    native,imported=section(bolt),section(twin)
    print('pitch',native,imported,flush=True)
    assert len(native)==len(imported)>=9 and max(abs(a-b) for a,b in zip(native,imported))<.001
    assert max(abs(d-1.25) for d in np.diff(native[1:-1]))<.002
    result=dict(common_mm3=common_mm3,gaps_mm=gaps,
                external_screws='Conservative 15.04 mm diameter enclosing cylinders',native_thread_mm=native,step_thread_mm=imported)
    (dest/'bearing-check.json').write_text(json.dumps(result,indent=2)+'\n')
    assert max(common_mm3.values())<.001
    for side in 'LR':
        assert all(gaps[a+side+' '+b+side]==0 for a,b in [('WESeat','RBOuter'),('WEPlate','RBOuter'),
            ('WESeat','WEPlate'),('WEPlate','WERing1'),('WERing1','WEFix1')])
    # True axial section through two opposed plate fasteners. Cut slightly
    # off the ball equator only when dictated by the installed ball phase.
    outlines={}
    for k in list(new)+[j for j,r in rows.items() if r['group'] in ('Rear hubs','Rear wheel bearings')]:
        if not k.endswith('R'):continue
        q=spun(spun(moved(new[k] if k in new else shape(k),-station),X,90),Z,-45)
        outlines[k]=[[[p.z,p.x] for p in w.discretize(Deflection=.012)] for w in q.slice(Y,0)]
    (stage/'bearing-sections.json').write_text(json.dumps(outlines))
if __name__=='__main__':audit()
