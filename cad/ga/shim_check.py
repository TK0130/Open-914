"""Probe actual saved parts and compare possible three-point patterns to the console."""
from shim_kit import *
import zipfile

def read(k):
    q=Part.Shape()
    with zipfile.ZipFile(dest/'ShimKit.FCStd') as z:
        q.importBrepFromString(z.read(k+'.Shape.brp').decode('ascii'))
    return q

def check():
    # Use the planar face of the 3 mm member as the common cutting pattern.
    flat=[]
    for t in (2,3,4):
        q=read('CamShim'+str(t))
        b=q.optimalBoundingBox(False)
        f=max(q.Faces,key=lambda f:f.Area)
        assert len(f.Wires)==4 and abs(b.ZLength-t)<1e-5 and abs(f.Area*t-q.Volume)<.001
        flat.append(dict(thickness=t,area=round(f.Area,4),volume=round(q.Volume,4)))
    assert len(set(r['area'] for r in flat))==1
    q=read('CamShim3')
    b=q.optimalBoundingBox(False)
    origin=V(37,-34,0)
    # Recover all six feature centers and radii from cylindrical faces.
    candidates=[(f.Surface.Center,f.Surface.Radius) for f in q.Faces if isinstance(f.Surface,Part.Cylinder)]
    points={}
    for name,uv in picks.items():
        expected=origin+local(*uv)
        c,r=min(candidates,key=lambda v:math.hypot(v[0].x-expected.x,v[0].y-expected.y))
        assert math.hypot(c.x-expected.x,c.y-expected.y)<.0001
        points[name]=[round(c.x-origin.x,5),round(c.y-origin.y,5),round(2*r,4)]
    assert [p[-1] for p in points.values()]==[11.1,12,12.1,11.1,20.2,20.2]
    # Project the actual top wires for the review sheet, including the fork radii.
    face=max(q.Faces,key=lambda f:f.Area)
    wires=[[[p.x-origin.x,p.y-origin.y] for p in w.discretize(Deflection=.012)] for w in face.Wires]
    (stage/'shim-outline.json').write_text(json.dumps(wires))
    # Invariant side lengths test center registration only. The oval
    # and movement along either open slot are deliberately unconstrained.
    def triangle(pts):return sorted(round(math.dist(a[:2],b[:2]),4) for a,b in itertools.combinations(pts,2))
    body=json.loads((dest/'body-fit.json').read_text())
    pilot=triangle(body['R']['pilot_xy'])
    assert pilot==triangle(body['L']['pilot_xy'])
    tests={}
    for combo in itertools.combinations(['toe','top','large','small'],3):
        edges=triangle([points[k] for k in combo])
        delta=max(abs(e-p) for e,p in zip(edges,pilot))
        tests[' '.join(combo)]=dict(sides=edges,max_side_error=round(delta,4))
    # Defining bolt features in under-head coordinates. Intersect a
    # longitudinal witness line near pitch diameter to count the turns.
    screw=spun(moved(read('CamBoltR2'),12*X-68*Y),X,90)
    box_s=screw.optimalBoundingBox(False)
    print('screw',box_s,flush=True)
    head=screw.common(line(V(0,-15,-3),V(0,15,-3))).optimalBoundingBox(False)
    section=screw.common(line(V(4.52,0,30),V(4.52,0,54)))
    starts=sorted(e.BoundBox.ZMin for e in section.Edges if e.BoundBox.ZLength>.45)
    print('Thread intersections',starts,flush=True)
    # Repeat on the STEP solid nearest the same bolt axis.
    imported=Part.read(str(dest/'ShimKit.step'))
    body=min(imported.Solids,key=lambda a:(a.CenterOfMass-read('CamBoltR2').Solids[0].CenterOfMass).Length)
    matched=spun(moved(body,12*X-68*Y),X,90)
    sec=matched.common(line(V(4.52,0,30),V(4.52,0,54)))
    recheck=sorted(e.BoundBox.ZMin for e in sec.Edges if e.BoundBox.ZLength>.45)
    assert len(recheck)==len(starts) and max(abs(u-v) for u,v in zip(recheck,starts))<.001
    profile=[[[p.z,p.x] for p in w.discretize(Deflection=.008)] for w in screw.slice(Y,0)]
    (stage/'bolt-outline.json').write_text(json.dumps(profile))
    assert len(starts)>=14 and max(abs(v-1.5) for v in np.diff(starts[1:-1]))<.002
    assert abs(box_s.ZMax-55)<.001 and abs(head.YLength-17)<.001 and abs(box_s.ZMin+6.4)<.001
    clearances=[]
    for side in 'RL':
        for n in '123':
            key=side+n
            a,w,c=[read('Cam'+p+key) for p in ['Bolt','Lock','Plug']]
            wb=w.optimalBoundingBox(False)
            assert abs(wb.YLength-4.4)<.001
            assert abs(c.optimalBoundingBox(False).ZLength-6.2)<.001
            gap=a.distToShape(w)[0]
            print(key,'washer gap',gap,flush=True)
            assert .145<gap<.155
            clearances.append(round(gap,5))
    metrics=dict(shims=flat,blank_xy=[round(b.XLength,4),round(b.YLength,4)],features_xy_diameter=points,
                 source_pixels=picks,pixels_per_mm=px_per_mm,console_triangle_mm=pilot,center_comparisons=tests,
                 bolt=dict(under_head=round(box_s.ZMax,5),across_flats=round(head.YLength,5),
                           head_height=round(-box_s.ZMin,5),witness_z=[round(z,5) for z in starts],step_z=[round(z,5) for z in recheck],
                           pitch=round(float(np.mean(np.diff(starts[1:-1]))),5)),washer_radial_gaps=clearances)
    (dest/'shim-check.json').write_text(json.dumps(metrics,indent=2)+'\n')
    print(tests)
if __name__=='__main__':check()
