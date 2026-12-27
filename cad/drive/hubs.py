"""Rear wheel ends and gearbox output flanges, arranged on the wheel datum."""
from layout import *
# Retain the measured model center of the 37 mm bearing. The inner stack
# clamps between these two faces. Stations are positive outboard on either hand.
seat_in,seat_out=661.25,698.25
washer_z,washer_t=730.,3.4
nut_z=washer_z+washer_t
def stub_thread():
    # M20 x 1.5. Match the phase of the alternate nut's internal cutter at
    # the washer face, with opposed slots on X. The start is a trial index.
    p,R=1.5,9.95
    H=p*sqrt(3)/2
    z=nut_z+p*(.5-1.22-11/360-3)
    path=Part.Wire(Part.makeHelix(p,19*p,R))
    path.translate(z*Z)
    flank=R-5*H/8
    reach=R+.09
    w=7*p/16+.09/sqrt(3)
    a,b,c,d=[V(r,0,z+t) for r,t in [(reach,-w),(flank,-p/8),(flank,p/8),(reach,w)]]
    profile=Part.Wire([Part.makeLine(a,b),Part.Arc(b,V(R-17*H/24,0,z),c).toShape(),
                       Part.makeLine(c,d),Part.makeLine(d,a)])
    # Move the start seam away from the cylinder seam without changing lead.
    tool=path.makePipeShell([profile],True,True)
    return moved(spun(tool,Z,225),225/360*p*Z)

def hubs():
    def put(key,name,row,q,col,d,group='Rear hubs'):
        wheelpart(key,name,row,q,col,d,group)
    def output(key,name,row,q,col,d):
        put(key,name,row,q,col,d,'Gearbox outputs')
    # Joint-local plane faces the halfshaft. The socket opens toward its clip.
    output_cup=flange(lathe([(6,-71),(16,-71),(16,-44),(22.42,-39),(22.42,-19.5),
             (42,-16),(46.5,-15),(47,-14),(47,-.5),(32,-.5),(30,-2.5),(26,-10),
             (12,-10),(12,-17),(6,-17)],[0,.6,.6,1,.7,1,.6,.28,.28,.35,.6,1,.5,.4,0]))
    output('DriveFlange','Differential output flange','P198-07',moved(output_cup,inner*Z),iron,-58*Z)
    seal=lathe([(22.5,87),(34,87),(34,97),(23.4,97),(22.5,96),(23.2,94),
                (30.8,94),(30.8,89.4),(23.8,89.4)],[.25,.4,.4,.3,.18,.35,.5,.5,.25])
    output('DriveSeal','Radial shaft seal 45 x 68 x 10','P181-02',seal,rubber,-95*Z)
    output('DriveWasher','Output flange washer','P198-09',ring(11.7,5.35,101.7,2.1),turned,32*Z)
    bolt=lathe([(0,54),(4.2,54),(5,54.8),(5,73),(4.3,75),(4.3,101),(5.1,103.9),
                (8.45,103.9),(8.45,111.5),(7.8,112.2),(0,112.2)]).cut(hexagon(8,107.8,7))
    output('DriveScrew','Waisted differential flange fastener','P198-10',bolt,gun,68*Z)
    # Opposite end has the same bolt circle and two split dowels.
    q=flange(lathe([(0,outer-seat_in),(22.9,outer-seat_in),(22.9,-23),(26,-20),(45,-15),
        (47,-14),(47,-.5),(32,-.5),(30,-3),(24,-8),(0,-8)],[0,.5,1,1,1,.5,.3,.4,.6,2,0]))
    q=moved(spun(q,X,180),outer*Z)
    stub=lathe([(0,660),(13.3,660),(13.3,716.9),(9.95,717.6),(9.95,753.6),(9,754.5),(0,754.5)])
    stub=joined(stub,[q,teeth(37,13.15,14.6,662,54)])
    stub=stub.cut(stub_thread())
    stub=stub.cut(axle(-12,0,747,2.16,24))
    put('RearStub','Rear stub axle with 37 spline shank','P243-14',stub,gun,-75*Z)
    hub=lathe([(10.25,720),(15,720),(15,seat_in+.2),(20.35,seat_in+.2),(21,seat_in+.85),
               (21,seat_out),(25.6,seat_out),(26.8,706),(39,713.8),(74.8,713.8),
               (76,715),(76,725.9),(44.86,725.9),(44.86,730.8),(44.3,731.35),
               (35,731.35),(34.5,733),(26,733),(24.9,730),(10.25,730)],
              [0,0,.3,.2,.2,0,.6,2,3,.6,.45,.3,.1,.18,.18,.1,.3,.5,.4,.2])
    # The through spline is cut before the shoulder holes, with a smaller relief bore.
    hub=hub.fuse(ring(16,12.95,661.4,58.6)).cut(teeth(37,13.15,14.6,660,59,.29))
    hub=trim(hub,orbit(cyl(65,0,709,7.13,23),range(0,360,90))+
             orbit(cyl(70,0,712,3.12,16),[-55,125]))
    put('RearHub','Four lug wheel hub with turned register','P242-45',hub,turned,92*Z)
    put('StubWasher','Hardened stub axle washer','P242-49',ring(21.6,10.2,washer_z,washer_t),iron,128*Z)
    nut=hexagon(30,nut_z,744.3-nut_z).fuse(cyl(0,0,744,14.7,7.7)).cut(cyl(0,0,732,10.12,23))
    nut=trim(nut,orbit(box(7,-2.35,743.85,14,4.7,10),range(0,360,60)))
    put('StubNut','Slotted rear wheel nut','P242-48',nut,gold,158*Z)
    # Shown before bending the two legs.
    pin=axle(-17,0,747,1.92,40).cut(box(-16,-.12,744,41,.24,6))
    loop=ring(3.35,1.85,-1.22,2.44)
    pin=pin.fuse(moved(loop,V(-19,0,747)))
    put('StubPin','4 x 40 split pin, straight legs','P242-50',pin,bright,158*Z+61*X)
    bearing='P242-29'
    def race(key,name,q,col,d):put('RB'+key,name,bearing,q,col,d,'Rear wheel bearings')
    # Two ball paths relieved into the corresponding rings.
    grooves=[Part.makeTorus(29.2,5.02,V(0,0,z)) for z in (671,688.5)]
    case=lathe([(32,661.25),(36.7,661.25),(37.5,662.05),(37.5,697.45),(36.7,698.25),
               (32,698.25),(32,696),(31.5,695.6),(31.5,663.9),(32,663.5)])
    race('Outer','Double row wheel bearing outer ring',trim(case,grooves),iron,-25*Z)
    for i,z in enumerate((671,688.5)):
        t=str(i+1)
        base=lathe([(21,-9.25),(25.7,-9.25),(26.8,-8.1),(26.8,8.2),(26.35,9.25),(21,9.25)],[.38,.4,.4,.3,.3,.38])
        race('Inner'+t,'Wheel bearing inner ring '+t,moved(base,(seat_in+9.25+i*18.5)*Z).cut(grooves[i]),turned,(-88+176*i)*Z)
        race('Seal'+t,'Bearing dust seal '+t,ring(31.88,26.95,661.55+i*34.7,1.65),rubber,(-130+260*i)*Z)
        for j in range(14):
            v=point((j+i*.5)*360/14,29.2)
            race('Ball'+t+'N'+str(j+1),'Wheel bearing ball '+t+'.'+str(j+1),
                Part.makeSphere(4.9,v+z*Z),bright,v*1.1+(-53+106*i)*Z)
