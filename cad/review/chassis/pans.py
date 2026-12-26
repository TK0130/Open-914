"""Cabin pans. X aft, Y to vehicle right, Z up. Local front and rear cut boundaries follow R09."""
from forms import *
length=80+math.sqrt(1760**2-1228**2)
def punch(rad,dz,draft,span=0):
    # A round-ended rib is one section, two spun ends and a straight run.
    points=[(0,-3),(rad,-3),(rad,0),(rad-draft,dz),(0,dz)]
    rr=[0,0,min(2,draft*.4),min(3,draft*.55),0]
    if not span:return lathe(points,rr)
    path=outline([V(x,0,z) for x,z in points],rr)
    end=Part.Face(path).revolve(O,Z,180)
    path=outline([V(x,-span/2,z) for x,z in [(rad,-3),(rad,0),(rad-draft,dz),(-rad+draft,dz),(-rad,0),(-rad,-3)]],
                 [0,rr[2],rr[3],rr[3],rr[2],0])
    bar=Part.Face(path).extrude(Y*span)
    return bar.fuse(moved(end,span/2*Y)).fuse(moved(spun(end,Z,180),-span/2*Y)).removeSplitter()
def emboss(s,features,t=1):
    punches=[];dies=[]
    # Normal offset along draft, keeping equal rise on the return surface.
    for x,y,r,h,d,l,angle in features:
        for hand,out in [(0,punches),(1,dies)]:
            delta=t*(math.hypot(h,d)-d)/h
            a=punch(r-hand*delta,h,d,l)
            if angle:a=spun(a,Z,angle)
            a=moved(a,V(x,y,-t*hand))
            if not hand:a=a.common(box(x-l-r-1,y-l-r-1,0,2*(l+r+1),2*(l+r+1),h+2))
            out.append(a)
    return s.multiFuse(punches).cut(dies).removeSplitter()
def floor(front,seat_shift=None,wall=None):
    x0,x1=(-232,550) if front else (550,length)
    if seat_shift is not None:
        x0,x1=(-232,550+seat_shift) if front else (550+seat_shift,wall)
    # Raised outer ledges and turned perimeter, one continuous transverse profile.
    edge=[(490,0),(503,6),(584,6),(606,21),(614,21)]
    shape=strip([V(x0,y,z-.5) for y,z in [(-a,b) for a,b in edge[::-1]]+edge],X*(x1-x0),1,4)
    f=[]
    for k in [-1,1]:
        if front:
            shape=shape.cut(cyl(x0,614*k,-5,193,32))
            if k==-1:
                # Pedal board step and pair of mounting points.
                step=profile([V(x,y,-3) for x,y in [(-240,-217),(-176,-217),(-176,-106),(-240,-106)]],10,10*Z)
                shape=shape.cut(step)
                for y in [-194,-127]:shape=shape.cut(cyl(-151,y,-3,3.7,8))
            f.extend([(75,k*300,15,6.5,6,314,0),(245,k*300,15,6.5,6,314,0),
                      (489,k*275,12,5,5,287,0),(444,k*470,11,5,5,98,90),
                      (-55,k*431,42,6,6,0,0),(433,k*278,28,5,5,0,0),
                      (440,k*538,26,5,5,0,0),(-108,k*318,10,4,4,114,0)])
        else:
            f.extend([(654,292*k,14,7,6,293,0),(734,293*k,21,8,7,300,0),
                      (855,197*k,13,6,5,58,0),(855,396*k,13,6,5,84,0),
                      (1083,298*k,15,7,6,283,0),(1202,337*k,14,6,6,196,0)])
            # Ends of the stamped channel spread apart to accept the back wall.
            f.append((1231,k*209,16,7,7,95,90))
        if seat_shift is not None:
            # The pressed lands are kept off the transverse beam feet,
            # four hinge saddles and outboard returns.
            f=[a for a in f if a[1]*k<0 or a[0]<300]
            if front:
                f.extend([(489+seat_shift,k*275,12,5,5,287,0),
                          (440+seat_shift,k*538,26,5,5,0,0)])
            else:
                f.extend([(654+seat_shift,292*k,14,7,6,293,0),
                          (734+seat_shift,293*k,21,8,7,300,0),
                          (855+seat_shift,179*k,13,6,5,42,0),
                          (855+seat_shift,413*k,13,6,5,50,0),
                          (wall-90,298*k,15,7,6,283,0),
                          (wall-44,337*k,14,6,6,196,0)])
        f.append(((x1+x0)/2,k*63,12,8,6,x1-x0-38,90))
    centers=([-178,-31,135,308,509] if front else [593,747,905,1064,1220])
    if seat_shift is not None:
        centers=[-178,-31,135,308] if front else [x+seat_shift for x in (593,747,905,1064)]
    for x in centers:
        f.append((x,0,18,5,7,48,0))
    # Outer pair of front pads sit on the higher sill ledge, replace separately.
    raised=[a for a in f if abs(a[1])>500]
    shape=emboss(shape,[a for a in f if a not in raised])
    if raised:
        shape=moved(emboss(moved(shape,-6*Z),raised),6*Z)
    cx,cy=((-16,285) if front else (838,281))
    if seat_shift is not None and not front:cx+=seat_shift
    for k in [-1,1]:
        # Drawn annular lip around the open service cut. Both faces retain a rolled transition.
        rim=lathe([(51,6),(61,6),(67,0),(69,0),(69,-1),(66.586,-1),(60.586,5),(51,5)],
                  [0,3,2,0,0,3,2,0])
        shape=shape.cut(cyl(cx,cy*k,-5,68,16)).fuse(moved(rim,V(cx,cy*k,0)))
    return shape
if __name__=='__main__':
    panels=[]
    for front in [True,False]:
        s=floor(front)
        verify(s,'pan')
        print('panel complete',front,flush=True)
        panels.append(('C01' if front else 'C02',s,(-95 if front else 95)*X,steel if front else alloy))
    export('Pans',panels,{'front_cut_mm':-232,'join_mm':550,'rear_cut_mm':length,'overall_width_mm':1228,
                          'drain_diameter_mm':102,'source_front':'91450193923','source_rear':'91450193924'})
