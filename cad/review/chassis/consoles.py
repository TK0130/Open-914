"""Trailing-arm consoles. The separate carrier, alignment shims, hardware and arm are excluded."""
from forms import *
def outer():
    # Local Y goes outboard, Z down. Two inline seats plus the offset third one.
    # The rear mounting flange curls up to meet the wheelhouse.
    p=[(-61,-14),(-47,-14),(-40,-34),(51,-34),(57,-8),(55,43),(41,67),(-29,67),(-62,46)]
    s=profile([V(x,y,-2.2) for x,y in p],[4,3,4,4,6,11,13,13,8],2.2*Z)
    # Hipped field with a narrower diagonal corner. The die is open on the back.
    def die(i):
        base=[(-52,-8),(-26,-24),(45,-24),(48,35),(35,57),(-29,57),(-52,40)]
        wires=[]
        for z,d in ([(-2.6,1.25),(-1,2.6),(.5,3.25),(10.2,6.75),(11.2,7.8),(11.6,9.1)] if i
                    else [(0,0),(.5,1.4),(1.7,2.25),(11,5.2),(12.7,6.1),(13.6,7.35),(13.8,8.65)]):
            pts=[V(x-d*x/52,y-d*(y-16)/40,z) for x,y in base]
            wires.append(outline(pts,9-i*1.6))
        return Part.makeLoft(wires,True,True)
    s=s.fuse(die(0)).cut(die(1)).removeSplitter()
    # Three collars with flush lower faces. 8.5 mm unthreaded pilots for the catalog M10 hardware.
    for x,y in [(-26,37),(-26,11),(26,37)]:
        b=lathe([(0,1),(9,1),(10.5,2.5),(10.5,11.6),(11.5,13.8),(11.5,15.6),(11,16.1),(0,16.1)],
                [0,.3,.45,0,.2,0,0,0])
        s=s.fuse(moved(b,V(x,y,0))).cut(cyl(x,y,-4,4.25,25))
        s=s.cut(Part.makeCone(5.25,4.25,1,V(x,y,16.1),-Z))
    # Rear flange and tapered web, set back from the three seats.
    fold=strip([V(-37,y,z) for y,z in [(-29,-1.1),(-34,-1.1),(-34,-49)]],83*X,2.2,3.6)
    s=s.cut(box(-37,-37,-6,83,7,10)).fuse(fold)
    cheek=profile([V(45,y,z) for y,z in [(-33,-42),(-33,-1),(10,-1),(1,-14)]],2,2.2*X)
    s=s.fuse(cheek)
    return s.removeSplitter()
def inner(short_land=False,pump_relief=False):
    # View from the drivetrain. Local X aft, Y up and Z toward the drivetrain.
    edge=[(-31,-7),(-53,92),(-60,173),(59,184),(52,88),(33,-7),
          (24,-23),(10,-32),(-10,-32),(-23,-25)]
    web=profile([V(x,y,0) for x,y in edge],[36,26,5,5,20,22,16,24,18,16],2.4*Z)
    # Drawn perimeter around the pivot, plain sleeve with face bevels.
    boss=lathe([(7.6,-13),(14.5,-13),(16,-11.5),(16,-2),(20,0),(25,2.4),(22,5.1),
                (17,6.2),(16,8),(8.6,8),(7.6,7)],[0,.4,.6,.7,.7,.35,1.45,.9,.45,0,0])
    reach=93
    if short_land:
        # Set the local mounting face 0.8 above the web. The cheek returns
        # still terminate on the absolute Y=500 longitudinal inner wall.
        reach=80.8
        boss=lathe([(7.6,-.8),(15,-.8),(16.3,-.65),(19,0),(21,2.4),
                    (18,2.8),(15,3.2),(8.1,3.2),(7.6,2.7)],
                   [0,0,0,.35,.25,0,.25,0,0])
    web=web.fuse(boss).cut(cyl(0,0,-16,7.6,31))
    # Two side cheeks fan back from the pivot toward the longitudinal. Folded back edge at the sill.
    def rib(sign):
        p=[(-2,1.8),(166,1.8),(166,-reach),(61,-reach),(-2,-12)]
        if pump_relief and sign<0:
            # Upper front cheek only. Keep both returns and the web in place.
            p=[p[0],(166,1.8),(166,-3),(131,-7),(131,-67),
               (166,-73),*p[2:]]
            radii=[2,2,2,6,6,2,2,5,3]
        else:radii=[2,2,2,5,3]
        return profile([V(sign*(28+.163*(y+2)-.1*(z-1.8)),y,z) for y,z in p],radii,-2.4*sign*X)
    for k in [-1,1]:
        web=web.fuse(rib(k))
        gusset=profile([V(k*x,y,-reach) for x,y in [(44,57),(65,46),(71,166),(63,166),(45,80)]],2,2.4*Z)
        web=web.fuse(gusset)
    # Low turned return under the cheek. Retain an opening for water to escape.
    lip=profile([V(x,60,z) for x,z in [(-47,-reach),(47,-reach),(41,-31),(28,-12),(-29,-12),(-42,-34)]],6,2.4*Y)
    web=web.fuse(lip.cut(cyl(0,55,-67,7,12,Y)))
    # Raised, open-ended brake line bracket visible near the top of the replacement console.
    tab=strip([V(x,119,z) for x,z in [(-41,3.35),(-25,3.35),(-17,22),(17,22),(25,3.35),(41,3.35)]],39*Y,1.9,3.35)
    for x in (-33,33):
        for y in (127,149):tab=tab.cut(cyl(x,y,1,2,9))
    for y in [130,146]:tab=tab.cut(cyl(5,y,17,2.35,11))
    return web.fuse(tab).removeSplitter()
if __name__=='__main__':
    pad=verify(outer(),'outer')
    print('outer valid',flush=True)
    ear=verify(inner(),'inner')
    for side,k in [('R',1),('L',-1)]:
        # Move to the same nominal plane on the body without mirroring a thread.
        q=moved(spun(ear,X,90),V(1616,407,74))
        s=moved(spun(pad,Y,180),V(1616,643.1,113.1))
        def hand(a):return a if k==1 else a.mirror(O,Y)
        export('Console'+side,[('R07'+side,hand(q),-50*k*Y,steel),('R08'+side,hand(s),50*k*Y,zinc)],
               {'pivot_bore_mm':15.2,'pilot_mm':8.5,'projected_pattern_mm':[52,26],
                'pivot_axis':'Y','source':'PP318 and PP318IR / IL. Nominal carrier gap only.'})

