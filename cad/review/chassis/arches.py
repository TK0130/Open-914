"""Rear inner wings and closeouts. Rolled bead and mounting lip profiles."""
from pans import *
cx,cz=1940,160
yi,yo=722,806
def sector(r,center_z=cz):
    cz=center_z
    # Revolve the folded section with two rounded circumferential beads.
    p=[(yi+1.2,0),(yi+12,0),(yi+17,4.5),(yi+26,4.5),(yi+31,0),
       (yo-31,0),(yo-26,4.5),(yo-17,4.5),(yo-12,0),(yo-.6,0),(yo-.6,16),(yo-7,16)]
    strip1=strip([V(r+.6+h,y,0) for y,h in p],Z,1.2,3.2)
    section=min(strip1.Faces,key=lambda f:f.CenterOfMass.z)
    q=moved(section.revolve(O,-Y,180),V(cx,0,cz))
    for deg in [9,22,35,48,61,74,87,100,113,126,139,152,165,176]:
        a=math.radians(deg)
        q=q.cut(cyl(cx+(r+8)*cos(a),yo-5,cz+(r+8)*sin(a),2.45,9,Y))
    return q
def cheek(center_z=cz):
    cz=center_z
    p=[(1320,321),(1438,321),(1524,cz),(2458,cz),(2507,352),(2471,519),
       (2252,586),(1850,586),(1700,610),(1320,610)]
    q=profile([V(x,z,-1.2) for x,z in p],[3,21,15,9,43,22,28,39,17,3],1.2*Z)
    q=q.cut(cyl(cx,cz,-4,372,11))
    q=emboss(q,[(1359,509,13,6,6,94,0),(1561,383,11,6,5,116,0),(2344,309,11,6,5,158,0),
                (2444,342,12,6,5,110,5),(1720,539,10,5,5,98,65)],1.2)
    for x,z,r in [(1406,389,37),(1457,528,19),(1526,523,23),(1596,496,16),
                  (2282,437,21),(2382,358,26),(2398,486,11)]:
        q=q.cut(cyl(x,z,-4,r,11))
        if r>19:
            reinf=lathe([(r,0),(r+7,0),(r+7,1.1),(r+4,1.1),(r+2,3.6),(r,3.6)],[0,0,.4,.45,.55,0])
            q=q.fuse(moved(reinf,V(x,z,0)))
    q=moved(spun(q,X,90),yi*Y)
    # Fore and aft horizontal ties with punched mounting lands.
    for x,y,n,z in [(1381,634,495,574),(2000,688,236,567)]:
        flange=strip([V(x,b,h) for b,h in [(y,z-9),(y,z),(yi+.6,z),(yi+.6,z-10)]],n*X,1.2,2.4)
        q=q.fuse(flange)
        for pos in range(x+26,x+n-12,79):q=q.cut(cyl(pos,(yi+y)/2,z-4,2.5,8))
    end=strip([V(x,y,329) for x,y in [(1332,yi+.6),(1320,yi+.6),(1320,758)]],274*Z,1.2,3)
    return q.fuse(end).removeSplitter()
def ledge():
    q=strip([V(x,yi,z) for x,z in [(1700,610.6),(1320.6,610.6),(1320.6,631.4),(1700,631.4)]],36*Y,1.2,4)
    for x in [1393,1500,1607]:
        q=q.cut(slab(68,21,10,624,16,x,740))
        q=q.cut(cyl(x,740,608,3.2,8))
    return q
if __name__=='__main__':
    raw=[('U14',sector(372),130*Y,alloy),('U15',cheek(),O,steel),('U16',ledge(),78*Z,zinc)]
    for k,hand in [(1,'R'),(-1,'L')]:
        export('Wheelhouse'+hand,[(name+hand,q if k>0 else q.mirror(O,Y),d*k if name=='U14' else d,c) for name,q,d,c in raw],
               {'envelope_radius_mm':372,'arch_center_xz_mm':[1940,160],'lip_drill_count':14,
                'inner_face_Y_mm':yi*k,'outer_lip_Y_mm':yo*k,'note':'Wheel clearance is unverified'})

