"""Door glass, retaining channels and uncompressed flexible profiles."""
from blanks import *
def fit(q):return moved(spun(q,X,16),V(0,749,640))
def side(q):
    def pane(points,r):
        p=profile([V(x,-2,z) for x,z in points],r,4*Y)
        p=edge_round(p,.85,lambda e:e.BoundBox.YLength<.001)
        return fit(p)
    tri=pane([(159,12),(489,12),(489,249)],[7,6,7])
    main=pane([(505,-90),(1096,-90),(1096,2),(1292,414),(705,414),(505,266)],[9,9,34,16,38,8])
    seal=profile([V(x,-6,z) for x,z in [(134,3),(495,3),(495,257),(485,250),(485,19),(156,19)]],
                 [2,8,2,1,8,4],12*Y).cut(box(150,-2,11,345,4,250))
    seal=seal.cut(cyl(159,0,7,2.6,330,X)).cut(cyl(492,0,17,1.9,226))
    for k in [-1,1]:
        seal=seal.fuse(cyl(163,5.9*k,16,1.2,320,X))
    cap=q['G13R']
    for k in [-1,1]:cap=cap.cut(fit(Part.makeCone(3.15,2,1.15,V(498,k*10,264),-k*Y)))
    cap=cap.cut(fit(box(503,-5,257,14,10,28)))
    hands('SideGlass',[('G10',tri,56*Y,'#90c6d0'),('G11',main,O,'#7eafc2'),('G12',fit(seal),-70*Y,rubber),
                       ('G13',cap,50*Z,dark)],{'pose':'Fully raised. Glass swept volume unchecked.','gauge_mm':4,'edge_radius':.85})
def channels(q):
    out=[]
    for i,x,d,top in [(14,495,1,257),(16,1105,-1,-4)]:
        a=q['G%dR'%i]
        # Adjuster access hole, pressed washer lip and two mounting slots on the lower straight.
        mid=x+9*d
        a=a.fuse(slab(17,20,4,253.5,1.5,mid,761).cut(slab(8,13,3,252,6,mid,759.5)))
        for z in [309,416]:
            a=a.cut(punch_xz(8,16,3.95,mid,797,z,52))
        # Radiused flexible return lips with recessed backs.
        pts=[(2,-7),(17,-7),(17,-4),(14,-2.18),(8,-3.5),(6,-3.5),(6,3.5),
             (8,3.5),(14,2.18),(17,4),(17,7),(2,7)]
        face=Part.Face(outline([V(x+d*u,v,-119) for u,v in pts],.64))
        liner=face.extrude((top+119)*Z).fuse(face.extrude(V(0,-274*math.tan(math.radians(16)),-274)))
        for k in [-1,1]:
            for u in (9,12.5):
                liner=liner.cut(cyl(x+d*u,7*k,-120,.56,top+122))
        out.extend([('G%d'%i,a,O,alloy),('G%d'%(i+1),fit(liner),-45*Y,rubber)])
    hands('Guides',out,{'liner':'Free shape, two grooves per edge','lean_deg':16})
def belt(q):
    rail=strip([V(121,y,z) for y,z in [(765,623),(765,639.4),(776,639.4),(776,642)]],1000*X,1.6,1.7)
    for x in range(151,1121,138):
        rail=rail.cut(cyl(x,761,629,2.1,11,Y)).cut(Part.makeCone(2.9,2.1,.8,V(x,764.2,629),Y))
    def blade(x,length,pts,r):return profile([V(x,y,z) for y,z in pts],r,length*X)
    a=blade(517,569,[(762,635),(763.6,635),(763.6,643),(761,645),(751,648),(750,647),(757,643),(759,640),
             (755,641),(754,640),(760,637),(760,631),(762,631)],[.34,.45,1.5,3,.4,.5,1,.55,.45,.35,1,.55,.4])
    a=a.cut(cyl(516,761.5,641.5,1.17,605,X))
    b=blade(517,596,[(730,621),(731,621),(731,634),(732,634),(732,625),(735,625),(735,634),
             (744,640),(745,642),(739,641),(737,641),(737,639),(732,637),(730,635)],.36)
    b=b.cut(cyl(512,733.5,633,.86,609,X))
    hands('Scrapers',[('G18',rail,O,alloy),('G19',a,50*Z,rubber),('G20',b,-40*Y,dark)],{'retainer_pitch_mm':138})
if __name__=='__main__':
    q=originals('glazing');side(q);channels(q);belt(q)
