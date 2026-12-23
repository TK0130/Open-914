"""Late bare door study. Rework the handle pocket, lower hem, service web and waist."""
from blanks import *
def door():
    s=originals('exterior')
    a=s['E03R'];b=s['E04R']
    # Replace the square-walled paddle inset with a drafted bowl and pressed lock seat.
    a=a.cut(box(923,808,475,194,25,96)).fuse(box(923,825,475,194,1,96)).removeSplitter()
    def pocket(i):
        p=loft([(174,79,24,0,1019,523),(165,70,21,2,1019,523),(152,57,17,10,1019,523),(143,48,14,12,1019,523)])
        return moved(spun(p,X,90),Y*(826-i))
    a=a.fuse(pocket(1)).cut(pocket(0))
    for x,z,r in [(959,531,3.5),(1047,531,3.5),(1079,511,10)]:
        a=a.cut(cyl(x,806,z,r,27,Y))
        a=a.fuse(lip_y(r+5,r,2.8,x,813,z,-1))
    for x in (199,594,1040):
        a=a.cut(slab(28,6,2.9,164,7,x,818))
    a=a.fuse(strip([V(116,y,z) for y,z in [(822,166.5),(811.5,166.5),(811.5,169.5),(821,169.5)]],1007*X,1,1.45))
    # Stopped diagonal stiffening rib under the top openings, then the narrow waist ridge.
    for x,z,length,ang,r in [(642,378,737,5.1,7.2),(621,563,902,0,6.6)]:
        def rib(i):
            q=loft([(length,r*2,r-.2,0),(length-6,r*2-6,r-3.2,3.4),(length-9,r*2-9,r-4.7,4.7)])
            return moved(spun(spun(q,Z,ang),X,90),V(x,687-i,z))
        b=b.fuse(rib(0)).cut(rib(1))
    # Flanged lock pocket on the rear edge, with the fastener triangle.
    q=slab(74,87,20,0,2.2).cut(slab(48,61,10,-1,5))
    b=b.fuse(moved(spun(q,V(1,1,1),120),V(1126.8,732,390.5)))
    for y,z in [(702,411),(762,411),(731,354)]:
        b=b.cut(cyl(1123,y,z,3.4,11,X)).cut(Part.makeCone(6.1,3.4,2.7,V(1130,y,z),-X))
    for z in [246,496]:
        for y,dz in [(751.5,0),(703.5,-21),(703.5,21)]:
            q=moved(spun(lathe([(5,0),(10,0),(10,2.4),(8,3.6),(5,3.6)],[0,0,.6,.7,0]),Y,90),V(110,y,z+dz))
            b=b.fuse(q)
    hands('Door',[('E03',a,220*Y,steel),('E04',b,O,alloy)],{'projection_mm':1031,'nominal_gap_mm':4,
          'evidence':'Five openings and diagonal web based on stripped panel. Latch pattern and hole sizes estimated.'})
if __name__=='__main__':door()
