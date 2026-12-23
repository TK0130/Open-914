"""Bumper reverse faces, guard mountings, rubber lips and standard metal valances."""
from blanks import *
def bumper(back,parts):
    base,z,h,g=(2740,209,182,667) if back else (-1215,171,166,390)
    k=1 if back else -1
    d=119 if back else 116
    def fit(q):return moved(q if back else q.mirror(O,X),base*X)
    def blank(key):
        q=moved(parts[key],-base*X)
        return q if back else q.mirror(O,X)
    face,top,guard,apron=('B05','B06','B07','B10') if back else ('B01','B02','B03','B09')
    skin=blank(face);pad=blank(top);block=blank(guard+'R');val=blank(apron)
    for y in ([-615,615] if back else [-720,-358,358,720]):
        # Pressed attachment bridges visible from inside a dismounted bumper.
        q=strip([V(x,y-19,z+b) for x,b in [(d-20,1.8),(d-56,1.8),(d-71,20),(d-71,h-20),
                (d-56,h-1.8),(d-20,h-1.8)]],38*Y,2,5)
        for v in [-42,42]:
            q=q.fuse(cyl(d-70,y,z+h/2+v,10.5,6,X)).cut(cyl(d-74,y,z+h/2+v,5.25,14,X))
        skin=skin.fuse(q)
    for sign in [-1,1]:
        for pos in ([330,645] if back else [113,330,645]):
            # Molded-in sockets and blind bores on the rubber cap.
            xx=d-23;yy=pos*sign
            pad=pad.cut(cyl(xx,yy,z+h-1,2.85,21))
            pad=pad.cut(cyl(xx,yy,z+h-1,5.1,4))
        for pos in ([430,563] if back else [218,462,589]):
            pad=pad.cut(slab(43,97,12,z+h-2,23,d-52,pos*sign))
        for v in [-38,38]:
            y=sign*g
            ring=lathe([(5,0),(14,0),(14,1.65),(11,3),(5,3)],[0,0,.5,1,0])
            skin=skin.fuse(moved(spun(ring,Y,-90),V(d-1.8,y,z+h/2+v)))
        # Rolled lower edge and side-panel fixing slots on the aprons.
        for u in [87,129]:
            val=val.cut(punch_xz(17,8,3.9,-u,sign*835+9,z-26,18))
    for v in [-38,38]:
        q=moved(spun(lathe([(0,-23),(2.8,-23),(4,-21.8),(4,18),(0,18)]),Y,90),V(d,g,z+h/2+v))
        block=block.fuse(q)
    for y in [-1,1]:
        block=block.fuse(box(d+11,g+y*24-2,z+33,37,4,h-61))
    b=z-5-(139 if back else 138)
    for x0,x1 in ([(-694,-651),(-518,693)] if back else [(-695,695)]):
        val=val.fuse(strip([V(x,x0,v) for x,v in [(55,b+.5),(42,b+.5),(42,b+7),(47,b+7)]],(x1-x0)*Y,1,2))
    if back:
        # Draw a return around the single exhaust relief.
        c=V(0,-585,b+17)
        section=outline([V(x,-585+r,b+17) for x,r in [(53,57),(66,57),(66,61),(65,61),(65,58),(53,58)]],[0,2,0,0,1,0])
        val=val.fuse(Part.Face(section).revolve(c,X,180))
    else:
        for y in [-381,381]:
            r=lathe([(20,0),(23,0),(23,1),(21,1),(21,5),(20,5)],[0,0,.4,.5,.35,0])
            val=val.fuse(moved(spun(r,Y,-90),V(75,y,b+41)))
    out=[(face,fit(skin),O,alloy),(top,fit(pad),100*Z,rubber),(apron,fit(val),-90*Z,dark)]
    for sign,hand in [(1,'R'),(-1,'L')]:
        out.append((guard+hand,fit(block if sign==1 else block.mirror(O,Y)),97*k*X,rubber))
    if back:
        q=lathe([(0,4),(13,4),(15,3.4),(15,-12),(16,-12),(18.7,-10),(18,-7),(18,0),(23,0),(23,4),(20,6),(0,6)],
                [0,.4,.5,.4,.4,.65,.4,.6,1.3,1.4,1.5,0])
        out.append(('B08',fit(moved(spun(q,Y,90),V(d,467,z+87))),124*X,rubber))
    else:
        # Eight open slats with a central support and two pairs of fastening holes.
        q=profile([V(d-12,y,v) for y,v in [(451,189),(681,189),(681,319),(451,319)]],9,12*X)
        q=q.cut(profile([V(d-14,y,v) for y,v in [(458,195),(674,195),(674,313),(458,313)]],6,20*X))
        for i in range(7):
            v=209+i*15
            q=q.fuse(profile([V(x,456,z0) for x,z0 in [(d-11,v-3),(d,v),(d,v+2.5),(d-11,v-.5)]],.8,220*Y))
        q=q.fuse(box(d-12,564,193,6,4,123))
        for y in [466,666]:
            for v in [192,316]:q=q.cut(cyl(d-15,y,v,1.75,20,X))
        for hand in ['L','R']:out.append(('B04'+hand,fit(q if hand=='R' else q.mirror(O,Y)),-65*X,zinc))
    export('BackBumper' if back else 'Bumper',out,{'guard_stud_span_mm':76,'guard_axes_Y':g,'stud_threads':'Plain shank only'})
if __name__=='__main__':
    parts=originals('trim')
    for back in [False,True]:bumper(back,parts)
