"""Right-hand metric service screws. Dimensions in millimetres."""
from math import ceil, pi, sin, cos, sqrt
import numpy as np
from body_tools import Part, X, Y, Z, v, cyl

def metric_thread(s):
    # The trough is made of two rational 60 degree arcs of radius H/6.
    # t advances by one per revolution from valley to valley.
    p,l,d=(s[k] for k in ('pitch','length','major'))
    R=d/2
    H=sqrt(3)*p/2
    r=R-17*H/24
    rho=H/6
    z0=.29*p
    turns=(l-.46*p-z0)/p-1
    assert turns>3
    def section(t):
        z=z0+p*t
        direction=X*cos(2*pi*t)+Y*sin(2*pi*t)
        def at(u,height):return (r+height)*direction+(z+u*p)*Z
        gain=min(1.,t,turns-t)
        return [at(0,0),at(1/12,0),at(1/8,rho/2*gain),
                at(7/16,(R-r)*gain),at(9/16,(R-r)*gain),
                at(7/8,rho/2*gain),at(11/12,0),at(1,0),
                r*direction+.17*p*Z,r*direction+(l-.36*p)*Z,
                (r-.13*p)*direction,(R-.048*p)*direction+l*Z]
    faces=[]
    caps=[[],[]]
    def patch(a,b):
        count=round(36*(b-a))+1
        steps=np.linspace(a,b,max(count,5)).tolist()
        curves=[]
        for pts in zip(*(section(t) for t in steps)):
            curve=Part.BSplineCurve()
            curve.interpolate(Points=list(pts),Parameters=steps)
            curves.append(curve)
        def strip(ids):
            left=curves[ids[0]]
            n=len(ids)
            poles=[curves[i].getPoles() for i in ids]
            weights=[[f]*len(poles[0]) for f in ([1,sqrt(3)/2,1] if n==3 else [1,1])]
            sheet=Part.BSplineSurface()
            sheet.buildFromPolesMultsKnots(poles,[n,n],left.getMultiplicities(),
                [0.,1.],left.getKnots(),False,False,n-1,left.Degree,weights)
            faces.append(sheet.toShape())
        for band in [(0,1,2),(2,3),(3,4),(4,5),(5,6,7)]:strip(band)
        if b<=1+1e-7:
            strip((8,0))
            strip((10,8))
            caps[0].append(curves[10].toShape())
        if a>=turns-1-1e-7:
            strip((7,9))
            strip((9,11))
            caps[1].append(curves[11].toShape())
    # Identical angular knots for adjacent root seams.
    fraction=round(turns%1,10)
    stops=sorted({0.,.5,fraction,1.})
    for j in range(ceil(turns)):
        for a,b in zip(stops,stops[1:]):
            if j+b<=turns+1e-7:patch(j+a,j+b)
    for rim in caps:faces.append(Part.Face(Part.Wire(rim)))
    skin=Part.makeCompound(faces)
    skin.sewShape()
    assert len(skin.Shells)==1 and skin.Shells[0].isClosed(),len(skin.Shells)
    q=Part.makeSolid(skin.Shells[0])
    if q.Volume<0:q.reverse()
    assert q.isValid()
    return q

def machine_shape(s,tapping_head,steel):
    p,l,d,h,R,rf=(s[k] for k in ('pitch','length','diameter','height','head','rootRadius'))
    R/=2
    if 'slot' in s:
        # Flat top with a small rim roll or a broader DIN 85 corner.
        head=cyl(0,0,l,R,h)
        radius=.055*R if s['standard']=='DIN84' else .38*h
        head=head.makeFillet(radius,[e for e in head.Edges if e.BoundBox.ZMin>l+h-.00001])
        head=head.cut(Part.makeBox(d*3,s['slot'],s['depth']+1,v(-d*1.5,-s['slot']/2,l+h-s['depth'])))
        drive='slotted'
    else:
        head=tapping_head(s)
        drive='PH'+str(s['drive'])
    # Bearing radius, turned on a short full-diameter neck.
    head=head.fuse(cyl(0,0,l-rf-.05,d/2,rf+.05))
    edge=[e for e in head.Edges if e.BoundBox.ZLength<.0001 and abs(e.CenterOfMass.z-l)<.0001
          and abs(e.Length-pi*d)<.0001]
    assert len(edge)==1
    head=head.makeFillet(rf,edge)
    shank=metric_thread(dict(s,length=l-rf-.05))
    q=head.fuse(shank)
    q.rotate(v(),X,90)
    assert len(q.Solids)==1 and q.isValid()
    q.check(True)
    name=f"{s['standard']} {drive} M{d} x {l}, pitch {p:g}"
    return q,name,steel

def check_profile(q,s):
    # Sweep in 45 degree steps through a complete turn near mid-grip.
    bb=q.optimalBoundingBox(False)
    base=v(bb.Center.x,bb.YMax,bb.Center.z)
    p,l,D=s['pitch'],s['length'],s['major']
    r=D/2
    H=sqrt(3)*p/2
    valley=r-17*H/24
    # Root arc and flank meet at P/8 from the valley. Pitch line at P/4.
    t0=int((l/p-1.75)/2)
    assert t0>=1
    for i in range(8):
        t=t0+i/8
        angle=2*pi*t
        normal=X*cos(angle)+Z*sin(angle)
        axial=(.29+t)*p
        for x,rad in [(0,valley),(.5,r)]:
            pt=base-Y*(axial+x*p)+normal*rad
            assert q.isInside(pt-.006*normal,1e-6,False),(s,t,x,'inside')
            assert not q.isInside(pt+.006*normal,1e-6,False),(s,t,x,'outside')
        if i%2==0:
            x,rad=(.25,r-3*H/8) if i in (0,4) else (1/12,valley+H/6*(1-sqrt(2/3)))
            pt=base-Y*(axial+x*p)+normal*rad
            assert q.isInside(pt-.006*normal,1e-6,False) and not q.isInside(pt+.006*normal,1e-6,False),(s,t,x,rad)
    return 20

def check_machine(q,s):
    check_profile(q,s)
    bb=q.optimalBoundingBox(False)
    base=v(bb.Center.x,bb.YMax,bb.Center.z)
    top=base-Y*(s['length']+s['height'])
    if 'slot' in s:
        # Slot runs along X after the rotation.
        probe=top+s['depth']*Y
        assert q.isInside(probe+.01*Y,1e-6,False)
        assert not q.isInside(probe-.01*Y,1e-6,False)
        wall=top+s['depth']*.5*Y+s['slot']/2*Z
        assert q.isInside(wall+.01*Z,1.e-6,False) and not q.isInside(wall-.01*Z,1.e-6,False)
    else:
        assert not q.isInside(top+.85*s['gauge']*Y,1.e-6,False)
        assert q.isInside(top+(s['gauge']+.10*s['mouth'])*Y,1.e-6,False)
    return 20
