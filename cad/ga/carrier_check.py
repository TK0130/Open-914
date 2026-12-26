"""Compare the existing drivetrain with a second pose registered to the seats.
All offsets come from the saved B-reps. Neither pose changes the master.
"""
from common import *
master=dest.parent/'master'
docs=[App.openDocument(str(p)) for p in (dest/'Carrier.FCStd',dest/'Cooling.FCStd',master/'Open914.FCStd')]
mount,air=[{a.Name:a.Shape for a in d.Objects} for d in docs[:2]]
car=docs[-1]
rows=[r for r in json.loads((master/'parts.json').read_text()) if r['base']]
stationary={}
unit=dict(air)
for r in rows:
    k=r['key']
    if k in ('R09L','R09R','C05'):continue
    q=car.getObject(r['native']).Shape
    if k.startswith('GA') or r['group'] in ('Transaxle','Gearbox outputs','Clutch'):unit[k]=q
    else:stationary[k]=q
def cut(q,y,z):
    edges=q.common(line(V(1150,y,z),V(1600,y,z)))
    assert edges.Edges,(y,z)
    return edges.BoundBox
# Look beside the holes at intact material on each side of the joint.
planes=[]
for side,s in [('L',-1),('R',1)]:
    for z in (92,121):
        y=54*s
        a=cut(unit['GACase'+side],y,z).XMin
        b=cut(mount['MountBracket'+side],y,z).XMax
        planes.append(dict(side=side,y=y,z=z,case_x=round(a,4),plate_x=round(b,4),offset=round(b-a,4)))
print(planes,flush=True)
dx=planes[0]['offset']
assert all(abs(p['offset']-dx)<.001 for p in planes)
report=dict(samples=planes,trial_shift_x=dx,master_count=len(rows),moving_count=len(unit),
            replaced=['C05','R09L','R09R'],seats={},probes=[])
for side in ('L','R'):
    def radius(q):
        return sorted(round(f.Surface.Radius,4) for f in q.Faces if isinstance(f.Surface,Part.Cylinder)
                      and abs(f.Surface.Axis.z)>.999 and abs(f.Surface.Center.y) > 440)
    old=radius(car.getObject('R09'+side).Shape)
    new=radius(mount['MountSeat'+side])
    assert 3.5 in old and 4.35 in new,(old,new)
    report['seats'][side]=dict(original_diameter=7,trial_diameter=8.7,bolt_diameter=8)
for p in json.loads((dest/'cooling-space.json').read_text())['sections']:
    lower=p['wall']=='C05'
    wall=mount['MountWall'] if lower else car.getObject('R01').Shape
    back=cut(wall,p['y'],p['z']).XMax
    gap=p['forward_x']-back
    report['probes'].append(dict(y=p['y'],z=p['z'],panel='MountWall' if lower else 'R01',
        original_gap=p['gap_mm'],revised_gap=round(gap,4),shifted_gap=round(gap+dx,4)))
# Reject disjoint bounding boxes before asking the kernel for common solids.
# Compare every new part with the retained shell and with both power-unit
# poses. Check moved rigid parts against the stationary car, including CVs.
boxes={}
def overlap(left,right,tag):
    hit={};n=0
    def bounds(k,q):
        if k not in boxes:boxes[k]=q.optimalBoundingBox(False)
        return boxes[k]
    right_boxes={key:t.BoundBox for key,t in right.items()}
    for k,q in left.items():
        bb=q.BoundBox
        for key,t in right.items():
            if not bb.intersect(right_boxes[key]):continue
            if not bounds(k,q).intersect(bounds(key,t)):continue
            n+=1
            c=q.common(t)
            value=sum(abs(s.Volume) for s in c.Solids)
            if value>.001:
                hit[k+' '+key]=round(value,5)
                print(tag,k,key,hit[k+' '+key],flush=True)
    report[tag]=dict(candidate_pairs=n,intersections_mm3=hit)
    (stage/'mount-progress.json').write_text(json.dumps(report,indent=2))
overlap(mount,stationary,'body')
overlap(mount,unit,'current')
moved_unit={k:moved(q,dx*X) for k,q in unit.items()}
boxes.clear()
overlap(mount,moved_unit,'seat_trial')
overlap(moved_unit,stationary,'trial_vehicle')
# The gearbox moves relative to the fixed wheel ends. The joint centers
# are deliberately left apart, with no implied change of shaft length.
for key in ('DriveFlangeL','DriveFlangeR'):
    assert abs(unit[key].optimalBoundingBox(False).Center.x-1940)<.01
report['output_axis_x']=[1940,1940+dx]
(dest/'carrier-space.json').write_text(json.dumps(report,indent=2)+'\n')
for d in docs:App.closeDocument(d.Name)
