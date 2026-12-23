"""Front suspension repair regions. All locations require an undamaged shell."""
from forms import *
def front():
    edge=[(-64,14),(-52,22),(-19,19),(-14,15),(14,15),(19,19),(55,22),(64,15),
          (65,-37),(0,-78),(-65,-37)]
    a=profile([V(x,y,0) for x,y in edge],[3,6,4,4,4,4,5,3,8,10,8],2.2*Z)
    # Two circular seats linked by the pressed channel between them. Both surfaces are open below.
    def raised(inner):
        r,h=(15.3,9.8) if inner else (17.5,12)
        foot=lathe([(0,0),(r,0),(r,h-7.8),(r-4,h),(0,h)],[0,0,2.2,2.4,0])
        bridge=prism([(-38,y,z) for y,z in [(-r+5,0),(r-5,0),(r-9,h),(-r+9,h)]],76*X)
        bridge=edge_round(bridge,3,lambda e:e.BoundBox.XLength>70 and e.CenterOfMass.z>h-1)
        return bridge.multiFuse([moved(foot,x*X) for x in [-38.5,38.5]]).removeSplitter()
    # The shallow reinforcing swage runs down the center towards the single lower boss.
    a=a.fuse(moved(drawn(24,40,21,37,2.2,4.9,2.8),-26*Y))
    a=a.cut(moved(drawn(22,38,19,35,0,2.7,2),-26*Y))
    a=a.fuse(raised(False)).cut(raised(True)).removeSplitter()
    for x,y,h in [(-38.5,0,12),(38.5,0,12),(0,-62,2.2)]:
        ring=lathe([(0,h),(12.5,h),(12.5,h+.65),(10.7,h+2.2),(10.7,h+9.9),(10,h+10.6),(0,h+10.6)],
                   [0,0,.35,.4,0,0,0])
        a=a.fuse(moved(ring,V(x,y,0))).cut(cyl(x,y,-1,4.25,26))
        a=a.cut(Part.makeCone(5.25,4.25,1,V(x,y,h+10.6),-Z))
    return a
def cross():
    # Service-panel perimeter, flat welding margin and shallow draw surrounding the insert.
    s=profile([V(x,y,0) for x,y in [(-45,-55),(45,-55),(45,25),(23,51),(-23,51),(-45,25)]],
              [1.5,1.5,21,19,19,21],2*Z)
    pad=lathe([(0,2),(36,2),(30,6),(20,18),(0,18)],[0,0,5,5,0])
    cavity=lathe([(0,0),(35.4,0),(28.7,4.5),(19.1,16),(0,16)],[0,0,5,3,0])
    ridge=strip([V(-11,y,z) for y,z in [(-54,1.05),(-37,5.25),(-19,5.25)]],22*X,2,4)
    # Embossed tongue meets the curved dome at its low end.
    blank=box(-11,-54,-1,22,31,5)
    s=s.cut(blank).fuse(ridge)
    for side in [-1,1]:
        s=s.fuse(prism([(side*10.2,y,z) for y,z in [(-54,0),(-54,2),(-37,6.25),(-21,6.25),(-21,0)]],side*1.4*X))
    s=s.fuse(pad).cut(cavity).cut(cyl(0,0,14,12.1,8))
    boss=lathe([(5.25,4),(10.6,4),(11.9,5.3),(11.9,18),(16.5,18),(16.5,21.5),
                (10.2,21.5),(10.2,26),(9.6,26.6),(6.15,26.6),(5.25,25.7)],
               [0,0,0,0,.65,.65,.5,0,0,0,0])
    return s,boss
if __name__=='__main__':
    a=front()
    pad,b=cross()
    export('Arm',[('F08R',a,O,steel)],{'pitch_mm':77,'third_offset_mm':62,'pilot_mm':8.5})
    export('Cross',[('F09L',pad,O,steel),('F10L',b,33*Z,zinc)],{'pilot_mm':10.5,'bore_mm':24.2,'register_mm':23.8})
