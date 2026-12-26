"""Filter head and replaceable OC 28 study in engine coordinates."""
from common import *
from pump import spring_lock
mount=V(-146,96,-82)
baseplate=V(-146,149,-98)
def faceplate(y,t):
    return card(y,0,0,66,29,10,t)
def pattern(y,t):
    return [bore(x,y,0,r,t) for x,r in [(-25,4.2),(25,4.2),(-9,5.5),(9,5.5)]]
def filter_pad():
    return [moved(faceplate(-36,36),mount)],[moved(q,mount) for q in pattern(-24,25)]
def filtration():
    def emit(k,label,row,q,c,d):
        put('Filter'+k,label,row,moved(q,baseplate),c,d,'GA oil filter')
    def bracket(k,label,row,q,c,d):
        put('Filter'+k,label,row,moved(q,mount),c,d*Y,'GA oil filter')
    bracket('Gasket','Filter console gasket','P096-29',trim(faceplate(.08,.72),pattern(-1,3)),fiber,37)
    boss=joined(faceplate(.9,10.8),[card(10,0,0,33,21,6,39),
        cyl(0,53,-15.9,36.9,10),cyl(0,53,-12,21,17),cyl(0,53,-25,9.525,19)])
    boss=trim(boss,pattern(-1,15)+[bore(x,0,0,5.3,55) for x in (-9,9)]+
              [cyl(0,53,-26,6.1,28),cyl(-9,53,-9,5.4,14),
               moved(ring(29,15,-17,5.9),V(0,53,0)),cyl(9,39,-16,5.1,17)])
    bracket('Head','Oil filter intermediate flange','P096-28',boss,mag,102)
    for i,x in enumerate([-25,25],1):
        def add(k,title,row,q,d):
            bracket(k+str(i),title+' '+str(i),row,moved(along(q),x*X),turned,d)
        add('Stud','M8 x 35 console stud','P078-47',lathe([(0,-12.5),(3.7,-12.5),(4,-12.2),(4,22.2),(3.7,22.5),(0,22.5)]),61)
        add('Lock','B8 console washer','P078-58',moved(spring_lock(7.5,4.15,1.9),11.8*Z),133)
        add('Nut','M8 console nut','P078-60',hexagon(13,13.85,6.45).cut(cyl(0,0,13,4.1,9)),156)
    def element(k,title,q,c,z):
        emit(k,title,'P096-27',q,c,V(0,102,z))
    # Deep-drawn shell, rolled seam and locally indented grip band.
    can=lathe([(0,-96),(44.5,-96),(44.5,-4.8),(46.6,-4.8),(46.6,-1.8),(40,-1.8),
               (40,-2.7),(43.6,-2.7),(43.6,-3.8),(43.65,-3.8),(43.65,-95.12),(0,-95.12)],
              [0,8,.35,.62,.63,.32,.19,.01,.01,.01,7.26,0])
    tool=slab(5,7,2,-91,17,46.7,0)
    tool=roll(tool,1.7,2,-74)
    can=trim(can,orbit(tool,range(0,360,15)))
    element('Can','Spin-on oil filter canister',can,'#23282d',-161)
    disk=lathe([(9.62,-13),(12,-13),(12,-6.5),(27,-6.5),(30,-4.2),(37,-4.2),
         (38,-3.3),(43.4,-3.3),(43.4,-2.82),(39,-2.82),(37.3,-1.6),(30,-1.6),
         (27,-4.25),(12.5,-4.25),(11,-2.3),(9.62,-2.3)],.13)
    disk=trim(disk,orbit(cyl(20,0,-10,3.85,9),range(0,360,45)))
    element('Base','Eight-port filter baseplate',disk,bright,-82)
    element('Seal','Filter sealing ring',lathe([(31,-1.52),(36,-1.52),(36,0),(31,0)],.32),rubber,-47)
