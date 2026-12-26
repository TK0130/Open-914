"""Side shift sensitivity study. Vehicle XYZ in mm. Not a calibrated shift pattern."""
from front_comparison import *
from math import atan2,sqrt,degrees,asin
from gutter_check import volume

pin=V(1152,-18,42)
pivot=V(2107,-131,105)
ball=pivot+36*Z
groups={'front':['LinkTube','LinkKnuckle','LinkScrewFront','LinkPin'],
        'rear':['LinkRod','LinkBushL','LinkBushR','LinkHead','LinkCup','LinkScrewRear'],
        'finger':['ShiftBall']}
# Hold the cross pin on the tunnel axis. The selector moves along and turns
# about the Y axis. Solve the pin slide, tube roll and rear fork pitch so the
# ball and socket retain a common centre with a constant pin-to-ball length.
def solve(dx,dy):
    swing=App.Rotation(Y,degrees(asin(dx/36)))
    target=pivot+dy*Y+swing.multVec(ball-pivot)
    old=ball-pin
    v=target-pin
    a=sqrt(old.Length**2-v.y**2-v.z**2)
    b=sqrt(v.y**2+v.z**2-old.y**2)
    pitch=App.Rotation(Y,degrees(atan2(old.z,old.x)-atan2(b,a)))
    roll=App.Rotation(X,degrees(atan2(v.z,v.y)-atan2(b,old.y)))
    def about(r,c,d):return App.Placement(c+d-r.multVec(c),r)
    slide=(v.x-a)*X
    poses=dict(front=about(roll,pin,slide),rear=about(roll.multiply(pitch),pin,slide),
               finger=about(swing,pivot,dy*Y))
    assert (poses['rear'].multVec(ball)-target).Length<1e-7
    assert (poses['rear'].multVec(pin)-poses['front'].multVec(pin)).Length<1e-7
    return poses
def packed(p):
    return [round(v,11) for axis in (X,Y,Z) for v in p.Rotation.multVec(axis)]+[round(v,8) for v in p.Base]
def study():
    selected={k:g for g,keys in groups.items() for k in keys}
    z=zipfile.ZipFile(dest/'ExhaustDrive.FCStd')
    pairs=[('LinkHead','ShiftConsole'),('LinkCup','ShiftBall'),('LinkHead','ShiftBall'),
           ('LinkRod','SupportBar'),('LinkRod','HXUpperL'),('LinkRod','HXLowerL'),
           ('LinkScrewFront','LinkRing'),('LinkKnuckle','LinkRing'),('LinkRod','LinkKnuckle'),
           ('ShiftBall','ShiftConsole'),('LinkCup','ShiftConsole')]
    shapes={k:unpack(z,k) for k in set(selected)|{b for a,b in pairs}}
    from rear_connections import socket
    trial=socket()
    results=[]
    for dy in [0,-4,4]:
        for dx in [0,-5,5,-10,10]:
            poses=solve(dx,dy)
            q={}
            for k,orig in shapes.items():
                q[k]=orig.copy()
                if k in selected:q[k].Placement=poses[selected[k]].multiply(orig.Placement)
            gaps={}
            overlaps={}
            for a,b in pairs:
                d=q[a].distToShape(q[b])[0]
                key=a+' '+b
                gaps[key]=round(d,5)
                if d<.0001:
                    v=volume(q[a],q[b])
                    if v>.001:overlaps[key]=v
            revised=trial.copy()
            revised.Placement=poses['rear'].multiply(trial.Placement)
            gaps['TrialSocket ShiftBall']=round(revised.distToShape(q['ShiftBall'])[0],5)
            if gaps['TrialSocket ShiftBall']<.0001:
                overlaps['TrialSocket ShiftBall']=volume(revised,q['ShiftBall'])
            row=dict(dx=dx,dy=dy,pose={k:packed(p) for k,p in poses.items()},gap_mm=gaps,overlap_mm3=overlaps)
            results.append(row)
            print(dx,dy,'rod to bar',gaps['LinkRod SupportBar'],'conflicts',overlaps,flush=True)
    assert not results[0]['overlap_mm3']
    results.sort(key=lambda r:(r['dy'],r['dx']))
    (dest/'shift-motion.json').write_text(json.dumps(dict(groups=selected,samples=results),indent=2)+'\n')
if __name__=='__main__':study()
