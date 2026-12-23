"""US 1974 rear metal bumper, with the exhaust and tow opening on vehicle left."""
from tailparts import *
guard_y=678
plug_y=-578
# The cap uses a 725 mm tangent, centred on X=2740. The chrome section
# rounds under it, with the lower edge drawn in toward the car.
face=[(2822,389.6),(2854,389.6),(2859,348),(2858,270),(2851,211.5),(2828,211.5)]
def sweep(path,t,r,y=725,pivot=2740,tail=2600):
    seed=strip([V(x,y,z) for x,z in path],Y,t,r)
    front=min(seed.Faces,key=lambda f:f.CenterOfMass.y)
    mid=front.extrude(-2*y*Y)
    c=V(pivot,y,0)
    corner=front.revolve(c,Z,90)
    side=corner.fuse(spun(front,Z,90,c).extrude((tail-pivot)*X))
    return verify(mid.fuse(side).fuse(side.mirror(O,Y)).removeSplitter(),'sweep')

def cutoff(s,x0,z0,x1,z1):
    return s.cut(profile([V(x,-950,z) for x,z in [(2440,z0),(x0,z0),(x1,z1),(2440,z1)]],0,1900*Y))

def draw(extra):
    # Rounded draw with a tapered flank. Slightly larger outside die, then
    # the inside punch to leave a bottom, side reveals and flat licence land.
    wires=[]
    for x,w,b,r in [(2799,296,238,46),(2805,309,232,49),(2849,365,224,74),(2866,382,223,79)]:
        a=w+extra
        p=[(-a-5,444),(-a+4,381),(-a+45,b-extra),(a-45,b-extra),(a-4,381),(a+5,444)]
        wires.append(outline([V(x-extra,y,z) for y,z in p],[0,19,r+extra,r+extra,19,0]))
    return Part.makeLoft(wires,True,True)

def shell():
    q=cutoff(sweep(face,1.8,6.5),2600,190,2630,400)
    # Thin lips at the return ends, clear of the rear quarter.
    for k in (-1,1):
        q=q.cut(box(2520,675 if k>0 else -834,202,236,159,195))
    pocket=draw(2).cut(draw(0))
    silhouette=profile([V(x,-450,z) for x,z in [(2700,180),(2848,180),(2850.6,211.5),(2857.6,270),
                (2858.6,348),(2853.6,389),(2846,425),(2700,425)]],0,900*Y)
    q=q.cut(draw(0)).fuse(pocket.common(silhouette))
    # Assume plate mounting slots on 7 x 4.75 inch centres.
    for k in [-1,1]:
        for z in (258,378.65):q=q.cut(rounded(2792,k*88.9-9,z-4,14,18,8,3.9,X))
        for y in (330,645):q=q.cut(cyl(2836,k*y,384,3.7,12))
        for z in (261,337):
            q=q.cut(cyl(2840,k*guard_y,z,5.2,32,X))
        bridge=strip([V(x,k*509-20,z) for x,z in [(2832,389.5),(2812,389.5),(2790,366),
                           (2790,235),(2813,211.5),(2837,211.5)]],40*Y,2,6)
        for z in (258,342):
            boss=cyl(2789.5,k*509,z,10.5,5,X)
            bridge=bridge.fuse(boss).cut(cyl(2786,k*509,z,5.25,14,X))
        q=q.fuse(bridge)
    q=q.cut(cyl(2842,plug_y,337,12,28,X))
    return q.removeSplitter()

def pad():
    # Retain the previously reviewed perimeter and lens clearance. Recess
    # the lower centre of the rubber to match the drawn plate opening.
    s=read_doc(here.parent/'rear/RearPad.FCStd')['B06']
    cut=profile([V(2770,y,z) for y,z in [(-420,378),(-384,426),(384,426),(420,378)]],
                [0,12,12,0],120*X)
    q=s.cut(cut)
    # Shallow lamp seats under the overhang.
    for y in [-215,215]:
        q=q.cut(slab(22,74,6,425,9,2847,y))
    return q.removeSplitter()

def guard():
    def section(x,w,h,z,r):
        return outline([V(x,guard_y+u*w/2,z+v*h/2) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]],r)
    s=Part.makeLoft([section(2846,106,161,301,9),section(2927,88,150,298,10),
                     section(2955,78,119,293,11)],True,True)
    s=s.makeFillet(7.5,[e for e in s.Edges if e.BoundBox.XMin>2954.99])
    # Seat the hollow moulding on the profiled outer face.
    tool=profile([V(x,590,z) for x,z in [(2770,202),(2851.4,202),(2859.2,270),(2860.2,348),
                             (2854.9,392),(2770,392)]],0,172*Y)
    s=s.cut(tool).cut(rounded(2840,guard_y-34,233,78,68,131,10,X))
    for z in (261,337):
        boss=cyl(2878,guard_y,z,11,44,X)
        pin=cyl(2834,guard_y,z,4,47,X).cut(cyl(2833,guard_y,z,1.65,10,X))
        s=s.fuse(boss.fuse(pin))
    return s.removeSplitter()

def stopper():
    p=[(0,1.8),(9,1.8),(10,1),(10,-11),(11,-11),(11.8,-9),(11.4,-6),(11.4,.2),
       (15,.2),(15,3.5),(12,5),(0,5)]
    return moved(spun(lathe(p,[0,.3,.3,0,0,.4,.3,0,.35,.7,.7,0]),Y,90),V(2860,plug_y,337))

def valance():
    p=[(2785,202),(2810,202),(2811,184),(2803,147),(2784,106),(2757,80),(2742,80),(2742,87)]
    s=cutoff(sweep(p,1.1,5,650,2620,2540),2558,55,2604,216)
    s=s.cut(cyl(2700,-585,99,57,146,X)).cut(box(2700,-642,45,146,114,54))
    for k in (-1,1):
        for y in (181,384,618):s=s.cut(slab(8,19,3.9,199,6,2796,k*y))
        for x in (2623,2653):s=s.cut(rounded(x-9,k*835-26,172,18,52,9,4,Y))
    return s.removeSplitter()
if __name__=='__main__':
    for key,fn in [('B05',shell),('B06',pad),('B07R',guard),('B08',stopper),('B10',valance)]:
        if len(sys.argv)>1 and key not in sys.argv[1:]:continue
        s=fn();save(key,s)
        if key=='B07R':save('B07L',s.mirror(O,Y))
