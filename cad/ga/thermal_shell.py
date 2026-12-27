"""Pressed jacket halves along the paired primary paths and seamed warm-air elbows."""
from thermal_ports import *
from core import panel
from math import pi

# X, lateral center, half-width, draw height and center depression.
# Keep the original branch flange and silencer end plate as registration points.
sections=[
 (1454,286,72,31,0),(1485,286,72,30,2),(1540,284,74,29,4),
 (1612,276,72,28,4.5),(1680,274,71,28,5),(1715,276,71,29,6),
 (1760,289,70,30,6.5),(1840,317,70,30,7),(1880,330,69,30,7),
 (1920,332,68,30,7),(1960,330,68,30,7),(2015,322,68,30,6.5),
 (2090,309,66,30,6),(2135,315,63,30,4),(2168,321,58,31,1.5),(2182,324,55,31,0)]

def press_section(row,s,hand,t):
    x,c,w,h,d=row
    w-=t;h-=t
    r=24-t
    runout=w-r
    def point(u,v):return V(x,s*(c+u),52+hand*v)
    def line(u,v):return Part.makeLine(point(*u),point(*v))
    def bend(u,v,b):return Part.Arc(point(*u),point(*v),point(*b)).toShape()
    a=r*(1-2**-.5)
    b=.47*runout
    edges=[line((-w,0),(-w,h-r)),bend((-w,h-r),(-w+a,h-a),(-runout,h)),
           line((-runout,h),(-b,h))]
    # Equal horizontal tangents at each crown and the shallow central valley.
    for k in (-1,1):
        pts=[point(k*b,h),point(k*b*.54,h),point(k*b*.46,h-d),point(0,h-d)]
        arc=Part.BezierCurve()
        arc.setPoles(pts if k<0 else pts[::-1])
        edges.append(arc.toShape())
    edges.extend([line((b,h),(runout,h)),bend((runout,h),(w-a,h-a),(w,h-r)),
                  line((w,h-r),(w,0)),line((w,0),(-w,0))])
    return Part.Wire(edges)

def jacket(s,hand):
    def draw(t):
        return Part.makeLoft([press_section(row,s,hand,t) for row in sections],True,True)
    q=draw(0).cut(draw(1.15))
    for sign in (-1,1):
        seam=[]
        for x,c,w,_,_ in sections:
            p=V(x,s*(c+sign*(w-.55)),52)
            seam.append(Part.makePolygon([p+u*sign*s*Y+v*hand*Z for u,v in
                       [(0,0),(5.55,0),(5.55,.92),(4.9,1.2),(0,1.2),(0,0)]]))
        q=q.fuse(Part.makeLoft(seam,True,True))
    if hand==1:
        for i,x in enumerate(centers(s)):
            # Press openings around the two exposed elbows and welded eye roots.
            q=q.cut(sweep(pipe_points(x,s,i)[:3],17.28,30))
            q=q.cut(oval(x,242*s,76,20,22,22))
            for d in (-27,27):
                q=q.cut(cyl(x,242*s+d,73,9.3,24))
                q=q.cut(slab(16.4,16.4,4.7,76,21,x,242*s+d*.78))
    return q.removeSplitter()

def elbow(s):
    y=s*(540+104-(2-pi/2)*56-(260 if s<0 else 290))
    pts=[V(1298,y,156),V(1339,y,156),V(1394,s*311,52),V(1430,s*311,52)]
    # Straight spigot engages the flapper socket. Form the reduced end after the bend.
    q=run(pts,36,28,29.8)
    end=axis_x(lathe([(28,1430),(29.8,1430),(29.8,1431.2),(29.1,1432.1),
          (29.1,1452.5),(28,1452.5)],.27),0,s*311,52)
    q=q.fuse(end).cut(cyl(1443,s*311,17,3.4,70))
    # Short flat standing seam parallel to the long leg, ending before the socket.
    a=pts[1];b=pts[2];n=unit(b-a)
    side=unit(X.cross(n))*s
    start=a+30*n
    pts2=[start+side*u+n*v for u,v in [(29,0),(31,0),(33,3),(33,(b-a).Length-62),
           (31,(b-a).Length-60),(29,(b-a).Length-60),(29,0)]]
    normal=side.cross(n)
    bead=Part.Face(Part.makePolygon([p-.95*normal for p in pts2])).extrude(1.9*normal)
    return q.fuse(bead).removeSplitter()

def generate():
    for h,s in [('L',-1),('R',1)]:
        emit('Elbow','Stepped warm air elbow',h,elbow(s),paint,V(-100,0,75),'P167-43')
        for hand,name in [(1,'Upper'),(-1,'Lower')]:
            emit(name,name+' double-drawn heater jacket',h,jacket(s,hand),sheet,hand*130*Z)
    save_study('HeatShell',.052,check_fit)
if __name__=='__main__':generate()
