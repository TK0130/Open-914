"""Static comparisons of reopened solids, independent of generator variables."""
from tub_check import *
from arm_case import save

def axes(q,d,r):
    found=set()
    for f in q.Faces:
        a=f.Surface
        if isinstance(a,Part.Cylinder) and abs(a.Axis.dot(d))>.99999 and abs(a.Radius-r)<.0001:
            found.add(tuple(round(t,5) for t in a.Center-a.Center.dot(d)*d))
    return sorted(found)
def volume(q):return sum(abs(u.Volume) for u in q.Solids)
def bounds_of(q):return q.optimalBoundingBox(False)

def audit():
    mounts=read_set(dest/'Mounts.FCStd')
    arms=read_set(dest/'Arms.FCStd')
    body=read_set(dest/'Returns.FCStd')
    body.update(read_set(dest/'Arches.FCStd'))
    report={}
    for s,n in [('R',1),('L',-1)]:
        q={k[:-1]:a for k,a in {**body,**arms,**mounts}.items() if k.endswith(s)}
        for k in ['TubC06','RegSeat','R10','R11','SportR','RubberR']:q[k]=shape(k+s)
        boxes={k:bounds_of(a) for k,a in q.items()}
        pairs={};gaps={}
        for a in ['JigR06','JigR07','JigR08','JigShim']:
            for b in q:
                if b.startswith(('Jig','FitR06','FitR07','FitR08')) or not boxes[a].intersect(boxes[b]):continue
                v=volume(q[a].common(q[b]))
                pairs[a+' '+b]=round(v,6)
                if v>.001:print('CLASH',s,a,b,v,flush=True)
            print('tested',s,a,flush=True)
        for a,b in [('JigR06',k) for k in ('TubC06','RegSeat','JigR07','JigR08','TAInner','TAOuter','TATube')]+[
                ('JigR07','TAEndIn'),('JigShim','TALink'),('JigShim','JigR08'),('TALink','TAEndOut')]:
            gaps[a+' '+b]=round(q[a].distToShape(q[b])[0],5)
        print(s,gaps,flush=True)
        pilot=[p[:2] for p in axes(q['JigR08'],Z,4.25)]
        assert len(pilot)==3 and pilot==[p[:2] for p in axes(q['TAPlate'],Z,5.6)]
        axis=axes(q['JigR07'],Y,7.6)
        assert axis==axes(q['TALink'],Y,7.6)==axes(q['TAEndIn'],Y,7)==[(1540,0,74)]
        z=round(boxes['JigR08'].ZMin,5)
        shanks={};lands=[]
        for x,y in pilot:
            tool=cyl(x,y,94,5,z-94)
            shanks[str((x,y))]=[round(volume(tool.common(q[k])),6) for k in ('TAPlate','TALink','JigShim')]
            face=q['JigR08'].common(line(V(x+8,y,110),V(x+8,y,146)))
            lands.append(round(bounds_of(face).ZMin,5))
        assert lands==[z]*3 and z==round(boxes['JigShim'].ZMax,5)
        # At radius 12 on the mounting faces, away from the counterbores.
        def span(k,y1,y2):
            web=q[k].common(line(V(1552,y1*n,74),V(1552,y2*n,74)))
            b=bounds_of(web)
            return sorted([round(abs(a),4) for a in (b.YMin,b.YMax)])
        inner=span('JigR07',370,440)
        outer=span('TALink',730,775)
        def tip(k):return sorted(abs(y) for y in (boxes[k].YMin,boxes[k].YMax))
        exposure=[round(inner[0]-tip('TAEndIn')[0],4),round(tip('TAEndOut')[1]-outer[1],4)]
        print('stack',s,inner,outer,exposure,flush=True)
        x,y=max(pilot)
        report[s]=dict(pairs_mm3=pairs,gaps_mm=gaps,pivot_xz=axis[0][::2],pilot_xy=pilot,
            shank_plate_link_shim_mm3=shanks,land_z=lands,inner_abs_y=inner,outer_abs_y=outer,
            stud_exposure_mm=exposure,group8_c=dict(candidate_seat_mm=[x,y,z],head_mm=[x,y,z-182],
                 projection_mm=182,target_mm=846,bead_mm=None,residual_mm=None))
        if s=='R':
            cuts={}
            for k in ('FitR06','JigR06','TAInner','TAOuter','TATube'):
                cuts[k]=[[[p.x,p.z] for p in w.discretize(Deflection=.03)] for w in q[k].slice(Y,547)]
            for k in ('JigR07','FitR07','TAEndIn','TAEndOut','TALink','JigR08','JigShim','TABushIn','TABushOut'):
                cuts[k]=[[[p.y,p.z] for p in w.discretize(Deflection=.02)] for w in q[k].slice(X,1540)]
            (stage/'mount-sections.json').write_text(json.dumps(cuts))
    (dest/'mount-check.json').write_text(json.dumps(report,indent=2)+'\n')
    for r in report.values():
        assert max(r['pairs_mm3'].values())<.001
        assert max(max(a) for a in r['shank_plate_link_shim_mm3'].values())<.001
        for k,d in r['gaps_mm'].items():
            assert d>0 if k.split()[1] in ('TAInner','TAOuter','TATube') else d<.001,(k,d)
    assert save('MountComparison',['Mounts','Arms'],lambda k,g:True)==42

if __name__=='__main__':audit()
