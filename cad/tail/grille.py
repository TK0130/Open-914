"""Rear hatch screen, two quarter screens and seven separate chrome letters."""
from tailparts import *
def lattice(y0,count,span):
    mid=rect(215,span,4,648,cx,y0)
    openings=[]
    for i in range(-11,12):
        x=cx+i*8.45
        for j in range(count-i%2):
            y=y0+(j-(count-1-i%2)*.5)*21
            v=[V(x+a,y+b,648) for a,b in [(0,-9.4),(7.15,0),(0,9.4),(-7.15,0)]]
            openings.append(Part.makePolygon(v[::-1]+[v[-1]]))
    if count==53:
        for k in [-1,1]:
            for u in [edge+22,end-26]:
                hole=Part.Wire([Part.makeCircle(2.65,V(u,k*562,648))]);hole.reverse();openings.append(hole)
    print('Screen',len(openings),flush=True)
    return Part.Face([mid]+openings).extrude(1.5*Z)

def character(ch,i):
    # As viewed from the rear. The grille pitch constrains the mount centres.
    def pad(x0,x1,y0,y1,r=.7):
        return slab(y1-y0,x1-x0,r,649.5,3,cx+(y0+y1)*.5,(x0+x1)*.5)
    def bore(x0,x1,y0,y1,r):
        return slab(y1-y0,x1-x0,r,649,5,cx+(y0+y1)*.5,(x0+x1)*.5)
    a,b=0,0
    if ch in 'PR':
        q=pad(-24,24,-10,3.1,3.5).fuse(pad(-24,-19,-8,10))
        q=q.cut(bore(-19,19,-6.2,-.7,1.45))
        if ch=='R':
            q=q.fuse(profile([V(cx+y,x,649.5) for x,y in [(8,1),(15,1),(24,10),(17,10)]],.45,3*Z))
        b=-3.6
    elif ch in 'OC':
        q=pad(-24,24,-10,10,4.6).cut(bore(-19.3,19.3,-6.1,6.1,1.8))
        if ch=='C':
            q=q.cut(bore(18,26,-4.2,4.2,.4));b=5.45
    elif ch=='H':
        q=pad(-24,-19.1,-10,10).fuse(pad(19.1,24,-10,10)).fuse(pad(-22,22,-2,2))
    elif ch=='E':
        q=pad(-24,-19,-10,10)
        for y in [-8,0,8]:q=q.fuse(pad(-23,24,y-2,y+2))
    else:
        q=pad(-24,24,-10,2,3.7).cut(bore(-19.6,26,-6.1,-1.9,1.2))
        q=q.fuse(pad(-24,24,-2,10,3.7).cut(bore(-26,19.6,1.9,6.1,1.2)))
        a,b=-4,4
    q=q.removeSplitter()
    if ch =='O':q=q.makeFillet(.28,[e for e in q.Edges if e.BoundBox.ZMin>652.49])
    for y,delta in [(-21,a),(21,b)]:
        pin=cyl(cx+delta,y,639.5,1.05,10.3)
        q=q.fuse(pin)
    return moved(q,V(0,i*168,0))

if __name__=='__main__':
    for i,ch in enumerate('PORSCHE'):save('Letter'+ch,character(ch,i-3))
    save('B14',lattice(0,53,1138))
    for k,h in [(-1,'L'),(1,'R')]:save('B17'+h,lattice(k*635.5,4,99))
