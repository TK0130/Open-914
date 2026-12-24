"""Measure the drive after reopening the native assembly. All lengths in mm."""
from common import *
doc=App.openDocument(str(dest/'GA20.FCStd'))
parts={o.Name:o.Shape for o in doc.Objects}
def spheres(q,r):
    centres=[]
    for f in q.Faces:
        s=f.Surface
        if isinstance(s,Part.Sphere) and abs(s.Radius-r)<1e-6:
            if all((p-s.Center).Length>1e-5 for p in centres):
                centres.append(s.Center)
    return sorted(centres,key=lambda p:abs(p.y))

def cylinders(q):
    return [f.Surface for f in q.Faces if isinstance(f.Surface,Part.Cylinder)]
def longest(q):
    return max((f for f in q.Faces if isinstance(f.Surface,Part.Cylinder)),key=lambda f:f.Area).Surface
def gap(a,b):
    return a.distToShape(b)[0]
report={}
for code in itertools.product('IE','AB','RL'):
    tag=''.join(code)
    def part(k):return parts['GA'+k+tag]
    rod,tube,lever,tappet=map(part,['Push','Tube','Lever','Tappet'])
    shaft=parts['GARockerShaft'+tag[1:]]
    p,q=spheres(rod,5)
    a,=spheres(tappet,5.13)
    b,=spheres(lever,5.13)
    n=q-p
    length=n.Length
    n.normalize()
    planes=[f.Surface.Position.dot(n) for f in tube.Faces if isinstance(f.Surface,Part.Plane) and abs(f.Surface.Axis.dot(n))>.999999]
    line=longest(tube)
    dims=dict(centres=length,lower_error=(a-p).Length,upper_error=(b-q).Length,
              tube_length=max(planes)-min(planes),axis_error=max((v-line.Center).cross(line.Axis).Length for v in [p,q]),
              follower_od=longest(tappet).Radius*2,shaft_od=max(c.Radius for c in cylinders(shaft) if abs(c.Axis.x)>.9999)*2,
              rocker_gap=gap(lever,shaft),lash=gap(part('Valve'),part('Adjust')),cam_gap=gap(tappet,parts['GACam']))
    row={k:round(v,6) for k,v in dims.items()}
    print(tag,row,flush=True)
    assert max(row[k] for k in ['lower_error','upper_error','axis_error'])<.00001
    assert (row['centres'],row['tube_length'],row['follower_od'],row['shaft_od'])==(260,208,23.97,19.96)
    assert row['lash']==(.15 if tag[0]=='I' else .2)
    assert abs(row['cam_gap']-.15)<.0001 and abs(row['rocker_gap']-.055)<.0001
    report[tag]=row
    if tag=='IAR':
        # The plane follows both actual ball centres and the vehicle vertical.
        normal=n.cross(Z)
        normal.normalize()
        up=normal.cross(n)
        sections={}
        for k in ['Tappet','Push','Tube','SealInner','SealOuter','Lever']:
            wires=part(k).slice(normal,normal.dot(p))
            assert wires and all(w.isClosed() for w in wires),k
            sections[k]=[[[round((v-p).dot(n),5),round((v-p).dot(up),5)]
                        for v in w.discretize(Deflection=.004)] for w in wires]
        (stage/'pushrod-cuts.json').write_text(json.dumps(sections))
(dest/'rocker-dimensions.json').write_text(json.dumps(report,indent=2)+'\n')
App.closeDocument(doc.Name)
