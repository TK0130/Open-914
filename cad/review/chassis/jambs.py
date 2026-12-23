"""Hinge and striker pillars, scuttle reinforcement and wheelhouse closures."""
from pans import *
def front_post():
    q=strip([V(x,y,153) for x,y in [(80,770),(99.2,770),(99.2,615),(-77,615),(-77,747),(80,747)]],456*Z,1.6,5.2)
    # Two backing lands on the inside of the hinge face with stepped access bores.
    for z in [246,496]:
        plate=spun(slab(81,87,10,-4.6,3),V(1,1,1),120)
        q=q.fuse(moved(plate,V(100,727,z)))
        for y,dz in [(751.5,0),(703.5,-21),(703.5,21)]:
            q=q.cut(cyl(90,y,z+dz,4.25,16,X))
            q=q.cut(Part.makeCone(5.4,4.25,1.15,V(100,y,z+dz),-X))
        q=q.cut(moved(spun(slab(88,77,24,0,12),X,90),V(4,622,z)))
    q=q.cut(cyl(90,723,386,10,15,X))
    q=q.cut(cyl(5,739,378,29,15,Y))
    # Local flanged service port on the interior side.
    boss=spun(drawn(119,99,108,88,0,8,16),X,90)
    core=spun(drawn(117.4,97.4,106.4,86.4,0,8,14.4),X,90)
    q=q.fuse(moved(boss,V(0,614.2,372))).cut(moved(core,V(0,615.8,372)))
    return q.cut(cyl(-8,600,370,15,17,Y))
def shoulder():
    q=strip([V(x,618,z) for x,z in [(-82,597),(-82,609.8),(41,609.8),(55,615),(96,615)]],113*Y,1.6,3.5)
    q=q.cut(cyl(-17,670,601,21,25))
    for y in (635,714):q=q.cut(cyl(12,y,604,3.5,12))
    # Embossed rim around the large tie opening.
    ring=lathe([(19,0),(24.5,0),(28,3),(28,4.6),(24,1.6),(19,1.6)])
    return q.fuse(moved(ring,V(-17,670,609)))
def rear_post():
    # Downturned jamb flange on both sides of the lock pillar.
    q=strip([V(x,y,153) for x,y in [(1274,619),(1139.8,619),(1139.8,760.2),(1307,760.2),(1307,747)]],
            478*Z,1.6,6)
    # Recessed striker island with two fixing pairs, pending 1974 handedness checks.
    def pad(i):
        return moved(spun(drawn(76-i,115-i,61-i,96-i,1.6-i*1.6,10-i*1.6,13-i),V(1,1,1),120),V(1139,709,394))
    q=q.fuse(pad(0)).cut(pad(1))
    for y in [696,721]:
        for z in (369,417):q=q.cut(cyl(1131,y,z,4.5,30,X))
    for z in (265,510):
        q=q.cut(moved(spun(slab(73,65,25,0,8),X,90),V(1211,625,z)))
    q=q.cut(cyl(1236,747,451,23,25,Y))
    # Raised return on the outside and rounded belt-line cut.
    q=q.cut(cyl(1185,749,551,31,24,Y))
    q=q.cut(prism([(x,741,z) for x,z in [(1260,631),(1310,631),(1310,573)]],25*Y))
    return q
if __name__=='__main__':
    raw=[('U05',front_post(),O,steel),('U06',shoulder(),85*Z,zinc),('U11',rear_post(),O,dark)]
    for k,hand in [(1,'R'),(-1,'L')]:
        export('Posts'+hand,[(key+hand,q if k==1 else q.mirror(O,Y),delta,c) for key,q,delta,c in raw],
               {'striker_plane_mm':1139,'hinge_plane_mm':100,'opening_reference_mm':1039,'hinge_reference_mm':1503})

