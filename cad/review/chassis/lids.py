"""Crowned front and rear lids with formed inner grids and narrow folded hems."""
from blanks import *
def slab(w,h,r,z,d,x=0,y=0):
    pts=[]
    for i,(cx,cy) in enumerate([(w/2-r,h/2-r),(-w/2+r,h/2-r),(-w/2+r,-h/2+r),(w/2-r,-h/2+r)]):
        for j in range(9):
            a=(i+j/8)*pi/2
            pts.append((x+cx+r*cos(a),y+cy+r*sin(a),z))
    return prism(pts,Z*d)
def cyl(x,y,z,r,d):
    return prism([(x+r*cos(a*pi/16),y+r*sin(a*pi/16),z) for a in range(32)],Z*d)
x0=2740-sqrt(1588**2-1359**2)
def surface(front,z,t):
    x,w,c=(100,680,13) if front else (x0,701,17)
    p=V(x,0,638-z)
    a,b,d=p-w*Y,p+c*Z,p+w*Y
    e=Part.Face(Part.Wire([arc(a,b,d),line(d,d-t*Z),arc(d-t*Z,b-t*Z,a-t*Z),line(a-t*Z,a)]))
    return e.revolve(V(100,0,638-3550),-Y,29) if front else e.extrude((2740-x0)*X)
def mask(front,offset):
    if front:
        p=box(-1215+offset,-680+offset,320,1075-2*offset,1360-2*offset,420)
        for k in [-1,1]:
            p=p.cut(box(-1220,388-offset if k==1 else -700,300,258+offset,312+offset,470))
        return p
    # Thirty-two straight segments match the R06 trim boundary on the crowned panel.
    r=max(8,24-offset/2);x=x0+offset;y=-701+offset;l=2740-x0-2*offset;w=-2*y
    pts=[]
    for i,(xx,yy) in enumerate([(x+l-r,y+w-r),(x+r,y+w-r),(x+r,y+r),(x+l-r,y+r)]):
        for j in range(9):
            a=(i+j/8)*pi/2
            pts.append((xx+r*cos(a),yy+r*sin(a),330))
    return prism(pts,400*Z)
def grid(front,i):
    # Central opening, diagonal braces and triangular outer windows.
    p=mask(front,15+i)
    def hole(points,r):
        nonlocal p
        w=outline([V(x,y,310) for x,y in points],r)
        # Keep the contact faces planar where the punch crosses the doubly curved sheet.
        pts=[]
        for e in w.OrderedEdges:
            a=e.discretize(Number=9 if isinstance(e.Curve,Part.Circle) else 2)
            if pts and (pts[-1]-a[0]).Length>(pts[-1]-a[-1]).Length:a.reverse()
            pts.extend(a[:-1])
        p=p.cut(prism([tuple(v) for v in pts],440*Z))
    if front:
        a=1160+i;b=417-i
        hole([(-a,-151-i),(-a,151+i),(-b,386+i),(-b,-386-i)],54+i)
        hole([(-365-i,-399-i),(-365-i,399+i),(-196+i,470+i),(-196+i,-470-i)],31+i)
        for k in [1,-1]:
            def side(coords,r):hole([(x,k*y) for x,y in coords],r+i)
            side([(-1160-i,208-i),(-1160-i,341+i),(-947+i,341+i),(-947+i,279-i)],23)
            side([(-906-i,292-i),(-906-i,625+i),(-417+i,625+i),(-417+i,439-i)],36)
            side([(-365-i,452-i),(-365-i,625+i),(-196+i,625+i),(-196+i,523-i)],26)
    else:
        hole([(x0+68-i,-567-i),(x0+68-i,567+i),(2672+i,209+i),(2672+i,-209-i)],44+i)
        for k in [-1,1]:
            hole([(x0+140-i,k*(629+i)),(2675+i,k*(629+i)),(2675+i,k*(262-i))],32+i)
    return p
def build_lid(front):
    a=surface(front,0,1).common(mask(front,0))
    a=a.fuse(surface(front,1,2.25).common(mask(front,0)).cut(mask(front,10)))
    a=a.cut(surface(front,1,.99).common(mask(front,1.2)).cut(mask(front,11)))
    # Stamped hat webs follow both skin crowns and carry an open reverse.
    b=surface(front,1,15).common(grid(front,0)).cut(surface(front,.5,14.5).common(grid(front,1)))
    bx=-1184 if front else 2705
    pad=slab(53,130,9,310,449,bx)
    b=b.fuse(surface(front,15.5,3.5).common(pad))
    for k in [-1,1]:
        b=b.cut(cyl(bx,k*31,323,3.4,415))
        for x in ([-263,-216] if front else [x0+98,x0+144]):
            b=b.cut(slab(15,9,4.4,362,366,x,k*650))
        for y in ([107,303,474,585] if front else [166,496]):
            b=b.cut(cyl(-174 if front else 2709,k*y,330,5.7,402))
    b=b.cut(slab(24,31,8,320,400,bx))
    return a,b
def popups():
    c=originals('exterior')['E07R']
    for y in [397,663]:
        foot=box(-1121,y,320,106,8,380)
        c=c.fuse(surface(True,1.3,9).common(foot)).cut(surface(True,1.2,8.1).common(box(-1120,y+1,320,104,7.5,380)))
        for x in [-1093,-1038]:c=c.cut(cyl(x,y+4,350,1.9,196).common(surface(True,7.6,5)))
    hands('Cover',[('E07',c,O,steel)],{'pose':'Closed. Side mounts provisional.'})
if __name__=='__main__':
    for front,group,skin,frame in [(False,'Deck','E08','E09'),(True,'Hood','E05','E06')]:
        a,b=build_lid(front)
        export(group,[(skin,a,196*Z,steel),(frame,b,O,alloy)],{'inner_depth_mm':15,'openings':8 if front else 3,'hem_mm':10})
    popups()
