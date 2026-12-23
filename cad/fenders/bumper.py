"""Early US front bumper study. X aft, Y right, Z up. Dimensions in mm."""
from wing import *
from forms import outline,profile,rect,rounded

# A long circular bow and two tangent returns. Positive depth goes toward the car.
R=3740.
xc=-1350.
pivot=V(xc+R,0,0)
guard_y=394.
grille_y=567.
def turn(q,y):
    return spun(moved(q,xc*X),Z,-math.degrees(math.asin(y/R)),pivot)
def station(d,z):
    return V(xc+d,0,z)
def sweep(points,radii,side=829,bend=68,tail=-1136):
    """Sweep a closed section over a tangent arc, corner and side."""
    a=math.asin((side-bend)/(R-bend))
    theta=math.degrees(a)
    center=pivot+V(-(R-bend)*cos(a),side-bend,0)
    f=Part.Face(outline([station(*p) for p in points],radii))
    mid=spun(f,Z,theta,pivot).revolve(pivot,-Z,2*theta)
    at=spun(f,Z,-theta,pivot)
    arcpart=at.revolve(center,-Z,90-theta)
    end=spun(at,Z,theta-90,center)
    assert tail>center.x
    a=arcpart.fuse(end.extrude((tail-center.x)*X))
    return check(mid.fuse(a).fuse(a.mirror(O,Y)).removeSplitter(),'swept section')
def backcut(q,xlo,zlo,xhi,zhi):
    cutter=profile([V(x,-920,z) for x,z in [(xlo,zlo),(xhi,zhi),(-900,zhi),(-900,zlo)]],0,1840*Y)
    return q.cut(cutter)

def fascia():
    # 1.8 mm sheet with rolled top and lower lips and a six mm face rake.
    q=sweep([(26,305),(0,305),(7,153),(30,153),(30,154.8),(8.72,154.8),(1.88,303.2),(26,303.2)],
            [0,6,8,0,0,6.2,4.2,0],tail=-1100)
    # The back edge follows the slant of the front wing. Leave the
    # turned top and bottom flanges intact all the way to the ends.
    q=backcut(q,-1115,145,-1177,310)
    for sign in (-1,1):
        # Apertures and mounting features are radial to the bow.
        q=q.cut(turn(rounded(-11,-119,162,40,238,138,8,X),sign*grille_y))
        for z in (190,266):
            q=q.cut(turn(Part.makeCylinder(5.3,24,V(-5,0,z),X),sign*guard_y))
        q=q.cut(turn(rounded(-6,-8,245,24,16,9,3,X),sign*99))
        for y in (113,330,645):
            q=q.cut(turn(Part.makeCylinder(3.7,16,V(16,0,298)),sign*y))
        # Folded mounting bridge with two bolt holes, on the back of the face.
        from forms import strip
        bridge=strip([V(d,-20,z) for d,z in [(14,304),(40,304),(59,281),(59,177),(41,154),(18,154)]],
                     40*Y,1.8,5)
        for z in (197,261):
            bridge=bridge.cut(Part.makeCylinder(5.25,12,V(54,0,z),X))
        q=q.fuse(turn(bridge,sign*345))
    return check(q.removeSplitter(),'chrome')

def pad():
    # Two slopes meet in a small raised belt. The rear shelf projects under the hood edge.
    p=[(30,306),(-8,306),(-9,321),(1.5,340),(5,342),(6,347),
       (37,381),(51,383),(52,369),(30,354)]
    q=sweep(p,[2,2.2,4,3,1.6,3,8,2,2,6],side=829,bend=68,tail=-1150)
    shelf=Part.Face(outline([station(*a) for a in [(46,370),(46,382),(153,382),(153,365),(62,365)]],1.6))
    fill=spun(shelf,Z,11.9,pivot).revolve(pivot,-Z,23.8)
    q=q.fuse(fill)
    edge=[(-1176,300),(-1190,332),(-1204,352),(-1217.5,370),(-1217.5,395),(-900,395),(-900,300)]
    q=q.cut(profile([V(x,-930,z) for x,z in edge],[0,17,20,12,0,0,0],1860*Y))
    for sign in [-1,1]:
        for y in [113,330,645]:
            # Stepped sockets for the rubber moulding.
            q=q.cut(turn(Part.makeCylinder(2.85,17,V(16,0,305)),sign*y))
            q=q.cut(turn(Part.makeCylinder(5.1,4,V(16,0,305)),sign*y))
        for y in [218,462,589]:
            q=q.cut(turn(rounded(2,-36,304,20,72,16,6),sign*y))
    return check(q.removeSplitter(),'pad')

def guard():
    # Radiused rubber over-rider, with a flared rear footprint and two locating studs.
    def section(d,w,h,z,r):
        return outline([V(d,y*w/2,z+t*h/2) for y,t in [(-1,-1),(1,-1),(1,1),(-1,1)]],r)
    q=Part.makeLoft([section(-109,76,114,227,9),section(12,98,144,230,9)],True,True)
    q=q.makeFillet(8,[e for e in q.Edges if e.BoundBox.XMax<-108.99])
    q=turn(q,guard_y)
    tool=Part.Face(outline([station(*a) for a in [(7,144),(-.52,306),(50,306),(50,144)]],0))
    q=q.cut(tool.revolve(pivot,-Z,12))
    pocket=rounded(-53,-32,177,82,64,104,9,X)
    q=q.cut(turn(pocket,guard_y))
    for z in (190,266):
        boss=Part.makeCylinder(10,44,V(-54,0,z),X).fuse(Part.makeCylinder(3.8,31,V(-11,0,z),X))
        boss=boss.cut(Part.makeCylinder(1.7,10,V(12,0,z),X))
        q=q.fuse(turn(boss,guard_y))
    return check(q.removeSplitter(),'guard')

def grille():
    # Ten horizontal openings, a central rear rib and four recessed screw ears.
    p=rounded(-.6,-117,163.7,14,234,134.6,6,X)
    for i in range(10):
        z=167.4+13.08*i
        p=p.cut(rounded(-3,-113.6,z,22,227.2,9.65,1.25,X))
    p=p.fuse(box(7,-1.85,165,6.4,3.7,131))
    for y in [-108,108]:
        for z in [171,291]:
            p=p.fuse(Part.makeCylinder(7.6,9,V(3,y,z),X))
            p=p.cut(Part.makeCylinder(2.15,20,V(-3,y,z),X))
            p=p.cut(Part.makeCone(3.5,2.15,1.35,V(3,y,z),X))
    return check(turn(p.removeSplitter(),grille_y),'grille')

def apron():
    # Inset lower apron. The return rolls back under the nose at the bottom.
    q=sweep([(65,148),(39,148),(37,131),(43,87),(59,46),(70,35),(79,35),
             (79,36.2),(70.5,36.2),(60,46.7),(44.2,87.3),(38.2,131),(40.1,146.8),(65,146.8)],
            [0,4,9,45,22,7,0,0,5.8,20.8,43.8,7.8,2.8,0],side=839,bend=178,tail=-1030)
    q=backcut(q,-1116,30,-1049,156)
    for sign in [-1,1]:
        for y in (149,376,630):
            q=q.cut(turn(rounded(46,-7,143,9,14,10,4),sign*y))
        for x in (-1125,-1090):
            q=q.cut(rounded(x-8,sign*798-32,112,16,64,8,3,Y))
    return check(q.removeSplitter(),'valance')

def generate():
    for k,fn in [('B01',fascia),('B02',pad),('B03R',guard),('B04R',grille),('B09',apron)]:
        if len(sys.argv)>1 and k not in sys.argv[1:]:continue
        q=fn()
        print(k,len(q.Faces),q.Volume,q.optimalBoundingBox(False),flush=True)
        q.exportBrep(str(build/(k+'-bumper.brp')))
def bumper_set():
    out={k:Part.read(str(build/(k+'-bumper.brp'))) for k in ['B01','B02','B03R','B04R','B09']}
    # Each insert is symmetric in its tangent frame. Locate the other hand
    # by rotation so the blend faces keep their native analytic definitions.
    for prefix,y in [('B03',guard_y),('B04',grille_y)]:
        out[prefix+'L']=spun(out[prefix+'R'],Z,2*math.degrees(math.asin(y/R)),pivot)
    return out
if __name__=='__main__':generate()
