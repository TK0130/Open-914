"""Measure pierced faces, hinge axes and earlier conflicts from saved shapes."""
from tub_check import *
def axes(k,r,axis):
    centers=set()
    for f in shape(k).Faces:
        c=f.Surface
        if isinstance(c,Part.Cylinder) and abs(c.Radius-r)<1e-5 and abs(c.Axis.dot(axis))>.999999:
            p=c.Center
            centers.add((round(p.x,4),round(p.y if axis==Z else p.z,4)))
    return centers
links=[]
for s,y in [('L',-1),('R',1)]:
    for lane,pos,name in [('I',220,'Inner'),('O',455,'Outer')]:
        label=s+lane
        track=name+'Lower'+s
        front=sorted(axes('TubC04',3.5,Z)&axes(track,3.6,Z))
        rear=sorted(axes('C16'+label,2.5,Z)&axes(track,3.6,Z))
        hinge=axes('C15'+label,3.6,Y)&axes('C16'+label,3.6,Y)
        print(label,front,rear,hinge,flush=True)
        assert front==[(a+shift,y*pos) for a in (552,582)]
        assert rear==[(a+shift,y*pos) for a in (960.5,980.5)]
        assert hinge=={(995+shift,17.6)}
        links.append(dict(lane=label,beam_xy=front,tongue_xy=rear,hinge_xz=sorted(hinge)[0]))
def pierce(k,y,z):
    q=shape(k).common(line(V(1040,y,z),V(1090,y,z)))
    assert q.Edges,(k,y,z)
    return q.optimalBoundingBox(False)
land=[]
for k,y,z in [('TubC02',0,-.5),('TubC02',100,-.5),('TubC03',0,86.6),('TubC03',50,86.6),('TubC03',114,.6)]:
    a=pierce(k,y,z).XMax
    b=pierce('TubC05',y,z).XMin
    print(k,y,z,a,b,flush=True)
    assert abs(a-b)<.001
    land.append(dict(key=k,y=y,z=z,edge=round(a,5),wall=round(b,5)))
# Require a replacement pair or an explicitly separated exact box for
# every positive intersection in the original registration comparison.
alias={k[3:]:k for k in panel}
alias.update(RegWall='TubC05',RegRailL='TubR06L',RegRailR='TubR06R')
checks={**data(dest/'tub-fit.json'),**data(dest/'tub-space.json')['volume_mm3']}
pairs={}
for block in ('chassis','air_to_body'):
    for old in baseline[block]['overlap_mm3']:
        a,b=[alias.get(k,k) for k in old.split()]
        assert a in allkeys and b in allkeys
        v=checks.get(a+' '+b,checks.get(b+' '+a))
        if v is None:assert not bounds(a).intersect(bounds(b)),(a,b)
        else:assert v<=.001
        pairs[old]=[a,b,'separated bounds' if v is None else 'solid common']
assert len(pairs)==64
(dest/'tub-datums.json').write_text(json.dumps(dict(mounts=links,contact=land,comparison=pairs),indent=2)+'\n')
