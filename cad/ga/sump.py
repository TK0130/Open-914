"""Sump service items. The strainer gauze is represented by a thin skin."""
from common import *
screen=V(-18,0,-162)
sender=V(82,-13,-153)
drain=V(-84,34,-153)
def sump_pad():
    pads=[cyl(screen.x,0,screen.z,51,18),cyl(sender.x,sender.y,sender.z,46,10),
          cyl(drain.x,drain.y,drain.z,15,16)]
    tools=[cyl(screen.x,0,-170,42.1,42),cyl(sender.x,sender.y,-160,31.5,32),
           cyl(drain.x,drain.y,-158,6.15,30)]
    tools.extend(cyl(sender.x+x,sender.y,-155,3.1,16) for x in [-35,35])
    return pads,tools

def sump():
    def emit(key,title,row,q,c,d):
        put('Sump'+key,title,row,moved(q,screen),c,d*Z,'GA strainer')
    # Capture the woven basket between rolled upper and lower stampings.
    base=lathe([(38,-2.4),(47.5,-2.4),(47.5,-1.48),(40.8,-1.48),
                (40.8,9),(39.4,10.4),(37.7,10.4),(37.7,9.4),(39.6,8.3),(39.6,.3),(38,-.2)],.28)
    ports=orbit(panel(36,0,4.2,22,5.9,2,9),range(0,360,90))
    emit('Rim','Slotted strainer foot','P096-18',trim(base,ports),bright,-43)
    mesh=lathe([(38.35,10.52),(36.7,21),(32,28),(21,31.8),(15.7,31.8),
                (15.7,31.25),(20.9,31.25),(31.6,27.55),(36.16,20.82),(37.8,10.52)],
               [0,4,5,3,0,0,3,5,4,0])
    emit('Screen','Oil strainer gauze envelope','P096-18',mesh,'#717c74',-43)
    neck=lathe([(14.1,29),(15.2,29),(15.2,32),(19.05,32),(19.05,33.1),(14.1,33.1)],.32)
    emit('Neck','Strainer pickup collar','P096-18',neck,bright,-43)
    for key,z,d in [('Upper',-1.34,-26),('Lower',-3.8,-65)]:
        emit(key,key+' strainer gasket','P096-20',ring(47.5,41.5,z,1.21),fiber,d)
    lid=lathe([(6.2,-9.8),(13,-9.8),(17,-7.1),(32,-7.1),(39,-4.99),(47.7,-4.99),
               (47.7,-3.97),(38.85,-3.97),(31.85,-6.03),(16.7,-6.03),(12.7,-8.7),(6.2,-8.7)],
              [.18,.65,.8,1.4,1.5,.24,.24,1.5,1.4,.8,.65,.18])
    # Raised radial lands in the pressed dish.
    ribs=orbit(slab(13,4.6,2,-8.05,1.35,24,0),range(0,360,45))
    emit('Lid','Pressed oil strainer lid','P096-19',joined(lid,ribs),mag,-89)
    emit('Seal','C12 x 18 cap seal','P096-21',ring(9,6.07,-11.37,1.48),gold,-111)
    nut=joined(hexagon(13,-18,6),[cyl(0,0,-13,9.2,1.54),cyl(0,0,-12,5.85,8.6)])
    emit('Cap','M8 strainer cap nut','P096-25',nut.cut(cyl(0,0,-16,4.1,15)),turned,-133)
    def plug(k,title,row,q,c,d):
        put('Sump'+k,title,row,moved(q,drain),c,d*Z,'GA strainer')
    plug('Drain','Sump drain plug','P080-15',joined(hexagon(19,-8,6.3),
         [lathe([(0,-4),(9.9,-4),(9.9,-1.65),(6,-1.65),(6,11.3),(5.4,11.9),(0,11.9)])]),turned,-85)
    plug('Crush','C12 x 18 drain seal','P080-16',ring(9,6.08,-1.57,1.45),gold,-51)

def temperature():
    def emit(k,title,row,q,c,d):
        put('Temp'+k,title,row,moved(q,sender),c,Z*d,'GA temperature sender')
    def holes(q):
        return trim(q,[cyl(x,0,-30,3.27,50) for x in (-35,35)])
    def tilt(q):return moved(spun(q,X,-57),V(0,-10,4))
    # An asymmetric stamped pocket above the sender. The inclined land
    # leaves the hex and terminal accessible from underneath.
    def pocket(w,l,r,z,h):
        return loft([(w,l,r,z,0,0),(w-4,l-7,r-2,h*.73,0,-2),
                     (w-12,l-16,r-5,h,0,-5)])
    seat=joined(cyl(0,0,-2.4,41,1.55),[pocket(46,57,19,-1.6,20)])
    seat=seat.cut(pocket(43,54,17.5,-3,18.25))
    collar=tilt(cyl(0,0,0,11,15))
    seat=joined(seat,[collar])
    seat=trim(seat,[tilt(cyl(0,0,-32,13.4,32)),tilt(cyl(0,0,-1,7.12,32))])
    emit('Plate','Oil temperature sender plate','P080-20',holes(seat),gold,-40)
    gasket=joined(ring(40.8,31.7,-.74,.65),[cyl(x,0,-.74,7,.65) for x in (-33,33)])
    emit('Gasket','Sender plate gasket','P080-30',holes(gasket),fiber,-21)
    emit('Ring','A14 x 18 x 1.5 sender seal','P097-13',tilt(ring(9,7.06,-1.6,1.5)),gold,-62)
    sensor=joined(hexagon(19,-8.9,7.2),[lathe([(0,-15.8),(5.3,-15.8),(5.3,-9.1),(8,-9.1),
               (8,-8),(7,-8),(7,15.6),(6.6,16),(5.4,16),(5.4,24),(4.85,24.6),(0,24.6)])])
    emit('Probe','M14 oil temperature sender','P097-07',tilt(sensor),gold,-84)
    blade=joined(cyl(0,0,-17.4,3.72,1.45),[box(-3.15,-.4,-24,6.3,.8,7)])
    emit('Terminal','Sender spade contact','P097-07',tilt(blade),bright,-93)
    cap=lathe([(0,-23.5),(22,-23.5),(26,-19.3),(27,-4.1),(41,-4.1),(41,-2.95),
               (25.9,-2.95),(24.9,-18.6),(21.7,-22.35),(0,-22.35)],
              [0,4,4,1,.3,.3,1,4,4,0])
    cap=cap.cut(bore(0,-40,-9.8,7.35,25))
    emit('Guard','Temperature sender wind cover','P080-37',holes(cap),gun,-122)
    for i,x in enumerate([-35,35],1):
        emit('Washer'+str(i),'C6 x 10 seal '+str(i),'P080-33',moved(ring(5,3.1,-5.33,1.1),x*X),gold,-135)
        screw=joined(hexagon(10,-9.4,3.95),[cyl(0,0,-5.9,3,10.45)])
        emit('Bolt'+str(i),'M6 x 10 plate screw '+str(i),'P080-35',moved(screw,x*X),turned,-153)
