"""Headlamp and auxiliary lamp studies. Z points forward from the seat in mm."""
from math import pi, sqrt, sin, cos, tan, radians
from body_tools import Part, X, Y, Z, v, cyl, prism
from lamps import bulb, turn

def slab(w,d,z,h,x=0,y=0):
    return Part.makeBox(w,d,h,v(x-w/2,y-d/2,z))

def link(q,*points,r=.205):
    for a,b in zip(points,points[1:]):
        q=q.fuse(Part.makeCylinder(r,(b-a).Length,a,(b-a).normalize()))
        q=q.fuse(Part.makeSphere(r*1.16,b))
    return q

def blade(w,l):
    # Tapered tab with a round retention hole. Free tip at z=0.
    a=w/2
    pts=[(-a+.88,0),(a-.88,0),(a,.88),(a,l),(-a,l),(-a,.88)]
    tab=prism([(x,-.4,z) for x,z in pts],.8*Y)
    return tab.cut(cyl(0,-1,3.35,1.45,2,Y))

def f2(s):
    plane=s['rear']
    h=s['capLength']+s['solder']-plane
    r=s['capDiameter']/2
    q=turn([(0,-plane),(2.2,-plane),(3.45,-16.65),(3.45,-16),(7.5,-16),
            (8.85,-14.8),(8.85,-13.15),(r,-12.45),(r,h-.8),(r-.28,h),(0,h)])
    for sign,w in zip((-1,1),s['keyWidths']):
        q=q.fuse(slab(2.6,w,-1.55,1.55,sign*(r+s['projection']-1.3)))
    outer,inner=[bulb(s,inside) for inside in (False,True)]
    for obj in (outer,inner):obj.translate(-plane*Z)
    q=q.fuse(outer).cut(inner)
    q=q.fuse(turn([(0,h-.8),(4.55,h-.8),(4.35,h+1.2),(3.7,18),
                   (4.05,19),(4.05,19.8),(0,19.8)]))
    a=s['span']/2
    f=s['lightCenter']
    for sign in (-1,1):
        q=link(q,v(sign*2.77,0,19.6),v(sign*a,0,24),v(sign*a,0,f-.55))
    start=v(-a,0,f-.55)
    arc=Part.Arc(start,Z*(f+.55),v(a,0,f-.55)).toShape()
    disk=Part.Wire([Part.makeCircle(.31,start,arc.tangentAt(arc.FirstParameter))])
    return q.fuse(Part.Wire([arc]).makePipeShell([disk],True,False))

def capsule(s,base):
    # Rounded annular shoulder under the exhaust tip and an enclosed void.
    tip=s['length']-s['rear']
    R=s['diameter']/2
    z=tip-(4.9 if s['series']=='H4' else 3.8)
    def glass(t):
        r=R-t
        shoulder=1.84-t
        small=1.01-t*.48
        p=[Z*(base+t),v(r,0,base+t),v(r,0,z)]
        end=v(R-1.84,0,z+shoulder)
        lip=[end,v(small+.47,0,end.z),v(small,0,tip-.77-t),v(.37,0,tip-t),Z*(tip-t)]
        if s['series']=='H4':p.insert(2,v(r,0,45))  # boundary of the opaque tip coating
        edges=[Part.makeLine(a,b) for a,b in zip(p,p[1:])]
        edges.extend([Part.Arc(p[-1],end+v(shoulder,0,0)/sqrt(2)+Z*shoulder*(1/sqrt(2)-1),end).toShape()])
        edges.extend([Part.makeLine(a,b) for a,b in zip(lip,lip[1:]+[p[0]])])
        return Part.Face(Part.Wire(edges)).revolve(v(),Z,360)
    return glass(0).cut(glass(s['wall']))

def h3_tail(s):
    # Two tangent bends, arclength measured from the side of the holder
    # to the crimp. Cable lay and termination are review assumptions.
    a=v(6.5,0,-7.95)
    b=a+5*X
    c=b+7*(X-Z)
    d=c-7*Z
    e=d-38*X
    end=e+Z*(s['wireLength']-12-pi*(3.5+19))
    path=Part.Wire([Part.makeLine(a,b),Part.Arc(b,b-7*Z+7*(X+Z)/sqrt(2),c).toShape(),
        Part.makeLine(c,d),Part.Arc(d,d-19*X-19*Z,e).toShape(),Part.makeLine(e,end)])
    assert abs(path.Length-s['wireLength'])<1e-6
    disk=Part.Wire([Part.makeCircle(1.3,a,X)])
    q=path.makePipeShell([disk],True,False)
    ferrule=turn([(0,-2.6),(1.75,-2.6),(1.75,.8),(1.37,1.23),(1.37,4.),(0,4.)])
    ferrule.translate(end)
    tab=blade(s['blade'],12)
    tab.rotate(v(),X,180)
    tab.translate(end+Z*15)
    return q.fuse(ferrule).fuse(tab)

def single(s):
    h1=s['series']=='H1'
    f=s['lightCenter']
    w,t=s['press']
    if h1:
        q=cyl(0,0,-2,s['flange']/2,2)
        q=q.cut(prism([(12.8,0,-3),(22,-9.2,-3),(22,22,-3),(-9.2,22,-3),(0,12.8,-3)],4*Z))
        for x,y in [(-3,s['pitch']/2),(0,-s['pitch']/2)]:
            q=q.fuse(cyl(x,y,0,1.65,1.98)).fuse(Part.makeSphere(1.65,v(x,y,1.98)))
        q=q.fuse(cyl(0,0,-8.65,7.18,6.65)).fuse(cyl(0,0,-10,6.45,1.35))
        tab=blade(s['blade'],9.2)
        tab.translate(-s['rear']*Z)
        q=q.fuse(tab)
        bottom,top=18.6,19.85
    else:
        # PK22s key and the opposite R2.5 relief.
        q=cyl(0,0,-.95,s['flange']/2,.95)
        q=q.cut(slab(4.15,4,-2,3,0,-11.25)).cut(cyl(0,10.4,-2,2.5,3))
        q=q.fuse(slab(14,8,-s['rear'],s['rear']-.95))
        q=q.fuse(cyl(5.9,0,-7.95,1.84,3.35,X)).fuse(h3_tail(s))
        bottom,top=7.7,9.7
    # Folded metal retainer around a pressed glass foot. Cut daylight
    # through the side windows before fitting the narrower press.
    cage=slab(w,t+3.12,0,top)
    cage=cage.makeFillet(.62,[e for e in cage.Edges if e.BoundBox.ZLength>top-.01])
    cage=cage.cut(slab(w-2.68,t+4,1.1,top-2.38))
    cage=cage.cut(slab(w+1,t-.8,1.6,top-3.42))
    q=q.fuse(cage).fuse(slab(w-3.95,t-.91,0,bottom+.25))
    q=q.fuse(capsule(s,bottom))
    # Extend the press through the neck and support both filament ends.
    q=q.fuse(slab(4.1,2.43,bottom-.1,top-bottom+1.15))
    a=s['span']/2
    if h1:
        q=link(q,v(0,-.85,top+.87),Z*(f-a))
        q=link(q,v(1,1,top+.87),v(1,2.8,top+3.2),v(0,2.8,f+a+1.65),Z*(f+a))
        q=q.fuse(cyl(0,0,f-a,.55,2*a))
    else:
        for side in (-1,1):
            q=link(q,v(1.5*side,0,top+.87),v(side*3.3,0,f-1.12),v(side*a,0,f))
        q=q.fuse(cyl(-a,0,f,.52,2*a,X))
    return q

def prefocus(s):
    h4=s['series']=='H4'
    r=s['hub']/2
    R=s['flange']/2
    step=s['step']
    mid=s['register']/2
    if h4:
        q=turn([(0,-14.8),(r-.93,-14.8),(r,-13.65),(r,-1.7),(R,-1.7),
                (R,-.87),(mid,-.87),(mid,0),(17.55,0),(17.3,3.1),
                (16.88,3.6),(12.2,3.6),(12.1,step-2.08),(r,step-1.7),
                (r,11.6),(10.5,12.1),(0,12.1)])
        for i,angle in enumerate((0,135,225)):
            lug=slab(s['keyWidths'][int(i>0)],9,-1.12,1.12,0,21.4)
            lug.rotate(v(),Z,angle)
            q=q.fuse(lug)
        for x in (-1.8,1.8):
            q=q.fuse(slab(2.8,1.95,-1.06,3.,x,-19.62))
    else:
        # The 44.8 register ends at the reference shoulder. Keep a
        # small indexing slot on the rim and the six formed seats.
        h=s['rim']
        u=s['upper']/2
        q=turn([(0,-16.3),(r-.95,-16.3),(r,-14.8),(r,-h),(R,-h),
                (R,-h+.63),(mid,-h+.95),(mid,-.5),(mid-.52,0),
                (u,0),(u,step-h-1.07),(u-1,step-h),(r,step-h),
                (r,8.25),(0,8.25)])
        q=q.cut(slab(2.9,5,-h-1,h+2,0,23.34))
        for a in range(0,360,60):
            # Relief centred on the outer skirt, parallel to the radius.
            # Bound STEP trim spans to 15 degrees at a time on the skirt.
            for k in range(-90,90,15):
                start=v(19,0,-h-.12)
                tool=Part.makeCylinder(1.83,6,start,X,15)
                tool.rotate(start,X,k)
                tool.rotate(v(),Z,a)
                q=q.cut(tool)
    # Insulated three-blade holder. Pierced tabs in the two side planes
    # and upper cross plane share a common free-end datum.
    block=14.8 if h4 else 16.3
    q=q.fuse(cyl(0,0,-block-1.76,r-1.07,1.76))
    for side in (-1,0,1):
        tab=blade(s['blade'],s['rear']-block-1.4)
        if side:tab.rotate(v(),Z,90)
        tab.translate(v(side*7.7,0 if side else 7.72,-s['rear']))
        q=q.fuse(tab)
    return q

def beam_shield(f):
    # A spherical heel on a rolled half-shell with a 15 degree dipped edge.
    center=Z*(f+2.)
    def cup(r):
        return Part.makeSphere(r,center).fuse(Part.makeCylinder(r,6.2,center,Z))
    q=cup(3.48).cut(cup(3.24).fuse(Part.makeCylinder(3.24,7,center,Z)))
    clip=prism([(-6,0,24),(0,0,24),(6,-6*tan(pi/12),24),(6,-6,24),(-6,-6,24)],15*Z)
    return q.common(clip)

def dual(s):
    h4=s['series']=='H4'
    R=s['diameter']/2
    front=s['length']-s['rear']
    q=prefocus(s)
    if h4:
        q=q.fuse(capsule(s,11.9))
        q=q.fuse(slab(10,4.1,12,4.75))
        deck=16.75
    else:
        # The globe is truncated at the cement line on the P45t neck.
        center=Z*(front-R)
        globe=Part.makeSphere(R,center).cut(Part.makeSphere(R-s['wall'],center))
        globe=globe.common(slab(44,44,7.98,42))
        q=q.fuse(globe).fuse(turn([(0,8.1),(4.2,8.1),(3.45,14.9),(4.38,17.4),(4.38,18.),(0,18.)]))
        deck=18.
    f=s['lightCenter']
    # Three lead paths. A common return runs up the outside of the cup.
    root=deck-.32
    a=f-s['gap']
    low=f+s['span']
    q=link(q,v(2.9,-1,root),v(4.53,-2.65,20.55),v(4.53,-2.65,low+3.38),
            v(0,.6,low+3.38),v(0,.6,low),r=.28)
    q=link(q,v(4.53,-2.65,f+3.51),v(2.19,-2.55,f+3.51),r=.24)
    q=q.fuse(beam_shield(f)).fuse(cyl(0,.6,f,.41,s['span']))
    q=link(q,v(-2.97,1,root),v(-4.5,1.6,21.9),v(-3.7,1.58,f-.7),v(0,.6,f))
    if h4:
        start=a-s['driveSpan']
        q=link(q,v(.54,-1.29,root),v(0,-.8,start))
        q=q.fuse(cyl(0,-.8,start,.49,s['driveSpan']))
        q=link(q,v(0,-.8,a),v(4.53,-2.65,a))
    else:
        # R2 has the transverse U seen on sheet R2/2 rather than a
        # second axial coil. Its forward tangent is e minus f.
        u=2.56
        start=v(-u,0,a-u-1.78)
        left=start+1.78*Z
        right=left+2*u*X
        end=start+2*u*X
        path=Part.Wire([Part.makeLine(start,left),Part.Arc(left,Z*a,right).toShape(),
                        Part.makeLine(right,end)])
        q=link(q,v(.45,-1,root),start)
        q=q.fuse(path.makePipeShell([Part.Wire([Part.makeCircle(.37,start,Z)])],True,False))
        q=link(q,end,v(4.53,-2.65,end.z))
    return q

def check_road(q,s):
    # Recover the optical axis from the silhouette datums on both the
    # native geometry and the independently imported STEP solid.
    bb=q.optimalBoundingBox(False)
    kind=s['series']
    tip=s['length']-s['rear']
    x,z=bb.Center.x,bb.Center.z
    if kind=='H3':
        x=bb.XMax-19.8
        z=bb.ZMax-sqrt(11.1**2-2.075**2)
    if kind=='H4':z=bb.ZMax-21.5
    if kind=='R2':z=bb.ZMax-23.5
    origin=v(x,bb.YMax-tip,z)
    def hit(x,y,z):
        return q.isInside(origin+v(x,z,-y),1.e-5,False)
    f=s['lightCenter']
    r=s['diameter']/2
    if kind=='F2':
        for side,width in zip((-1,1),s['keyWidths']):
            a=side*11.5
            assert hit(a,width/2-.03,-.6) and not hit(a,width/2+.03,-.6)
            assert hit(a,0,-.02) and not hit(a,0,.02)
        assert hit(0,0,f+.55) and not hit(0,0,f+1.05)
        assert hit(0,0,tip-.25) and not hit(0,0,tip-1)
        return
    if kind=='H1':
        assert hit(-3,7.2,1) and hit(0,-7.2,1) and not hit(0,7.2,1)
        assert not hit(7,7,-1) and hit(-7,-7,-1)
        assert not hit(0,0,-s['rear']+3.35) and hit(2,0,-s['rear']+3.35)
        assert hit(0,0,f) and not hit(.9,0,f)
    elif kind=='H3':
        assert not hit(0,10,-.5) and not hit(0,-10,-.5)
        assert hit(2.15,-10,-.5) and not hit(2.15,10,-.5)
        assert hit(0,0,f) and not hit(0,0,f+1)
        assert hit(-.5,0,-40.95) and not hit(-.5,0,-39.4)
    else:
        for x,y in ((-7.7,0),(7.7,0),(0,7.72)):
            assert not hit(x,y,-s['rear']+3.35) and hit(x,y,-s['rear']+1)
        assert hit(0,.6,f+3) and not hit(0,-.5,f+3)
        assert hit(0,-3.36,f+3) and not hit(0,-3.1,f+3)
        if kind=='H4':
            assert hit(0,-.8,24) and not hit(0,.8,24)
            for angle,width in zip((0,135,225),(7.95,6,6)):
                t=radians(angle)
                def lug(offset):
                    return hit(offset*cos(t)-24*sin(t),offset*sin(t)+24*cos(t),-.58)
                assert lug(width/2-.02) and not lug(width/2+.02)
        else:
            assert hit(0,0,f-1.8) and not hit(0,0,f-2.4)
            assert hit(0,-23,-4.42) and not hit(0,23,-4.42)
            assert hit(1.49,23,-4.42) and not hit(1.41,23,-4.42)
    gauge=tip-r if kind=='R2' else f
    assert hit(r-.02,0,gauge) and not hit(r+.02,0,gauge)
    assert not hit(r-s['wall']-.1,0,gauge)

def road_shape(s):
    kind=s['series']
    q=(f2 if kind=='F2' else single if kind in ('H1','H3') else dual)(s)
    q.rotate(v(),X,-90)
    assert q.isValid() and len(q.Solids)==1 and len(q.Shells)==2,(kind,q.isValid(),len(q.Solids),len(q.Shells))
    q.check(True)
    check_road(q,s)
    return q,'12 V {series} {watts} W, {base}, glass OD {diameter:g}'.format(**s),'#adaaa2'
