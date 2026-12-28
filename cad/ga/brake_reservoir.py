"""604-00. Reservoir bench coordinates, Z up. The filler is at the origin."""
from assembly import check_fit
from bench import *
from tub_check import read_set

plastic='#e1dfce'
black='#303336'
clamp='#b29661'
ports=(3.,29.)
def nipple_z(x):return -64-.285*x

def vessel():
    # Match the sloping floor with a parallel inside cut. Keep two independent
    # drain wells below the low baffle and a common fill volume above it.
    def bowl(t):
        q=box(-46+t,-34+t,-90,92-2*t,68-2*t,90-t)
        wedge=xz(-50,[(-70,-110),(70,-110),(70,nipple_z(70)+t),
                      (-70,nipple_z(-70)+t)],0,100)
        q=q.cut(wedge)
        # A single rolling-ball corner keeps tangent spherical patches on
        # the raked floor and avoids spline drift during STEP exchange.
        q=edge_round(q,13-t,lambda e:e.BoundBox.ZMin<-40)
        return roll(q,4.8-t,2,-t)
    top=slab(93,69,13,-16,23)
    top=roll(roll(top,3,2,7),2,2,-16)
    pocket=slab(87,63,10,0,11)
    pocket=roll(pocket,2.2,2,0)
    seam=slab(94,70,13.5,-16.5,2.2)
    seam=roll(roll(seam,.7,2,-14.3),.7,2,-16.5)
    blank=joined(bowl(0),[top,seam]).cut(pocket)
    neck=lathe([(0,-3),(23,-3),(23,.3),(21,1.8),(21,9.8),
             (20.4,11.5),(0,11.5)],[0,0,.65,.5,.29,.3,0])
    # Vent spigot communicates with the space over the baffle.
    vent=axis_x(lathe([(0,-60),(2.5,-60),(3.05,-59.4),(2.85,-57),
          (2.85,-47),(4.8,-46),(4.8,-39),(0,-39)]),0,0,-6)
    spouts=[];tools=[cyl(0,0,-5,17.5,20),axle(-62,0,-6,1.92,25)]
    for x in ports:
        h=nipple_z(x)
        spouts.append(moved(lathe([(0,-28),(3.13,-28),(3.71,-27.35),(3.71,-25),
                    (3.53,-24.65),(3.53,-14),(5.55,-14),(5.55,-6),
                    (7.35,-4),(7.35,6),(0,6)],[0,.23,.17,.14,.13,.29,.55,1.1,1,0,0]),V(x,0,h)))
        tools.append(cyl(x,0,h-30,2.5,40))
    blank=joined(blank,[neck,vent,*spouts])
    cavity=bowl(2.3).cut(box(15,-39,-90,2.4,78,60))
    return trim(blank,tools+[cavity])

def lid():
    # Rounded recess, lower lip, and scalloped gripping skirt. The supplier
    # lists 51 x 14 mm. The internal thread is a clearance envelope.
    q=lathe([(21.33,2),(24.9,2),(25.5,2.6),(25.5,14.5),(24,16),
              (19.3,16),(18.65,15.5),(0,15.5),(0,13.65),(21.33,13.65)],
              [.17,.18,.38,.72,.8,.28,.33,0,0,.28])
    q=trim(q,orbit(cyl(29.6,0,1,5.02,16),range(0,360,18)))
    return q.cut(cyl(0,0,13,.63,4))

def screen():
    # Tapered cage, continuous seating lip, perforated bottom and lower band.
    q=lathe([(0,-15),(12,-15),(15.8,2),(16.5,3),(16.5,11.5),
             (19.4,11.5),(19.4,12.4),(15.35,12.4),(15.35,3.4),(14.7,2.4),
             (11.15,-13.9),(0,-13.9)],[0,.7,.6,.5,.28,.2,.25,.35,.3,.25,.36,0])
    holes=[cyl(0,0,-16,1,4)]
    for r,n in [(3,6),(6,12),(9,18)]:
        holes.extend(orbit(cyl(r,0,-16,1,4),[i*360/n for i in range(n)]))
    for i in range(3):
        cutter=panel(8,0,-11+4.5*i,2.4,3.35,.63,10)
        holes.extend(orbit(cutter,[j*15+7.5*(i%2) for j in range(24)]))
    return trim(q,holes)

def bracket():
    strap=strip([V(x,y,-33) for x,y in [(-69,36),(-47,36),(-47,-35),
                  (47,-35),(47,36),(69,36)]],14*Z,1.2,7.5)
    strap=edge_round(strap,2,lambda e:abs(e.CenterOfMass.x)>68.95 and e.Length<1.3)
    return trim(strap,[cyl(s*61,33,-26,2.45,7,Y) for s in [-1,1]])

def clip():
    # 4.2 mm spring nut at the strap ear. The panel gap is left visible.
    a=strip([V(x,y,-32) for x,y in [(-7,0),(8,0),(8,3),(-7,3)]],12*Z,.54,1.05)
    neck=spun(lathe([(0,3),(4,3),(3,5.2),(0,5.2)]),X,-90)
    a=a.fuse(moved(neck,-26*Z))
    return trim(a,[cyl(0,-1,-26,2.23,8,Y),box(-.42,2.6,-31,.84,4,10)])

def loop():
    # A slotted band and two formed ears. Installed 12 mm envelope.
    q=Part.Face(outline([V(r,0,z) for r,z in [(6,0),(6.55,0),(6.55,7),(6,7)]],.12))
    q=spun(q.revolve(O,Z,338),Z,11)
    for s in [-1,1]:
        ear=box(6.15,1.2,0,5.7,.55,7)
        ear=edge_round(ear,.95,lambda e:e.CenterOfMass.x>11.8 and e.Length<1)
        ear=ear.cut(cyl(9.2,0,3.5,1.55,3,Y))
        q=q.fuse(ear if s>0 else ear.mirror(O,Y))
    return q.removeSplitter()

def populate(origin):
    def put(k,label,row,q,c,d):
        add('HF'+k,label,'P261-'+row,moved(q,origin),c,d,'Brake fluid reservoir')
    put('Bottle','Twin-outlet reservoir with overflow','03',vessel(),plastic,O)
    put('Cap','Scalloped filler cap 51 x 14 mm','06',lid(),black,93*Z)
    put('Gasket','Filler cap gasket','07',lathe([(15.6,12.4),(20.5,12.4),
         (20.5,13.65),(15.6,13.65)],.15),'#745546',63*Z)
    put('Basket','Removable filler strainer','08',screen(),'#ccaf66',38*Z)
    put('Strap','Folded reservoir retaining strap','11',bracket(),iron,-63*Y)
    def hardware(tray,key):
        k='PET'+key
        return read_set(dest.parent/'catalog'/(tray+'.FCStd'),{k})[k]
    screw=hardware('PanelScrews','90014300702')
    seat=next(f.CenterOfMass for f in screw.Faces if isinstance(f.Surface,Part.Plane) and f.Area>40)
    screw=moved(screw,-seat)
    lock=clip()
    hose=lathe([(3.75,-50),(6,-50),(6,-38),(6.25,-37),(6.25,0),(3.75,0)],.18)
    band=loop()
    for i,x in enumerate(ports,1):
        n=2*i-3
        def feed(q,h=0):return moved(q,V(x,0,nipple_z(x)-14+h))
        put('Hose'+str(i),'Blue supply hose 50 mm '+str(i),'09',feed(hose),'#355276',-45*Z)
        put('Band'+str(i),'12 mm hose clamp '+str(i),'33',feed(spun(band,Z,90*n),-48),clamp,-72*Z)
        p=V(61*n,0,-26)
        pinch=lathe([(0,-3.65),(2.62,-3.65),(2.62,-1.75),(1.47,-1.75),
              (1.47,4.35),(1.1,4.72),(0,4.72)],[0,.32,.18,.05,.16,.15,0])
        pinch=pinch.cut(box(-3,-.42,-4,6,.84,1.18))
        nut=spun(hexagon(5.5,1.75,2.4),Z,30).cut(cyl(0,0,1,1.53,4))
        for key,name,q,d in [('Bolt','Band pinch screw',pinch,-21),('Nut','Band nut',nut,22)]:
            a=moved(spun(q,X,-90),V(9.2,0,3.5))
            put(key+str(i),name+' '+str(i),'33',feed(spun(a,Z,90*n),-48),bright,-72*Z-n*d*X)
        put('Speed'+str(i),'B4.2 spring nut '+str(i),'12',
            moved(lock if n==1 else lock.mirror(O,X),61*n*X+36.87*Y),gun,59*Y)
        put('Washer'+str(i),'Strap washer A4.3 '+str(i),'16',
            moved(spun(ring(6,2.15,34.4,1),X,-90),p),bright,-88*Y)
        put('Fix'+str(i),'B4.2 x 13 strap screw '+str(i),'20',moved(screw,p+34.4*Y),gold,-118*Y)
