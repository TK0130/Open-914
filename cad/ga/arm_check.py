"""Trial registration against the saved console, wheel end, hub and CV."""
from tub_check import *
from arms import origin
from shim_kit import shim

def audit():
    arm=read_set(dest/'Arms.FCStd')
    console=read_set(dest/'Returns.FCStd')
    kits=read_set(dest/'WheelEnds.FCStd')
    gates=data(dest/'console-gauge.json')
    report={}
    def dims(q):return q.optimalBoundingBox(False)
    boxes={k:dims(q) for k,q in arm.items()}
    def triangle(points):
        return sorted(round(math.dist(a,b),4) for a,b in itertools.combinations(points,2))
    for s,n in [('R',1),('L',-1)]:
        # Orient the three mm example with the forked ends toward the inboard edge.
        sh=moved(spun(shim(3),X,180),origin+V(36,710,48))
        if n<0:sh=sh.mirror(O,Y)
        plate=arm['TAPlate'+s]
        carrier=arm['TALink'+s]
        def axes(q,d,r):
            found=set()
            for f in q.Faces:
                a=f.Surface
                if isinstance(a,Part.Cylinder) and abs(a.Axis.dot(d))>.99999 and abs(a.Radius-r)<.0001:
                    found.add(tuple(round(t,4) for t in a.Center-a.Center.dot(d)*d))
            return sorted(found)
        def points(q,r):return [p[:2] for p in axes(q,Z,r)]
        plate_xy=points(plate,5.6)
        pilot_xy=points(console['FitR08'+s],4.25)
        pivot=axes(console['FitR07'+s],Y,7.6)
        assert axes(carrier,Y,7.6)==pivot==[(1540,0,74)]
        print('PLATE',plate_xy,pilot_xy,flush=True)
        assert len(plate_xy)==len(pilot_xy)==3
        for x,y in plate_xy:
            test=cyl(x,y,95,5,38)
            for q in [plate,carrier,sh]:
                assert sum(abs(u.Volume) for u in test.common(q).Solids)<.001
        assert len(points(carrier,3.4))==12
        for x,y in plate_xy:
            neighbours=[p for p in points(carrier,3.4) if math.dist(p,(x,y))<7.2]
            assert len(neighbours)==4
            assert math.dist(np.mean(neighbours,axis=0),(x,y))<.001
        # At a horizontal section a radius 5 bolt centre can move at most
        # +/-5 and +/-1 within a 20 x 12 slot. Two such centres cannot
        # shorten the longest side by more than 2 sqrt(26), in any pose.
        deficit=max(triangle(plate_xy))-max(triangle(pilot_xy))-2*sqrt(26)
        assert deficit>0
        def gap(a,b):return round(a.distToShape(b)[0],5)
        gaps={}
        corner={k:q for k,q in kits.items() if k.endswith(s)}
        for k,r in rows.items():
            if (k.startswith('CV') and k.endswith('Out'+s)) or k in ('RearDisc'+s,'SportR'+s,
                  'RubberR'+s,'RearStub'+s,'RearHub'+s,'HalfShaft'+s):corner[k]=shape(k)
        trial={k:q for k,q in console.items() if k.endswith(s) and k.startswith(('FitR06','FitR07','FitR08'))}
        contacts={};interference={}
        targets={**corner,**trial,'Shim':sh}
        extents={k:dims(a) for k,a in targets.items()}
        for k,q in arm.items():
            if not k.endswith(s):continue
            for other,a in targets.items():
                if not boxes[k].intersect(extents[other]):continue
                v=sum(abs(u.Volume) for u in q.common(a).Solids)
                table=interference if other in trial else contacts
                table[k+' '+other]=round(v,5)
                if v>.001:print('COMMON',k,other,v,flush=True)
            print('Tested',k,flush=True)
        q={**corner,**arm,**trial,'Shim'+s:sh}
        for a,b in [('TAThroat','WESeat'),('TAThroat','CVRaceOut'),('TAThroat','CVCapOut'),
            ('TAInner','TAThroat'),('TAOuter','TAThroat'),('TATube','TAInner'),
            ('TATube','TAOuter'),('TAPlate','TALink'),('Shim','TALink'),
            ('TAEndOut','TALink'),('TAEndIn','FitR07'),('TAShaft','TABushIn'),
            ('TATube','TABushOut'),('TAOuter','TABrace'),('TAInner','TAStay2')]:
            gaps[a+' '+b]=gap(q[a+s],q[b+s])
        for a in ['TAOuter','TABrace','TALink']:
            for b in ['SportR','RubberR']:
                gaps[a+' '+b]=gap(q[a+s],q[b+s])
                assert gaps[a+' '+b]>0
        print(s,gaps,flush=True)
        land=gates[s]['land_mm'][2]
        data_side=dict(plate_xy=plate_xy,pilot_xy=pilot_xy,pivot_xz=pivot[0][::2],
            plate_sides=triangle(plate_xy),pilot_sides=triangle(pilot_xy),
            minimum_unabsorbed_span_mm=round(deficit,4),console_land_z=land,
            example_shim_top_z=round(dims(sh).ZMax,4),
            gaps_mm=gaps,corner_and_shim_mm3=contacts,body_trial_mm3=interference)
        # Probe the actual inboard bearing boss at r=12, clear of its chamfer.
        web=trial['FitR07'+s].common(line(V(1552,370*n,74),V(1552,440*n,74)))
        def inner_y(a):return min(abs(dims(a).YMin),abs(dims(a).YMax))
        data_side['inboard_stud_exposure_mm']=round(inner_y(web)-inner_y(q['TAEndIn'+s]),4)
        report[s]=data_side
    (dest/'arms-registration.json').write_text(json.dumps(report,indent=2)+'\n')
    for a in report.values():
        assert max(a['corner_and_shim_mm3'].values())<.001
    cuts={}
    for k,q in arm.items():
        if k.endswith('R') and k.startswith(('TATube','TAShaft','TAEnd','TABush','TALink')):
            cuts[k]=[[[p.y,p.z-74] for p in w.discretize(Deflection=.01)] for w in q.slice(X,1540)]
    (stage/'arms-sections.json').write_text(json.dumps(cuts))

if __name__=='__main__':audit()
