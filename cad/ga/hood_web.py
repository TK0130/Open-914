"""Pressed inner hood, 1974 914. BodyFit frame, millimetres.
The opening layout follows the open lid in BaT lot 43444. PET 803-00.
"""
from gutter import skin
from bench import *
from functools import lru_cache
from math import exp
V2=App.Base.Vector2d
# Surface parameters are vehicle X and Y, including on the opening boundaries.
def web(x,y):
    return skin(x,y)-20-19*exp(-((x+482)/96)**2)*(1-(y/680)**2)
@lru_cache(None)
def die(t,lift):
    # Interpolate the side elevation, retain the transverse parabola. The
    # tool fades from the web to the skin-side lip as t goes from zero to one.
    xs=sorted(set(range(-1130,-209,32))|{-883,-870,-858,-846,-835,-265,-245})
    curves=[]
    for y in (0,700):
        c=Part.BSplineCurve()
        c.interpolate([V(x,0,(1-t)*web(x,y)+t*(skin(x,y)-2.5)+lift) for x in xs],
                      Parameters=list(map(float,xs)))
        curves.append(c)
    net=[[b-700*Y,2*a-b,b+700*Y] for a,b in zip(*[c.getPoles() for c in curves])]
    s=Part.BSplineSurface()
    s.buildFromPolesMultsKnots(net,c.getMultiplicities(),[3,3],c.getKnots(),[-700.,700.],False,False,c.Degree,2)
    return s

def shape2(points,radii):
    pts=[V(x,y,0) for x,y in points]
    rr=list(radii) if isinstance(radii,list) else [radii]*len(pts)
    if sum(a.cross(b).z for a,b in zip(pts,pts[1:]+pts[:1]))<0:
        pts.reverse()
        rr.reverse()
    return pts,rr

def rim(net,surface,inset=0):
    # Positive inset shrinks the polygon. Keep the centres of the tangent arcs.
    pts,radii=net
    bends=[]
    for i,p in enumerate(pts):
        a=unit(pts[i-1]-p)
        b=unit(pts[(i+1)%len(pts)]-p)
        h=a.getAngle(b)/2
        v=unit(a+b)
        radius=radii[i]
        center=p+v*(radius/sin(h))
        r=radius+inset*(1 if a.cross(b).z>0 else -1)
        assert r>0
        bend=center-v*(r/sin(h))
        d=r/math.tan(h)
        bends.append((bend+a*d,center-v*r,bend+b*d))
    def uv(p):return V2(p.x,p.y)
    edges=[]
    for i,(a,b,c) in enumerate(bends):
        q=bends[i-1][-1]
        assert (a-q).dot(pts[i]-pts[i-1])>0,(i,a,q)
        edges.extend([Part.Geom2d.Line2dSegment(uv(q),uv(a)).toShape(surface),
                      Part.Geom2d.ArcOfCircle2d(uv(a),uv(b),uv(c)).toShape(surface)])
    return Part.Wire(edges)

def blank():
    # Outboard face of the web. The folded lips continue a further 11 mm.
    outside=shape2([(-1070,-343),(-819,-343),(-819,-642),(-275,-642),
                    (-275,642),(-819,642),(-819,343),(-1070,343)],
                   [22,40,25,26,26,25,40,22])
    holes=[shape2([(-1023,-119),(-1023,119),(-514,371),(-514,-371)],[47,47,38,38]),
           shape2([(-452,-390),(-452,390),(-317,466),(-317,-466)],[31,31,39,39])]
    for n in [1,-1]:
        def mirror(a,r):holes.append(shape2([(x,y*n) for x,y in a],r))
        mirror([(-1026,181),(-1026,308),(-860,308),(-860,256)],[25,26,24,20])
        mirror([(-780,300),(-780,606),(-514,606),(-514,415)],[42,39,34,30])
        mirror([(-452,450),(-452,584),(-336,566),(-336,524)],[33,32,15,15])
    # M6 striker and two slotted hinge lands. Hole pitch is photo based.
    fasteners=[]
    for n in [1,-1]:
        fasteners.append(shape2([(-1053.5,31*n-3.5),(-1046.5,31*n-3.5),
                                  (-1046.5,31*n+3.5),(-1053.5,31*n+3.5)],3.45))
        for x in [-391,-308]:
            fasteners.append(shape2([(x+i,616*n+j) for i,j in [(-6,-4.6),(6,-4.6),(6,4.6),(-6,4.6)]],4.5))
    return outside,holes,fasteners

def stamping():
    outside,holes,fasteners=blank()
    nets=[outside]+holes+fasteners
    faces=[]
    def webs(lift):
        wires=[rim(g,die(0,lift)) for g in nets]
        f=Part.Face(die(0,lift),wires[0])
        inner=wires[1:]
        for w in inner:w.reverse()
        f.cutHoles(inner)
        print('web',f.Area,f.isValid(),flush=True)
        assert f.isValid()
        faces.append(f)
        for w in inner:w.reverse()
        return wires
    low,high=webs(0),webs(1)
    def join(a,b):
        for e,f in zip(a.OrderedEdges,b.OrderedEdges):
            faces.append(Part.makeRuledSurface(e,f))
    for i,net in enumerate(nets):
        if i>len(holes):
            join(low[i],high[i])
            continue
        sign=1 if i else -1
        # Deck, radiused shoulder approximation, sloping wall, and trimmed edge.
        run=[low[i],rim(net,die(.08,0),sign*3.25),rim(net,die(.92,0),sign*8.5),
             rim(net,die(1,0),sign*11),rim(net,die(1,1),sign*11),
             rim(net,die(.92,1),sign*7.65),rim(net,die(.08,1),sign*2.4),high[i]]
        if i==0:
            # Broad skin-side bonding flange. Stop short of the outer skin
            # perimeter, particularly beside the narrow cowl seal channel.
            run[4:4]=[rim(net,die(1,0),-27),rim(net,die(1,1),-27)]
        for a,b in zip(run,run[1:]):join(a,b)
    shell=Part.makeShell(faces)
    q=Part.makeSolid(shell)
    if q.Volume<0:q.reverse()
    print('stamping',len(faces),shell.isClosed(),q.isValid(),q.Volume,flush=True)
    return q

def part():
    q=stamping()
    add('HoodWeb','Front lid eight-window inner stamping','P314-03',q,'#b94330',-65*Z,'Hood pressing')
