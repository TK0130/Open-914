"""C08, C09, B12. Local XY is the sill face, Y up, Z out."""
from forms import *
def receiver():
    tube=slab(30,30,4,-13,74).cut(slab(24,24,2,-15,80))
    wedge=prism([(-22,y,z) for y,z in [(-24,46.48),(22,62.58),(22,69),(-24,69)]],44*X)
    tube=tube.cut(wedge)
    tube=edge_round(tube,.32,lambda e:e.BoundBox.ZMin>48)
    # Check a separate virtual 7/8 inch gauge through the full tube.
    clear(tube,slab(22.225,22.225,.5,-15,80),'bar gauge')
    return tube
def plate():
    # Pressed frustum, eased at both tangent breaks. The neck is above mid-height.
    p=strip([V(-58,y,z) for y,z in [(-81,-12),(-80,.8),(62,.8),(63,-12)]],116*X,1.6,4)
    def die(w,h,u,start,end,r):
        # Four planar faces, constant roll on each sloping seam.
        front=prism([(a,-100,z) for a,z in [(-w/2,start),(w/2,start),(u/2,end),(-u/2,end)]],200*Y)
        side=prism([(-100,a,z) for a,z in [(-9-h/2,start),(-9+h/2,start),(u/2,end),(-u/2,end)]],200*X)
        return edge_round(front.common(side),r,lambda e:e.BoundBox.ZLength>20)
    p=p.fuse(die(94,133,42,1.6,30,6)).cut(die(92.6,131.8,40.6,0,28.4,4.4))
    p=p.removeSplitter()
    for level,rr in [(30,4),(28.4,2.4),(1.6,4),(0,5.6)]:
        edges=[e for e in p.Edges if abs(e.CenterOfMass.z-level)<.0001 and e.BoundBox.ZLength<.0001 and abs(e.CenterOfMass.x)<49 and -77<e.CenterOfMass.y<59]
        if edges:p=p.makeFillet(rr,edges)
    return p.cut(slab(31.2,31.2,4,24,12))
def cap():
    # Overhanging open lower skirt and three internal locating ribs. Hollow socket engages C08.
    def cover(inset):
        def ring(z,w,h,r,yy):
            return outline([V(a,b,z) for a,b in [(-w/2,-27),(w/2,-27),(w/2,h),( -w/2,h)]],[1,1,r,r])
        return Part.makeLoft([ring(z,w-2*inset,h-inset,r-inset,0) for z,w,h,r in
                  [(62-inset,54,23,12),(64-inset,50,21,11),(69-inset,44,18,9),(72-inset,42,17,8)]],True,False)
    shell=cover(0).cut(cover(1.8))
    shell=shell.fuse(slab(54,50,11,61.7,1.6,0,-2).cut(slab(48,47,9,60,6,0,-4)))
    # Trim the thin connecting membrane and roll the open edge.
    shell=shell.fuse(cyl(-18,-26,69.5,1.45,36,X))
    neck=loft([(22.6,22.6,2.6,42),(23.55,23.55,2.9,46),(23.55,23.55,2.9,70.8)])
    neck=neck.cut(slab(19.6,19.6,1.65,40,32))
    shell=shell.fuse(neck)
    for k in [-1,1]:
        shell=shell.fuse(prism([(k*x,-1.3,z) for x,z in [(11.5,61),(14,61),(19,67),(19,71),(11.5,71)]],2.6*Y))
    shell=shell.fuse(prism([(-1,y,z) for y,z in [(-11.5,61),(-13,61),(-22,69),(-22,71),(-11.5,71)]],2*X))
    return shell
if __name__=='__main__':
    tube=receiver();pad=plate();plug=cap()
    export('Jack',[('C09R',pad,O,steel),('C08R',tube,Z*55,alloy),('B12R',plug,Z*95,rubber)],
           {'tube_blank':73,'sill_recess':13,'plate_depth':30,'exposed_at_top':30,
            'bar_gauge_across_flats':22.225,'plate_cutout':31.2,'nominal_tube_outer':30})
