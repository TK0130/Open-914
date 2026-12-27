"""Rebuild the GA rocker sets around the inclined head datums."""
from inclined_axes import *
from timing import align,tunnel
from rockers import spacer
import link_motion as kin
from math import sin,cos,degrees

def forging(code,x,end,n,cup=None):
    pivot=V(x,kin.pivot_y,kin.pivot_z)
    N=V(0,cos(kin.tilt),-sin(kin.tilt))
    T=V(0,sin(kin.tilt),cos(kin.tilt))
    half=kin.fitting(code)[1]
    m=cos(half)*N-sin(half)*T
    center=pivot+(kin.A+kin.spec[code[0]][2]+kin.radius)*N+kin.B*T
    apex=center-kin.radius*m
    def place(q):return align(q,apex,m)
    def plate(u,points,r,w):
        return moved(spun(yz(u,points,r,w),X,-degrees(kin.tilt)),pivot)
    hub=roll(roll(axle(x-7.6,kin.pivot_y,kin.pivot_z,12.95,15.2),.75,0,x-7.6),.75,0,x+7.6)
    web=plate(-5.55,[(-4,2),(-1,12),(3.8,24),(4.8,35),(15.9,35),(17.4,22),
        (14.5,10),(10,-3),(3,-7)],[3,5,5,2,2,6,5,5,3],11.1)
    eye=place(lathe([(0,3.5),(7.6,3.5),(8.55,4.45),(8.55,15.7),(7.75,16.5),(0,16.5)],.18))
    arm=Part.makeLoft([rect(w,h,r,kin.pivot_z-z,x+u*(end.x-x),y) for w,h,r,z,u,y in [
        (11.1,16,4.6,0,0,319),(11.1,15,4.8,9,.09,318),
        (10.7,13.8,4.8,15,.33,315),(11,12.5,4.4,21,.69,(314+end.y)/2+1),
        (10.6,10.6,4.5,27,1,end.y+1.8)]],True,True)
    outside=lathe([(0,-2.4),(6.15,-2.4),(6.8,-1.75),(7.15,1.85),
                   (6.88,4.8),(5.15,6.95),(2.8,7.7),(0,7.7)],
                  [0,.23,.45,.65,.69,.85,.54,0])
    if cup is not None:outside=cup[0]
    # Spot-face the web normal to the screw before finishing the threaded boss.
    web=web.cut(tunnel(apex,m,16.2,12,9.2))
    q=joined(hub,[web,eye,arm,align(outside,end,n)])
    cuts=[axle(x-10,kin.pivot_y,kin.pivot_z,10.035,20),tunnel(apex,m,-2,26,5.07),
          Part.makeSphere(5.13,end,n),tunnel(end,n,-14,13.5,5.82) if cup is None else align(cup[1],end,n),
          tunnel(end,unit(pivot-end),0,32,1.02)]
    for u in (-6.1,4.1):
        cuts.append(plate(u,[(3,11),(7,22),(13.3,23),(11.6,14),(7,8)],2,2))
    q=trim(q,cuts)
    # Turn the spherical contact and the slotted end on a 25 mm blank.
    screw=lathe([(0,-.5),(4.25,-.5),(4.25,.88),(5,1.63),(5,24.25),(4.25,25),(0,25)])
    cap=Part.makeSphere(kin.radius,V(0,0,kin.radius)).fuse(cyl(0,0,3,6,24))
    screw=screw.common(cap).cut(box(-6,-.85,22.85,12,1.7,4))
    nut=hexagon(14,16.5,4).common(lathe([(5.5,16.5),(6.85,16.5),(8.2,17.28),
        (8.2,19.72),(6.85,20.5),(5.5,20.5),(5.06,20.06),(5.06,16.94)]))
    return q,place(screw),place(nut)

def build_set():
    def emit(k,name,row,q,color,d):
        bank('Link'+k,name,row,q,color,d,'GA inclined rockers',bank_x)
    for code,x,p,n in tracks(bank_x):
        inlet=code[0]=='I'
        arm,screw,nut=forging(code,x,p+260*n,n)
        side=1 if x>0 else -1
        offset=V(side*40,110,0)
        emit('Arm'+code,('Inlet' if inlet else 'Exhaust')+' rocker with drilled cup '+code,
            'P093-22' if inlet else 'P093-29',arm,cast,offset)
        emit('Screw'+code,'25 mm M10 x 1 crowned adjuster '+code,'P093-38',screw,turned,offset+Y*68)
        emit('Nut'+code,'M10 x 1 thin locknut '+code,'P093-47',nut,gun,offset+Y*116)
        washer=turn([(10.1,-.75),(13,-.75),(13,.75),(10.1,.75)],.13)
        emit('Thrust'+code,'Rocker thrust washer '+code,'P093-19',
             moved(washer,V(x+side*(8.35 if inlet else -8.35),kin.pivot_y,kin.pivot_z)),bright,offset*.55)
    spring=axis_x(spacer(),-11.3,0,0)
    for s,h in [(-1,'A'),(1,'B')]:
        emit('Spread'+h,'Rocker spacing spring '+h,'P093-13',
             moved(spring,V(s*62,kin.pivot_y,kin.pivot_z)),iron,65*Y)
if __name__=='__main__':
    build_set()
    save_study('LinkGear',.032,check_fit,{k:.19 for k in parts})
