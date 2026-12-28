"""Late 914-4 external regulator and bracket. Internal valving unmeasured."""
from brake_fittings import *

inlet=V(0,-19,-24)
left=V(0,-45,23)
right=V(-24,-45,0)
ports=[(inlet,-Z),(left,Z),(right,-X)]

def housing():
    neck=aim(lathe([(0,8),(16,8),(16,12),(12.35,16),(12.35,31),
            (14.96,36),(14.96,54),(13.5,56),(0,56)],
            [0,.62,1,1.8,2.4,2,1.2,.7,0]),O,-Y)
    flange=aim(slab(43,43,5.6,1.5,8),O,-Y)
    flange=roll(flange,1,1,-9.5)
    bosses=[aim(lathe([(0,-20),(10.45,-20),(9.25,-5.4),(9.25,-1.7),
        (8.53,-1),(7.3,-1),(7.3,0),(0,0)],[0,.5,.72,.44,.3,.14,.15,0]),c,d)
        for c,d in ports]
    q=joined(neck,[flange,*bosses])
    # The crossing drillings join the two outlet ports. Leave
    # a solid divider to the inlet to avoid implying an open bypass.
    return trim(q,[*[aim(socket(25),c,d) for c,d in ports],
                   *[cyl(x,1,z,3.04,9,-Y) for x,z in grid()]])

def grid():
    return [(a*15.8,b*15.8) for a in (-1,1) for b in (-1,1)]

def spring_case():
    foot=aim(slab(43,43,5.6,1.5,5.6),O,Y)
    foot=roll(foot,.9,1,7.1)
    tube=lathe([(0,6),(16.65,6),(16.65,8),(15.95,9.5),(15.95,64),
         (15.35,68.4),(12,71.4),(7.5,72.6),(0,72.6)],
         [0,.35,.72,1.1,3,2.1,2,1,0])
    void=lathe([(0,0),(13.7,0),(13.7,63.3),(12.65,66),(9,68.65),
        (5.06,68.65),(5.06,75),(0,75)])
    return trim(foot.fuse(aim(tube,O,Y)),[aim(void,O,Y),
        *[cyl(x,0,z,3.22,9,Y) for x,z in grid()]])

def bracket():
    leg=strip([V(-34,y,z) for y,z in [(0,-23.5),(0,25),(26,25)]],68*X,3,3.3)
    leg=edge_round(leg,3,lambda e:abs(e.Length-3)<.0001 and
                (e.CenterOfMass.z<-23 or e.CenterOfMass.y>25.5))
    return trim(leg,[cyl(0,-3,0,14,6,Y),
        *[cyl(x,-3,z,3.3,6,Y) for x,z in grid()],
        *[cyl(x,15,21,4.45,9) for x in (-27,27)]])

def populate():
    def put(k,label,q,c,d,row='P265-26'):
        add('HPReg'+k,label,row,q,c,d,'Brake pressure regulator')
    put('Valve','Three-port regulator body',housing(),'#a08b65',-28*Y)
    put('Plug','End plug',aim(flats(24,56,5.6,1.1),O,-Y),plating,-52*Y)
    put('Mount','Folded firewall bracket',bracket(),plating,22*Z)
    put('Case','Spring housing',spring_case(),'#33383b',40*Y)
    bolt=lathe([(0,-7.75),(2.49,-7.75),(3,-7.24),(3,7.1),(5,7.1),
        (5,12.63),(4.56,13.1),(0,13.1)]).cut(hexagon(5,10,4))
    for i,(x,z) in enumerate(grid(),1):
        put('Screw'+str(i),'Housing cap screw '+str(i),
            aim(bolt,V(x,0,z),Y),turned,65*Y+V(x,0,z))
    screw=lathe([(0,62),(4.39,62),(5,62.61),(5,83.2),(4.4,83.8),(0,83.8)])
    put('Adjust','Recessed adjuster',aim(screw.cut(hexagon(5,78,8)),O,Y),iron,89*Y)
    put('Lock','Adjuster locknut',aim(flats(17,72.6,7).cut(cyl(0,0,71,5.06,12)),O,Y),plating,66*Y)
    washer=ring(7.4,4.1,26.5,2).cut(spun(box(3.5,-.44,26,6,.88,3),X,12,27*Z))
    nut8=flats(13,28.5,6.5).cut(cyl(0,0,27,4.04,10))
    for i,x in enumerate([-27,27],1):
        put('Washer'+str(i),'A8 split lock ring '+str(i),moved(washer,V(x,15,0)),turned,40*Z,'P265-35')
        put('Nut'+str(i),'M8 firewall nut '+str(i),moved(nut8,V(x,15,0)),plating,57*Z,'P265-45')
