"""Check alternate rear hardware against both unmodified wheel ends and all CV stations."""
from shaft_check import load, V
from records import here, read, save
import Part
from math import sqrt

def bounds(q):return q.optimalBoundingBox(False)
def overlap(a,b):
    common=a.common(b)
    assert common.isValid()
    return round(sum(abs(q.Volume) for q in common.Solids),6)

def cylinders(q):
    return [f for f in q.Faces if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Axis.y)>.99999]

def receiver(q,center):
    matches=[f.Surface for f in cylinders(q)
              if (f.Surface.Center-center).cross(V(0,1,0)).Length<1.e-4 and abs(f.Surface.Radius-4)<.5]
    assert matches
    return round(2*min(s.Radius for s in matches),5)

def check():
    key='PET99905303500'
    bearing=load(here,'RearBearing',[key+role for role in ['Outer','InnerA','InnerB','SealA','SealB']])
    hw=read(here/'AxleHardware.json')
    hardware=load(here,'AxleHardware',hw)
    nut=hw['PET90133280600']['dimensions']
    bolt=hw['PET893407237']['dimensions']
    screw=hardware['PET893407237']
    assert abs(bounds(screw).YLength-bolt['length']-bolt['height'])<1.e-5
    # A local section through the actual fastener limits the booleans to the
    # head, neck and underhead round. The helix is checked separately.
    B=bounds(screw)
    ref=V(B.Center.x,B.YMin+bolt['height'],B.Center.z)
    neck=screw.common(Part.makeBox(16,2.8,16,ref+V(-8,-1.1,-8)))
    neck.translate(-ref)
    assert neck.isValid() and len(neck.Solids)==1
    results={}
    for h,sign in [('L',-1),('R',1)]:
        names=['RearHub','RearStub','StubWasher','StubPin','RBOuter','DriveFlange']
        for end in ('In','Out'):
            names+=['CV'+name+end for name in ('Race','Cap','Bridge1','Bridge2','Screw1','Screw2','Screw3','Screw4')]
        parts=load(here.parent/'drive','Drivetrain',[name+h for name in names])
        parts.update(load(here.parent/'ga','WheelEnds',['WEPlate'+h,'WESeat'+h]))
        p={k[:-1]:q for k,q in parts.items()}
        center=bounds(p['RBOuter']).Center
        trial={}
        for k,q in bearing.items():
            t=q.copy()
            t.rotate(V(),V(1,0,0),-90*sign)
            t.translate(center)
            trial[k[len(key):]]=t
        m={}
        for a,b in [('Outer','WESeat'),('Outer','WEPlate'),('InnerA','RearHub'),('InnerB','RearHub'),
                    ('SealA','WEPlate'),('SealB','WESeat'),('SealB','RearStub'),('SealA','RearHub')]:
            q,t=trial[a],p[b]
            m[a+'-'+b]=[round(q.distToShape(t)[0],6),overlap(q,t)]
        land=next(f.Surface.Radius for f in cylinders(p['RearHub']) if 20<f.Surface.Radius<22)
        washer=bounds(p['StubWasher'])
        seat=washer.YMax if sign==1 else -washer.YMin
        pin=bounds(p['StubPin'])
        cross=abs(pin.Center.y)
        # Place the nut face on the existing washer. Even a centered slot
        # cannot accept a transverse pin below the floor of the castellations.
        nut_trial=hardware['PET90133280600'].copy()
        bb=bounds(nut_trial)
        nut_trial.translate(-V(bb.Center.x,bb.Center.y,bb.ZMin))
        nut_trial.rotate(V(),V(1,0,0),-90*sign)
        nut_trial.translate(V(center.x,sign*seat,center.z))
        nut_fit=dict(washer=seat,pinAxis=cross,slotFloor=round(seat+nut['floor'],5),
            pinOverlap=overlap(nut_trial,p['StubPin']),
            nominalPinShortfall=round(seat+nut['floor']+2-cross,5),
            endProjection=round(seat+nut['height']-abs(bounds(p['RearStub']).Center.y)-bounds(p['RearStub']).YLength/2,5))
        print(h,m,nut_fit,flush=True)
        holes={}
        for end in ('In','Out'):
            mate='RearStub' if end=='Out' else 'DriveFlange'
            for j in range(1,5):
                old=p['CVScrew'+str(j)+end]
                position=bounds(old).Center
                bridge=p['CVBridge'+str(1+(j-1)//2)+end]
                dims=[receiver(q,position) for q in (bridge,p['CVCap'+end],p['CVRace'+end],p[mate])]
                # Material span from the bridge contact plane to the receiving face.
                a,b=bounds(bridge),bounds(p[mate])
                span=abs(a.Center.y-b.Center.y)+a.YLength/2-b.YLength/2
                # Seat against the bridge with the tip aimed at the flange.
                direction=1 if b.Center.y>a.Center.y else -1
                t=neck.copy()
                if direction<0:t.rotate(V(),V(1,0,0),180)
                face=a.Center.y-direction*a.YLength/2
                t.translate(V(position.x,face,position.z))
                common=overlap(t,bridge)
                f=bolt['fillet']
                offset=f-(dims[0]-bolt['diameter'])/2
                lift=f-sqrt(f*f-max(offset,0)**2)
                assert common>0 and lift>0
                t.translate(V(0,-direction*(lift+.0005),0))
                assert overlap(t,bridge)==0
                holes[end+str(j)]=dict(bore=dims,stack=round(span,6),reach=[round(L-span,6) for L in (bolt['length'],48)],
                    radial=round((min(dims)-bolt['major'])/2,6),neckOverlap=common,
                    seatLift=round(lift,6),oldSeatGap=round(old.distToShape(bridge)[0],6))
        print(h,holes['In1'],holes['Out1'],flush=True)
        results[h]=dict(contacts=m,hubDiameter=round(2*land,5),nut=nut_fit,cv=holes)
    save(here/'axle-check.json',results)

if __name__=='__main__':check()
