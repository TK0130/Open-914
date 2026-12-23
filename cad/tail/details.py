"""Lid perimeter pieces, vent corners, rain deflector and hinge hardware."""
from tailparts import *
def fixed():
    # Follow the centre skin up to the glass, then fold the two long returns.
    path=[(1397,638),(1385.6,638),(1385.6,657.5),(1467,656.7),
          (1624,652.2),(1687,649.6),(1689,647.5),(end-.6,647.5),
          (end-.6,636),(end-9,636)]
    q=strip([V(x,582,z) for x,z in path],107*Y,1,2.4)
    for y in [582,688]:
        q=q.fuse(profile([V(x,y,z) for x,z in [(1387,638),(1387,657.1),(1467,656.4),
            (1624,651.9),(1686,649.2),(1690,647.2),(1912,647.2),(1912,636.5)]],0,Y))
    q=q.fuse(slab(198,85,10,638,9.35,1799,635.5))
    q=q.cut(slab(196,83,9,637,15,1799,635.5))
    for x,z in [(1430,657.15),(1578,653.55)]:
        q=q.fuse(cyl(x,675,z-8,7,7.5)).cut(cyl(x,675,z-10,3.5,15))
    return q.removeSplitter()
def drain_pan():
    group=source('Rain')
    # Align the four mounts with the shelves of the new lid. Preserve the
    # ribbed floor, outlet registers and separate barbed drain funnels.
    for k,q in group.items():
        q=moved(q,15*X)
        if k=='B19':
            x=1683
            cup=lathe([(3.2,551),(14,551),(24,570.7),(24,572),(21.8,572),(12.8,553),(3.2,553)],
                      [0,1,0,0,0,1,0])
            q=q.cut(cyl(x,0,567,22.45,9)).fuse(moved(cup,V(x,0,0)))
        save(k,q)
if __name__=='__main__':
    drain_pan()
    right=fixed()
    hinge=source('Hatch')['B21R']
    # Small journal drillings are tentative. Keep the slotted leaves.
    for y in (413.8,456.2):hinge=hinge.cut(cyl(1397,y,614,1,10))
    for hand in 'RL':
        save('B16'+hand,right if hand=='R' else right.mirror(O,Y))
        save('B21'+hand,hinge if hand=='R' else hinge.mirror(O,Y))
        save('B18'+hand,source('SideVent'+hand)['B18'+hand])
    lip=strip([V(x,-569,z) for x,z in [(1686,651.2),(1691,650.25),(1698,650.25),(1700,651.0)]],1138*Y,1.5,1.3)
    save('B15',lip)
