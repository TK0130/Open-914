"""Front wheelhouses, upper strut seats and headlamp pockets. R09 body reference frame."""
from pans import *
cx,cy=-455,543
def seat():
    # Paired shoulders on an oblong cup. Narrower longitudinal adjustment at the single fastener.
    def tool(i):
        base=[(216,180,65,476),(209,174,65,478),(201,167,62,484),
              (186,156,57,528),(179,151,55,545),(173,148,53,552),(165,143,52,555),(157,139,51,556)]
        return loft([(w-4*i,h-4*i,r-2*i,z-2.2*i,cx,cy) for w,h,r,z in base])
    s=tool(0).cut(tool(1))
    for x,y in [(-55,0),(50,-25),(50,25)]:
        s=s.cut(slab(15,29,7.48,546,22,x+cx,y+cy))
    # Oblong top aperture and drawn return. No mount plate or fastener represented.
    ring=slab(78,84,37,556,2.25,cx,cy)
    ring=edge_round(ring,1,lambda e:e.BoundBox.ZMin>558.249)
    return s.fuse(ring).cut(slab(72,78,34.5,545,22,cx,cy))
def house():
    # Rounded, piecewise-tangent wheel envelope, flat land for the upper seat.
    arcpts=[(-942,91),(-923,270),(-766,439),(-630,475.4),(-324,475.4),(-175,401),(-91,178)]
    roof=strip([V(x,447,z) for x,z in arcpts],192*Y,1.2,108)
    roof=roof.cut(slab(197,159,61,455,65,cx,cy))
    # Generate both side trims against the same convex crown. The inner drops to the luggage floor.
    top=[(-942,91),(-923,270),(-766,439),(-630,475.4),(-324,475.4),(-175,401),(-91,178)]
    inner=top+[(-91,62),(-230,62),(-311,157.4),(-545,157.4),(-650,45.4),(-942,45.4)]
    panel=profile([V(x,z,0) for x,z in inner],[0,108,108,108,108,108,0,5,6,9,11,10,5],1.2*Z)
    # Two interrupted draws beside the apron, clearance for cable and lamp harness.
    q=moved(emboss(moved(panel,-1.2*Z),[(-859,172,17,5,5,153,-7),(-791,268,13,5,5,132,-13),
               (-611,293,19,7,6,148,0),(-302,322,18,6,5,123,16),(-715,132,25,7,8,0,0)],1.2),1.2*Z)
    for x,z,r in [(-909,159,18),(-715,132,11),(-515,266,8),(-514,308,3.3),(-215,235,15)]:
        q=q.cut(cyl(x,z,-4,r,18))
    q=moved(spun(q,X,90),447.6*Y)
    shoulder=[(-91,561),(-230,585),(-441,574),(-736,502),(-942,397)]
    outer=profile([V(x,638.4,z) for x,z in top+shoulder],[0,108,108,108,108,108,0,3,22,36,45,4],1.2*Y)
    for x,z,r in [(-858,385,11),(-198,477,30),(-179,391,17),(-269,524,8)]:
        outer=outer.cut(cyl(x,635,z,r,10,Y))
    # Rolled mounting rail follows the outer top edge. Slots are only for visual fastener layout.
    ledge=strip([V(x,638.6,z-.6) for x,z in shoulder],17.8*Y,1.2,28)
    for x in [-912,-797,-683,-565,-445,-334,-219,-128]:
        ledge=ledge.cut(cyl(x,648,349,3.25,264))
    return roof.multiFuse([q,outer,ledge]).removeSplitter()
def pocket():
    # One bent floor and upstand with two harness apertures on the inboard wall.
    a=strip([V(-1178,y,z) for y,z in [(401,357),(388.6,357),(388.6,171.6),(632,171.6),(632,191)]],226*X,1.2,4)
    # Rising leading edge over the curved cross panel.
    a=a.cut(prism([(x,y,145) for x,y in [(-1190,363),(-1174,363),(-1104,648),(-1190,648)]],230*Z))
    for x in [-1112,-1014]:a=a.cut(cyl(x,384,219,27.5,12,Y))
    lift=json.loads((root/'cad/lighting-dimensions.json').read_text())['study']
    x,z=lift['crank_x'],lift['crank_z']
    a=a.cut(cyl(x,382,z,16,18,Y))
    for angle in [0,120,240]:
        slot=moved(spun(slab(7,14,3.45,-5,12,42),X,90),V(x,391,z))
        a=a.cut(spun(slot,Y,angle,V(x,0,z)))
    # Tapered rear wall, relief ring, top flange and lower return under the drain lip.
    back=strip([V(x,390,z) for x,z in [(-960,171.6),(-952.6,171.6),(-952.6,366),(-965,366)]],242*Y,1.2,3.4)
    for y,z,r in [(531,258,40),(418,294,11),(607,302,8)]:
        collar=lathe([(r,3.2),(r+2.6,3.2),(r+7,0),(r+6,-1.2),(r+2,2),(r,2)])
        collar=moved(spun(collar,Y,90),V(-952,y,z))
        back=back.fuse(collar).cut(cyl(-960,y,z,r,18,X))
    a=a.fuse(back)
    for y in [447,593]:a=a.cut(cyl(-1094,y,167,5,11))
    for x in [-1136,-991]:a=a.cut(cyl(x,396,349,2.8,15))
    for y in [421,598]:a=a.cut(cyl(-959,y,356,2.7,20))
    a=a.cut(slab(62,87,28,166,13,-1017,524))
    return a.removeSplitter()
if __name__=='__main__':
    h=verify(house(),'house');print('house',flush=True)
    q=verify(seat(),'seat');print('seat',flush=True)
    a=verify(pocket(),'pocket');print('pocket',flush=True)
    for k,hand in [(1,'R'),(-1,'L')]:
        def side(s):return s if k>0 else s.mirror(O,Y)
        export('Arch'+hand,[('F05'+hand,side(h),O,steel),('F06'+hand,side(q),135*Z,zinc),
                    ('F07'+hand,side(a),-125*X,alloy)],{'seat_center_xy_mm':[cx,cy*k],'seat_land_mm':476,
                    'inner_lamp_face_mm':388*k,'slot_centers_mm':[[-55,0],[50,-25],[50,25]]})

