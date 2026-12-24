"""Type 4 air controls in a cold inspection pose. No kinematic constraint."""
from common import *
cable_y=-128.
shaft_x=-177.
shaft_z=124.
cable_length=469.
pitch_radius=17.
def controls():
    def flap(k,label,row,q,c=gun,d=85*Z):
        put('Flap'+k,label,'P111-'+row,q,c,d,'GA air flaps')
    # Common pivot with a ribbed vertical blade on the driver's side,
    # a short link at the opposite end, and the cable pinch arm.
    shaft=bore(shaft_x,-275,shaft_z,4,461)
    blade=panel(-177.6,-212,94,115,62,4,1.2)
    bead=[roll(panel(-180,y,92,9,46,4,3),2.2,0,-180) for y in (-252,-225,-198,-171)]
    crank=card(-135,-157,124,55,15,7,3.2).cut(bore(-142,-136,124,2.25,6))
    link=card(171,-177,110,12,36,5,2).cut(bore(-177,170,97,2.3,5))
    flap('Rod','Cross shaft, pinch arm and driver blade','25',joined(shaft,[blade,crank,link]+bead),oxide)
    # Rolled leading edge over the cooler. The exact hinge and the two
    # pressed ribs need a right-bank section.
    guide=strip([V(x,116,z) for x,z in [(-179,80),(-179,99),(-163,102),(-71,94),(-67,92)]],90*Y,1.2,6)
    guide=guide.cut(box(-188,170.8,88,19,2.4,20))
    beads=[spun(card(y,-118,100,76,3.6,1.6,5),Y,5,V(-118,0,100)) for y in (131,194)]
    flap('Guide','Passenger oil cooler air guide','23',joined(guide,beads),iron,V(25,70,45))
    for s,key in [(-1,'L'),(1,'R')]:
        bush=along(ring(6,4.08,-6,12))
        p=V(shaft_x,99*s,shaft_z)
        flap('Bush'+key,'Shaft bearing '+key,'22',moved(bush,p),rubber,V(0,30*s,130))
        spring=strip([V(x,p.y-4,z) for x,z in [(-188,115),(-185,115),(-185,132),(-169,132),
                     (-169,115),(-160,115)]],8*Y,.75,2)
        flap('Clip'+key,'Retaining strap '+key,'36',spring,turned,169*Z)
    # Clamp screw passes through the small lever. The wire bears against
    # the edge of the square block, clear of the screw shank.
    block=card(-131.8,-142,124,10,9,1,3).cut(bore(-142,-134,124,2.1,7))
    flap('Nut','M4 square cable clamp nut','34',block,bright,V(0,37,103))
    flap('Washer','A4.3 clamp washer','30',moved(along(ring(4.5,2.15,-135.85,.8)),V(-142,0,124)),bright,V(0,-30,103))
    screw=along(joined(hexagon(7,-138.8,2.95),[cyl(0,0,-136,2,8.15)]))
    flap('Bolt','M4 x 8 clamp screw','28',moved(screw,V(-142,0,124)),turned,V(0,-58,103))
    thermostat()
def thermostat():
    def item(k,label,row,q,c=iron,d=0):
        put('Stat'+k,label,'P111-'+row,q,c,V(d,-110,-34),'GA thermostat')
    # Horizontal bellows under the left bank. The folded shell has an
    # unmodeled charge. Nine convolutions span the two end plates.
    p=V(0,cable_y,-133)
    prof=[(0,57),(3.5,57),(3.5,63),(26,63),(27,64),(22,65)]
    for i in range(9):
        x=65+i*31/9
        prof.extend([(27,x+.9),(27,x+2.4),(22,x+31/9)])
    prof.extend([(26,97),(25,98),(4.12,98),(4.12,86),(0,86)])
    body=turn(prof,[0,0,0,.45,.48,.37]+[.57,.57,.38]*9+[.37,.38,.18,.2,0])
    item('Body','Expansion thermostat, 35 mm cold body','05',moved(body,p),'#b17a42',36)
    bracket=strip([V(x,y,-146) for x,y in [(39,-103),(59,-103),(59,-162),(99.3,-162),(99.3,-103),(119,-103)]],26*Z,2.6,4)
    bracket=trim(bracket,[axle(55,cable_y,-133,8,9),axle(94,cable_y,-133,4.8,12)]+[bore(x,-107,-133,3.5,8) for x in (47,111)])
    item('Support','U-shaped thermostat support','02',bracket,oxide,100)
    item('Fix','M8 x 15 thermostat bolt','12',moved(axis_x(joined(hexagon(13,101.65,5.3),
         [cyl(0,0,86.65,4,15.3)]),0,0,0),p),turned,175)
    item('Washer','Thermostat retaining washer','16',moved(axis_x(ring(8.5,4.75,100.62,1),0,0,0),p),bright,144)
    nut=hexagon(10,51,10).cut(cyl(0,0,50,1,13)).cut(cyl(0,0,56,3.6,7))
    item('Union','M7 x 0.75 cable union','43',moved(axis_x(nut,0,0,0),p),turned,-29)
    wheel=lathe([(3.2,-135),(7,-135),(7,-131),(16,-131),(19,-133),(19,-129.5),
                 (16.1,-128.5),(16.1,-127.5),(19,-126.5),(19,-123),(16,-125),
                 (7,-125),(7,-121),(3.2,-121)],.34)
    c=V(-122,0,-116)
    item('Wheel','Grooved cable roller','47',moved(along(wheel),c),rubber,-49)
    item('Bolt','M6 roller fastener','48',moved(along(joined(hexagon(10,-139,4),
         [cyl(0,0,-135.5,3,28)])),c),turned,-68)
    item('Seal','Roller sealing washer','50',moved(along(ring(8,3.2,-120.95,1.25)),c),bright,-16)
    # Two tangents and an exact quarter arc. The remaining length
    # projects above the shaft to allow for adjustment.
    a,b=V(55,cable_y,-133),V(-122,cable_y,-133)
    e=V(-139,cable_y,-116)
    last=e+Z*(cable_length-(a-b).Length-pi*pitch_radius/2)
    path=Part.Wire([line(a,b),arc(b,V(-122,cable_y,-116)-(X+Z)*pitch_radius/sqrt(2),e),line(e,last)])
    assert abs(path.Length-cable_length)<1e-6
    rope=path.makePipeShell([Part.Wire([Part.makeCircle(.65,a,X)])],True,False)
    item('Wire','469 mm thermostat cable','42',rope,turned,-9)
