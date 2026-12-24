"""Engine access cover. All coordinates are in the closed body frame, mm."""
from tailparts import *

def bonnet():
    # Folded forward skin. The top falls from the glass to the grille.
    path=[(1396,636),(1385.6,636),(1385.6,657.5),(1467,656.7),
          (1624,652.2),(1687,649.6),(1689,647.5),(end-.6,647.5),
          (end-.6,633),(end-9,633)]
    lid=strip([V(x,-577,z) for x,z in path],1154*Y,1,2.4)
    # Unequal bays estimated from a stripped cover, mirrored about Y=0.
    windows=[]
    for a,b in [(-157,157),(185,413),(-413,-185),(457,552),(-552,-457)]:
        w=b-a;mid=(a+b)/2
        lip=slab(197,w,13,638,9.4,1799,mid)
        lid=lid.fuse(lip)
        windows.append(slab(195,w-2,12,636,17,1799,mid))
    lid=lid.cut(Part.makeCompound(windows))
    # Edge folds and the narrow side shelves for tray tabs and screen studs.
    for k in (-1,1):
        flange=profile([V(x,k*576,z) for x,z in [(1387,636),(1387,657.1),(1467,656.4),
                    (1624,651.9),(1686,649.2),(1690,647.2),(1912,647.2),(1912,633.5),(1688,633.5)]],
                    0,k*Y)
        lid=lid.fuse(flange)
        ret=strip([V(1656,k*y,z) for y,z in [(576.5,646),(576.5,632.5),(555,632.5)]],248*X,1,2)
        lid=lid.fuse(ret)
        for x in (1690.5,1828.5):
            lid=lid.cut(cyl(x,564*k,630,3.1,6))
        for x in [edge+22,end-26]:
            boss=lathe([(2.6,642),(4,642),(6,645),(6,647.4),(2.6,647.4)],[0,.5,.6,0,0])
            lid=lid.fuse(moved(boss,V(x,k*562,0))).cut(cyl(x,k*562,645,2.6,6))
        # Deep U rails coincide with the existing hinge slots and the two
        # wide webs. Small drain holes continue down both rails.
        rail=strip([V(1395,k*y,z) for y,z in [(414,647.4),(414,631.6),(456,631.6),(456,647.4)]],485*X,1.2,2)
        for x in [1420,1467]:rail=rail.cut(cyl(x,k*435,629,4.5,6))
        for x in [1530,1611,1740,1830]:
            rail=rail.cut(slab(52,20,9.8,629,6,x,435*k))
        for x in (1410,1472):
            rail=rail.fuse(box(x,k*435-21,646.7,11,42,9.5 if x==1410 else 9.35))
        lid=lid.fuse(rail)
    # The ventilated inner pressing lies below the unbroken painted skin.
    under=strip([V(x,-575,z) for x,z in [(1510,654.1),(1510,642.8),(1522,639.8),
             (1656,639.8),(1678,646),(1678,649.2)]],1150*Y,1,2)
    for k in (-1,1):under=under.cut(box(1507,k*435-20.8,626,179,41.6,39))
    vents=[]
    for k in (-1,1):
        for y0 in [31,65,99,133,167,201,235,269,303,337,371,478,499,520,541,562]:
            y=k*y0
            vents.append(slab(93,7.5,3.7,636,10,1586,y))
            # Drawn lip along the downstream side of each punched louvre.
            blade=profile([V(x,y+2.5*k,z) for x,z in [(1538,639.7),(1548,635.8),(1624,635.8),
                          (1634,639.7),(1632,640.1),(1623,636.9),(1549,636.9),(1540,640.1)]],
                          0,k*Y*3.7)
            under=under.fuse(blade)
    under=under.cut(Part.makeCompound(vents))
    lid=lid.fuse(under)
    # Centre support and end guides for the crossed torsion bars.
    guide=strip([V(x,-9,z) for x,z in [(1389,656.8),(1389,645),(1416,612),
                                     (1438,612),(1482,645),(1482,656.1)]],18*Y,1.2,3)
    centre=slab(20,14,2,612,19,1427)
    for z in (617.5,624.5):centre=centre.cut(cyl(1427,-10,z,3.3,20,Y))
    lid=lid.fuse(guide.fuse(centre))
    for k in [-1,1]:
        for x in (1396,1459):
            ear=profile([V(x-1,k*y,z) for y,z in [(392,618),(396,611),(410.8,611),(410.8,655),(392,655)]],
                        0,2*X)
            for z in (617.5,624.5):ear=ear.cut(cyl(x-3,406.4*k,z,3.35,6,X))
            lid=lid.fuse(ear.fuse(box(x-1,392 if k>0 else -410,654,2,18,3 if x<1410 else 2.6)))
    lid=lid.cut(cyl(1903,0,643,3.3,10))
    lid=lid.cut(slab(8,12,2,636,11,1896,0))
    lid=lid.cut(box(1890,-5,628,19,10,10))
    return lid.removeSplitter()

def catch():
    # Flat hook with a dogleg and a radiused throat below the rear lip.
    q=profile([V(x,-3,z) for x,z in [(1892,646.9),(1911,646.9),(1911,642),
           (1905,641),(1905,618),(1897,614),(1893,616),(1893,622),(1898,622),
           (1898,640),(1892,641)]],[1,1,1,1,2,2,1,1,1,1,1],6*Y)
    return q.fuse(cyl(1903,0,645,2.7,2.95))

if __name__=='__main__':
    for h,k in [('L',-1),('R',1)]:save('Spring'+h,spring(k))
    save('LidHook',catch())
    save('B13',bonnet())
