"""Fan and pulley. Local origin is the crank datum, positive X aft."""
from common import *

def rotor():
    def item(k,name,row,q,d,c=gun):
        put('Fan'+k,name,'P104-'+row,q,c,-d*X,'GA impeller')
    def radial_set(q,n):
        return [spun(q,X,i*360/n) for i in range(n)]
    # Hub registers over the existing crank nose. Leave the seal and
    # central bolt accessible with the pulley withdrawn.
    hub=turn([(4.25,-198),(4.25,-180),(16.1,-180),(16.1,-177),(18,-177),
              (18,-174.4),(16.1,-174.4),(16.1,-171.4),(24,-171.4),
              (24,-185),(32,-187),(32,-203),(12,-203),(12,-198)],.32)
    fasteners=radial_set(axle(-240,24,0,4.22,57),3)
    item('Hub','Stepped crank hub','16',trim(hub,fasteners),18,iron)
    item('Seal','Hub O-ring','18',Part.makeTorus(17,.96,V(-175.7,0,0),X),8,rubber)
    bolt=joined(hexagon(13,-203.4,5.4),[cyl(0,0,-198.5,4,30.5)])
    item('Center','Self-locking M8 x 30 hub bolt','19',axis_x(bolt,0,0,0),115,turned)
    def plate(ro,ri,x,w):
        return trim(axis_x(ring(ro,ri,x,w),0,0,0),fasteners)
    item('Spacer','Three-hole fan spacer','17',plate(32,13,-206,3),40,turned)
    item('Plate','Hub backing washer','43',plate(31,13,-208,2),57,bright)
    # Four tie bosses interrupt the blade train. Each quadrant has
    # eleven tapered vanes. The back of the dish carries nine radial webs.
    dish=turn([(14,-232),(30,-232),(33,-225),(70,-222),(88,-221),(118,-221),
               (118,-217),(88,-217),(71,-218),(34,-220),(32,-208),(14,-208)],.7)
    rib=xz(-1.65,[(-222,30),(-213,30),(-216,84),(-219,87),(-221,70)],[0,2,3,1,0],3.3)
    boss=axle(-266,108,0,6.9,49.5)
    blade=xz(-1.05,[(-266,97),(-266,116.6),(-220,116.6),(-220,85),(-254,90)],
             [1.4,1.5,0,1.8,6],2.1)
    wheel=joined(dish,radial_set(boss,4)+radial_set(spun(rib,X,20),9)+
                 [spun(blade,X,i*7.5) for i in range(48) if i%12])
    rivets=radial_set(axle(-285,108,0,2.64,72),4)
    item('Wheel','Radial fan wheel with ribbed back','09',trim(wheel,fasteners+rivets),104,oxide)
    pulley=turn([(92,-266),(118,-266),(118,-268),(106,-272),(106,-275),
                 (118,-279),(118,-281),(104,-281),(99,-279),(91,-270)],.55)
    item('Pulley','Grooved generator drive pulley','09',trim(pulley,rivets),178,face)
    for i,q in enumerate(radial_set(moved(turn([(0,-284),(5,-284),(5,-281),(2.5,-281),
                         (2.5,-216.5),(4.7,-216.5),(4.7,-214),(0,-214)],[0,.95,.25,.14,.14,.25,.95,0]),108*Y),4),1):
        item('Rivet'+str(i),'Pulley tie '+str(i),'09',q,210,iron)
    bolt=axis_x(joined(hexagon(13,-239.6,5.6),[cyl(0,0,-234.3,4,45.3)]),0,24,0)
    lock=axis_x(ring(7.5,4.15,-234,2).cut(box(0,-.38,-235,9,.76,4)),0,24,0)
    for i in range(3):
        item('Bolt'+str(i+1),'M8 x 45 fan bolt '+str(i+1),'26',spun(bolt,X,i*120),270,turned)
        item('Lock'+str(i+1),'B8 x 15 spring washer '+str(i+1),'33',spun(lock,X,i*120),238,bright)
