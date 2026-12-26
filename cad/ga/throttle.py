"""GA 2.0 throttle study. Nominal 45 mm butterfly on the plenum pad."""
from front_comparison import *
from core import panel,axis_x
from pressure import spring
from bench import save_study
from assembly import check_fit

row='P126-38'
pivot=32
base=V(1558,0,473)
def part(k,title,q,col,d,r=row):
    add('TB'+k,title,r,moved(q,base),col,d,'GA throttle')

def flange(z,d):
    q=joined(cyl(0,0,z,31,d),[slab(30,92,10,z,d)])
    return trim(q,[cyl(0,0,z-1,22.65,d+2)]+[cyl(0,s*38,z-1,4.25,d+2) for s in (-1,1)])

def body():
    bell=lathe([(21,5),(29,5),(28,14),(27,42),(29.4,53),(29.4,66),
        (27.6,66),(26,54),(22.55,42),(21,42)],[0,1.1,1.3,1.6,1,.43,.55,1,0,0])
    q=joined(flange(1,7),[bell,axle(-38,0,pivot,10,75),panel(-38,0,pivot,52,16,6,4)])
    for s in (-1,1):
        for x in (-11,8):
            q=q.fuse(yz(x,[(23*s,7),(42*s,7),(24*s,24)],1,3))
        q=q.cut(axle(-39,20*s,pivot,2.1,7))
    nipple=lathe([(1.55,0),(4.5,0),(4.5,6),(2.45,6),(2.45,16),
                  (2.9,16.4),(2.55,18),(1.55,18)],.14)
    q=q.fuse(moved(spun(nipple,X,-90),V(0,24,23)))
    return trim(q,[cyl(0,0,0,22.55,43),axle(-42,0,pivot,4.1,84),
                   cyl(0,19,23,1.55,26,Y)])

def make():
    part('Seal','Throttle to distributor gasket',flange(0,1),'#935d39',-25*Z,'P122-12')
    housing=body()
    part('Housing','Throttle housing and vacuum takeoff',housing,'#b2b1a4',35*Z)
    blade=cyl(0,0,pivot-.6,22.45,1.2)
    shaft=axle(-47,0,pivot,4,111).cut(box(-22.49,-5,pivot-.61,44.98,10,1.22))
    for s,h in [(-1,'L'),(1,'R')]:
        x=11*s
        bit=cyl(x,0,pivot-6,1.55,12)
        blade=blade.cut(bit)
        shaft=shaft.cut(bit)
        screw=lathe([(0,-4.3),(1.48,-4.3),(1.48,4),(2.7,4),(2.7,5.5),(0,5.5)],
                    [0,.15,.1,.14,.5,0]).cut(box(-4,-.43,4.75,8,.86,2))
        part('Screw'+h,'Butterfly screw '+h,moved(screw,V(x,0,pivot)),gun,68*Z)
    part('Disc','Brass butterfly',blade,'#c18e3d',48*Z)
    part('Spindle','Slotted throttle spindle',shaft,turned,72*X)
    arm=yz(55,[(-9,32),(-7,8),(1,5),(8,27),(22,36),(19,43),(1,40)],2,2.3)
    arm=trim(arm,[axle(54,0,pivot,4.02,5),axle(54,-3,11,2.4,5),axle(54,17,38,2,5)])
    part('Lever','Pierced cable lever',arm,gun,100*X)
    part('Coil','Throttle return winding',axis_x(spring(7,.83,15,8),38.5,0,pivot),gold,86*X)
    # Recess the switch for the shaft. Socket is hollow and open along Y.
    q=joined(panel(-56,0,32,35,38,5,18),[panel(-55,0,32,55,13,6,17),
             panel(-57,0,32,37,40,5,2),box(-54,-34,19,13,20,10)])
    q=trim(q,[axle(-48,0,32,4.2,12),box(-52.6,-35,20.4,10.2,13,7.2)]+
           [axle(-58,y,32,2.35,24) for y in (-20,20)])
    part('Switch','Throttle switch with recessed plug',q,'#2b3030',-60*X,'P124-16')
    # Check the moving internals only. The lever stops are still unknown.
    for a in range(0,91,10):
        for b in (blade,shaft):
            assert volume(spun(b,X,a,pivot*Z),housing)<.001,a

if __name__=='__main__':
    make()
    save_study('Throttle',.025,check_fit)
