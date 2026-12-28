"""Lamp studies, Z from solder contact towards glass until final rotation."""
from math import pi, sqrt, tan
from body_tools import Part, v, X, Y, Z, cyl

def turn(points):
    pts=[v(x,0,z) for x,z in points]
    return Part.Face(Part.makePolygon(pts+[pts[0]])).revolve(v(),Z,360)

def bulb(s,inside):
    # Interpolate the boundary between the cylindrical mouth and the
    # hemispherical tip. Both radii have a vertical tangent at the join.
    t=s['wall'] if inside else 0
    seat=s['capLength']+s['solder']
    z=seat-.5 if inside else seat
    R=s['diameter']/2-t
    r=s['capDiameter']/2-.55-t
    top=s['length']-t
    h=top-R
    shoulder=(h-seat)*(.24 if R>10 else .47)
    pts=[v(r,0,seat),v(r,0,seat+shoulder),v(R,0,h-shoulder),v(R,0,h)]
    if R<10:
        # Short shoulder followed by the straight barrel.
        pts[1].z=seat+.55
        pts[2].z=seat+1.25
        pts[3].z=seat+1.95
    curve=Part.BezierCurve()
    curve.setPoles(pts)
    edges=[Part.makeLine(z*Z,v(r,0,z))]
    if inside:edges.append(Part.makeLine(v(r,0,z),pts[0]))
    edges.append(curve.toShape())
    if R<10:edges.append(Part.makeLine(pts[3],v(R,0,h)))
    edges.extend([Part.Arc(v(R,0,h),v(R/sqrt(2),0,h+R/sqrt(2)),Z*top).toShape(),
                  Part.makeLine(Z*top,Z*z)])
    return Part.Face(Part.Wire(edges)).revolve(v(),Z,360)

def bayonet(s):
    h=s['capLength']+s['solder']
    r=s['capDiameter']/2
    lip=s['lipDiameter']/2
    small=s['base']=='BA9s'
    solder=s['solder']
    # Flared rim and insulated contact end.
    q=turn([(0,solder),(r-.75,solder),(r,solder+1.25),(r,h-.75),
            (lip,h-.34),(lip,h),(0,h)])
    for side in (1,-1):
        radius=s['pinDiameter']/2
        z=s['reference']-radius+(s['stagger'] if side<0 else 0)
        # Quarter cylinders split the seam at the cap intersection. The
        # shorter trim curves reduce STEP mass-integration drift.
        base=v((r-.4)*side,0,z)
        pin=Part.makeCylinder(radius,s['pinProjection']+.4,base,X*side,90)
        for angle in (90,180):
            other=pin.copy()
            other.rotate(base,X,angle)
            pin=pin.fuse(other)
        q=q.fuse(pin)
    pad=s.get('contactPitch',7)/2
    for pos in ([-pad,pad] if s['contacts']==2 else [0]):
        radius=s.get('button',3.66)/2 if pos else (1.75 if small else 2.5)
        button=turn([(0,0),(.48*radius,0),(.8*radius,.21),(radius,.5),(radius,solder),(0,solder)])
        button.translate(Y*pos)
        q=q.fuse(button)
    q=q.fuse(bulb(s,False)).cut(bulb(s,True))
    # Internal stem and transverse filament envelopes. The envelope for
    # each coil is fused into its posts and the common stem for inspection.
    f=s['reference']+s['lightCenter']
    deck=h+(.53 if s['diameter']>20 else .22)*(f-h)
    scale=.56 if small else 1.
    stem=turn([(0,h-.7),(2.7*scale,h-.7),(2*scale,h+.34),(1.85*scale,deck-.65),
               (1.45*scale,deck),(0,deck)])
    q=q.fuse(stem)
    for offset,dz in ([(0,0),s['secondary']] if s['secondary'] else [(0,0)]):
        w=s['span']/2
        arched=s['diameter']<20
        at=v(offset,0,f+dz-(w*.375 if arched else 0))
        across=X if arched else Y
        for sign in (1,-1):
            a=v(offset*.42,0,deck-.27)+across*(sign*.8*scale)
            b=at+across*(sign*w)
            if s['diameter']>20:
                elbow=b-Z*2.35
                q=q.fuse(Part.makeCylinder(.2,(elbow-a).Length,a,(elbow-a).normalize()))
                q=q.fuse(Part.makeSphere(.255,elbow))
                a=elbow
            wire=Part.makeCylinder(.20*scale,(b-a).Length,a,(b-a).normalize())
            q=q.fuse(wire).fuse(Part.makeSphere(.29*scale,b))
        if s['diameter']>20:
            q=q.fuse(Part.makeCylinder(.14*scale,2*w,at-Y*w,Y))
        else:
            # Arc in the pin plane. Its axial limits straddle the light center.
            a=at-across*w
            arc=Part.Arc(a,at+Z*(w*.75),at+across*w).toShape()
            disk=Part.Wire([Part.makeCircle(.13*scale,a,arc.tangentAt(arc.FirstParameter))])
            q=q.fuse(Part.Wire([arc]).makePipeShell([disk],True,False))
    return q

def festoon(s):
    L=s['length']
    r=s['capDiameter']/2
    R=s['diameter']/2
    h=s['capLength']
    cone=(r-.72)/tan(s['tipAngle']*pi/360)
    half=[(.72,0),(r,cone),(r,h-.55),(r-.2,h-.32),(r,h-.12),(r,h),
          (r-.47,h),(r-.47,h+1.58),(R-.36,h+1.58),(R,h+1.95)]
    q=turn([(0,0)]+half+[(x,L-z) for x,z in half[::-1]]+[(0,L)])
    inner=[(0,h-.2),(r-.98,h-.2),(r-.98,h+1.95),(R-s['wall'],h+2.25)]
    void=turn(inner+[(x,L-z) for x,z in inner[::-1]])
    q=q.cut(void)
    # Fixed axial wire pinched at both ends.
    return q.fuse(turn([(0,h-.3),(1.5,h-.3),(.72,h+1.35),(.28,h+1.5),
                   (.28,h+2.7),(.16,h+2.7),(.16,L-h-2.7),(.28,L-h-2.7),
                   (.28,L-h-1.5),(.72,L-h-1.35),(1.5,L-h+.3),(0,L-h+.3)]))

def wedge(s):
    # CEC drawing 2721. Neck flats are at +/-0.74, with an exposed
    # return wire over each face. The end dimple sets the axial origin.
    d,h,w,t,L=(s[k] for k in ('diameter','capLength','pressWidth','pressThickness','length'))
    press=Part.makeBox(w,t,h-.5,v(-w/2,-t/2,.7))
    press=press.makeFillet(.23,press.Edges)
    for side in (-1,1):
        slot=Part.makeBox(.6,t+1,.76,v(side*w/2-.3,-t/2-.5,2.95))
        press=press.cut(slot)
    q=press.fuse(turn([(0,0),(.33,0),(.53,.22),(.53,1),(0,1)]))
    for side in (-1,1):
        # Bend in the YZ plane. The glass retains the outgoing leg.
        x=1.39*side
        a,b=v(x,0,1.03),v(x,.85*side,1.03)
        start,end=a+Z*.35,b+Z*4.34
        path=Part.Wire([Part.makeLine(start,a),Part.Arc(a,v(x,.425*side,.605),b).toShape(),
                        Part.makeLine(b,end)])
        disk=Part.Wire([Part.makeCircle(s['wire']/2,start,Z)])
        q=q.fuse(path.makePipeShell([disk],True,False))
    # Flared shoulder underneath the cylindrical barrel.
    def tube(inside):
        r=d/2-(s['wall'] if inside else 0)
        top=L-d/2
        z=h+.82 if inside else h-.16
        pts=[Z*z,v(r-.32,0,z),v(r,0,z+.53),v(r,0,top)]
        edges=[Part.makeLine(a,b) for a,b in zip(pts,pts[1:])]
        edges.append(Part.Arc(pts[-1],Z*top+(Z+X)*r/sqrt(2),Z*(top+r)).toShape())
        edges.append(Part.makeLine(Z*(top+r),pts[0]))
        return Part.Face(Part.Wire(edges)).revolve(v(),Z,360)
    q=q.fuse(tube(False)).cut(tube(True))
    stem=turn([(0,h+.6),(1.18,h+.6),(1.18,h+1.43),(.74,h+1.87),(0,h+1.87)])
    q=q.fuse(stem)
    f=s['reference']+s['lightCenter']
    for sign in (-1,1):
        a=v(sign*.44,0,h+1.65)
        b=v(sign*1.16,0,f-2)
        q=q.fuse(Part.makeCylinder(.102,(b-a).Length,a,(b-a).normalize()))
    # C-2V envelope. Straight returns lead into a semicircular crown.
    bottom=f-2
    z=f+2-1.16
    a=v(-1.16,0,z)
    b=v(1.16,0,z)
    arc=Part.Arc(a,v(0,0,z+1.16),b).toShape()
    wire=Part.Wire([arc]).makePipeShell([Part.Wire([Part.makeCircle(.074,a,Z)])],True,False)
    for sign in (-1,1):
        pt=v(sign*1.16,0,bottom)
        wire=wire.fuse(Part.makeCylinder(.074,z-bottom,pt,Z))
        wire=wire.fuse(Part.makeSphere(.15,pt))
    return q.fuse(wire)

def check_lamp(q,s):
    # Reconstruct the contact datum after tray layout and STEP round-trip.
    bb=q.optimalBoundingBox(False)
    o=v(bb.Center.x,bb.YMin,bb.Center.z)
    def hit(x,y,z=0):
        return q.isInside(o+v(x,y,z),1.e-5,False)
    L=s['length']
    R=s['diameter']/2
    if s['base']=='W2x4.6d':
        assert hit(0,L-.1) and not hit(0,L-.6)
        for sign in (-1,1):
            assert hit(sign*1.39,2,-sign*.92) and not hit(sign*1.39,2,sign*.92)
            assert not hit(sign*2.21,3.32)
        assert hit(0,s['reference']+s['lightCenter']+2)
        return
    if s['base']=='SV8.5-8':
        for sign in (-1,1):
            z=L/2+sign*6
            assert hit(0,z) and not hit(.65,z)
            assert hit(R-.2,z) and not hit(R-.6,z)
        assert hit(0,.1) and hit(0,L-.1)
        return
    for side in (-1,1):
        radius=s['capDiameter']/2
        station=s['reference']+(s['stagger'] if side<0 else 0)
        x=(radius+.35)*side
        for dz,state in ((.03,False),(-.03,True),(-s['pinDiameter']+.03,True),(-s['pinDiameter']-.03,False)):
            assert hit(x,station+dz)==state
        assert hit(0,.08,side*s.get('contactPitch',7)/2)==(s['contacts']==2)
    assert hit(0,.08)==(s['contacts']==1)
    assert hit(0,L-.2) and not hit(0,L-s['wall']-.15)
    f=s['reference']+s['lightCenter']
    crest=f+(.1875*s['span'] if s['diameter']<20 else 0)
    assert hit(0,crest) and not hit(-.5,crest,.5)
    if s['secondary']:
        x,dz=s['secondary']
        assert hit(x,f+dz) and not hit(x-.5,f+dz)

def lamp_shape(s):
    q={'SV8.5-8':festoon,'W2x4.6d':wedge}.get(s['base'],bayonet)(s)
    q.rotate(v(),X,-90)
    assert q.isValid() and len(q.Solids)==1 and len(q.Shells)==2
    q.check(True)
    check_lamp(q,s)
    return q,'Lamp 12 V {series}, {base}, {diameter:g} x {length:g}'.format(**s),'#a7a69f'
