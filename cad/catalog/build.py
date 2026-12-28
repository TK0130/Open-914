"""FreeCAD Python. Build independent review trays in millimetres, never vehicle placements."""
from records import *
from math import pi, sqrt, cos, sin, ceil, tan
import itertools, sys
sys.path.insert(0,str(here.parent))
from body_tools import App, Part, v, X, Y, Z, cyl, prism, export_checked
import MeshPart
from lamps import lamp_shape,check_lamp
from road_lamps import road_shape,check_road
from machine import machine_shape,check_machine
from studs import stud_shape,check_stud
from toothed import teeth_shape,check_teeth
import numpy as np
stage=root/'build/catalog'
stage.mkdir(exist_ok=True,parents=True)
steel='#a3a8a9'

def bolt_shape(diameter,length,pitch,flats,height,rootRadius,threadLength):
    d,l,p,f,h,r=diameter,length,pitch,flats,height,rootRadius
    # Underhead datum Z=0. Trim the six corners with a turned 30 degree chamfer.
    a=f/sqrt(3)
    pad=.3
    head=prism([(a*cos(i*pi/3),a*sin(i*pi/3),pad) for i in range(6)],(h-pad)*Z)
    head=head.common(Part.makeCone(f*.46,f*.46+h*sqrt(3),h,h*Z,-Z))
    head=head.fuse(cyl(0,0,0,.46*f,pad))
    # Keep a smooth major diameter for fastening envelope checks. If specified,
    # put a separate cylindrical face on the nominal threaded portion.
    lead=.55*p
    run=threadLength or l
    neck=cyl(0,0,-l+lead,d/2,run-lead)
    if run<l:neck=neck.fuse(cyl(0,0,-l+run,d/2,l-run))
    q=head.fuse(neck).fuse(Part.makeCone(d/2-lead,d/2,lead,-l*Z,Z))
    edge=[e for e in q.Edges if e.BoundBox.ZLength<1.e-5 and abs(e.CenterOfMass.z)<1.e-5 and abs(e.Length-pi*d)<1.e-5]
    assert len(edge)==1
    q=q.makeFillet(r,edge)
    q.rotate(v(),X,90)
    return q

def socket_shape(diameter,length,head,flats,depth,rootRadius,pitch):
    d,l,h=diameter,length,diameter
    lead=.55*pitch
    q=cyl(0,0,0,head/2,h).fuse(cyl(0,0,-l+lead,d/2,l-lead))
    q=q.fuse(Part.makeCone(d/2-lead,d/2,lead,-l*Z,Z))
    for z,r in ((h,head*.035),(0,rootRadius)):
        edge=[e for e in q.Edges if e.BoundBox.ZLength<1.e-5 and abs(e.CenterOfMass.z-z)<1.e-5
              and abs(e.Length-pi*(head if z else d))<1.e-5]
        assert len(edge)==1
        q=q.makeFillet(r,edge)
    a=flats/sqrt(3)
    socket=prism([(a*cos(i*pi/3),a*sin(i*pi/3),h-depth) for i in range(6)],(depth+1)*Z)
    # Blind drill point below the key and a conical lead-in at the mouth.
    drill=Part.makeCone(flats*.485,0,flats*.28,Z*(h-depth),-Z)
    mouth=Part.makeCone(a+.02,0,(a+.02)/sqrt(3),Z*h,-Z)
    q=q.cut(socket).cut(drill).cut(mouth)
    assert not q.isInside(Z*(h-depth/2),.0001,False) and q.isInside(Z*.25,.0001,False)
    q.rotate(v(),X,90)
    return q,f'Socket head M{d} x {pitch:g}, {l} long, key {flats}',steel

def coiled_pin(od,l,wall,lead):
    # Strip with 2 1/4 turns. A rising quadrant joins the circular arcs at
    # each change in layer. Retain separation so the strip is one open coil.
    def section(z,diameter):
        scale=diameter/od
        def at(i,r):
            return v(scale*r*cos(i*pi/2),scale*r*sin(i*pi/2),z)
        def strip(offset):
            radius=od/2-2*(wall+.03)-offset
            edges=[]
            for i in range(9):
                a=at(i,radius)
                if i in (1,5):
                    b=at(i+1,radius+wall+.03)
                    curve=Part.BezierCurve()
                    curve.setPoles([a,a+.552285*at(i+1,radius+wall*.5)-.552285*z*Z,
                                    b+.552285*at(i,radius+wall*.5)-.552285*z*Z,b])
                    edges.append(curve.toShape())
                    radius+=wall+.03
                else:
                    edges.append(Part.Arc(a,at(i+.5,radius),at(i+1,radius)).toShape())
            return edges
        outer,inner=strip(0),strip(wall)
        start=Part.makeLine(inner[0].Vertexes[0].Point,outer[0].Vertexes[0].Point)
        end=Part.makeLine(outer[-1].Vertexes[-1].Point,inner[-1].Vertexes[-1].Point)
        for edge in inner:edge.reverse()
        return Part.Wire(outer+[end]+inner[::-1]+[start])
    return Part.makeLoft([section(z,d) for z,d in [(0,5.85),(lead,od),(l-lead,od),(l,5.85)]],True,True)

def pin_shape(form,diameter,length=None,chamfer=None,outside=None,wall=None,lead=None):
    d,l=diameter,length
    if form=='ball':
        q=Part.makeSphere(d/2)
        assert abs(q.Volume-pi*d**3/6)<1.e-6
        return q,f'Detent ball {d} diameter',steel
    if form=='coil':
        q=coiled_pin(outside,l,wall,lead)
        q.check(True)
        name='Coiled pedal pin 6 x 28, free OD 6.29'
    elif form=='dowel':
        # Spherical end radius d, opposite entry chamfer 15 degrees to the axis.
        sag=d*(1-sqrt(.75))
        cap=Part.makeSphere(d,v(0,0,l-d)).common(Part.makeBox(3*d,3*d,d,v(-1.5*d,-1.5*d,l-sag)))
        q=cyl(0,0,chamfer,d/2,l-sag-chamfer).fuse(cap)
        q=q.fuse(Part.makeCone(d/2-chamfer*(2-sqrt(3)),d/2,chamfer))
        name=f'Dowel {d} x {l}'
    else:
        # Open longitudinal slit. The gap provides room for the free OD to contract.
        r=outside/2
        gap=pi*(outside-d)+.08*d
        q=cyl(0,0,lead,r,l-2*lead)
        tip=r-lead/sqrt(3)
        q=q.fuse(Part.makeCone(tip,r,lead)).fuse(Part.makeCone(tip,r,lead,Z*l,-Z))
        q=q.cut(cyl(0,0,-1,r-wall,l+2))
        slit=Part.makeBox(gap,r+1,l+2,v(-gap/2,0,-1))
        q=q.cut(slit).removeSplitter()
        assert tip>r-wall and 2*tip<d and gap<2*(r-wall)
        name=f'Slotted spring pin {d} x {l}, free OD {outside:g}'
    q.rotate(v(),X,90)
    return q,name,'#757e82'

def shaft_seal(bore,outside,height,dust):
    # Oil side opens toward +Z. A captured garter-spring groove follows the lip.
    # Dimensions are radial offsets from the nominal journal and axial heights.
    a=bore/2
    assert outside-bore==20 and height==10
    profile=[(9.5,0),(10,.5),(10,9.55),(9.55,10),(8.35,10),(8.35,2.65),
             (7.95,2.25),(5.2,2.25),(4.68,2.52),(3.35,4.55),(2.95,8.15),
             (2.68,8.45),(.98,8.45),(0,6.15),(1.85,3.68)]
    if dust:
        profile.extend([(2.12,2.86),(1.95,2.35),(.18,1.02),(.04,.45),
                        (.46,.36),(2.96,1.26),(3.35,1.21)])
    else:profile.extend([(2.68,1.34),(3.38,.86)])
    profile.extend([(3.93,.32),(4.9,.32),(5.22,0)])
    wire=[v(a+x,0,z) for x,z in profile]
    q=Part.Face(Part.makePolygon(wire+[wire[0]])).revolve(v(),Z,360)
    groove=Part.makeTorus(a+3.05,.83,6.52*Z,Z)
    q=q.cut(groove)
    assert not q.isInside(v(a+2.7,0,6.52),1.e-6,False)
    assert q.isInside(v(a+.2,0,6.15),1.e-6,False)
    assert bool(q.isInside(v(a+.38,0,.78),1.e-6,False))==dust
    assert not q.isInside(v(a+6,0,5),1.e-6,False)
    q.check(True)
    name=('Fan seal with dust lip' if dust else 'Flywheel seal')+f' {bore} x {outside} x {height}'
    return q,name,'#905747' if dust else '#584039'

def check_thread(q,d,p,h,minor,center=None):
    if center is None:center=q.optimalBoundingBox(False).Center
    k=0
    for turn in range(1,12):
        for i in range(8):
            angle=(turn+i/8)*2*pi
            level=p*(-1.22+turn+i/8)
            if level<1.55*p or level>h-1.05*p:continue
            phi=angle+11*pi/180
            radius=(minor+d)/4
            pt=center+v(radius*cos(phi),radius*sin(phi),level-h/2)
            assert not q.isInside(pt,1.e-5,False),(d,turn,i,q.Volume,'cut')
            assert q.isInside(pt-.5*p*Z,1.e-5,False),(d,turn,i,q.Volume,'crest')
            k+=1
    assert k>=15
    return k

def internal_tool(d,p,r,h):
    z=-p*1.22
    wire=Part.makeHelix(p,h+3*p,r)
    wire.translate(z*Z)
    extra=.04*p
    prof=[v(r-extra,0,z-.375*p-extra/sqrt(3)),v(d/2,0,z-p/16),
          v(d/2,0,z+p/16),v(r-extra,0,z+.375*p+extra/sqrt(3))]
    tool=Part.Wire(wire.Edges).makePipeShell([Part.makePolygon(prof+[prof[0]])],True,True)
    assert tool.isValid() and len(tool.Solids)==1
    tool.rotate(v(),Z,11)
    # Build the central bore together with the helix, avoiding a cut against
    # an already trimmed bore seam.
    core=cyl(0,0,-2*p,r,h+5*p)
    full=core.fuse(tool)
    assert len(full.Solids)==1 and full.isValid() and full.Volume>core.Volume+tool.Volume*.65
    return full

def nut_shape(diameter,pitch,flats,height,minor):
    # Right hand basic metric internal profile. Each flank spans 5/16 pitch.
    d,p,f,h=diameter,pitch,flats,height
    r=minor/2
    a=f/sqrt(3)
    q=prism([(a*cos(i*pi/3),a*sin(i*pi/3),0) for i in range(6)],h*Z)
    for z,axis in [(0,Z),(h,-Z)]:
        q=q.common(Part.makeCone(f*.455,f*.455+h*sqrt(3),h,z*Z,axis))
    full=internal_tool(d,p,r,h)
    q=q.cut(full)
    for z0,axis in [(0,Z),(h,-Z)]:
        q=q.cut(Part.makeCone(.54*d,0,.54*d,z0*Z,axis))
    check_thread(q,d,p,h,minor)
    # OCC can report C0 continuity on a Frenet sweep or its trimmed edges.
    # Record this separately. Never accept topology or self-intersection errors.
    assert q.isValid() and len(q.Solids)==1
    try:q.check(True)
    except ValueError as exc:
        issues=[s for s in str(exc).splitlines() if s.startswith('Error')]
        assert issues and all(s.endswith('BOPAlgo GeomAbs_C0') for s in issues),str(exc)
        print('C0 flags',d,len(issues),flush=True)
    return q,f'Hex nut M{d} x {p:g}, AF {f}, height {h:g}',steel

def spring_shape(nominal,bore,outside,thickness,height,gapDegrees=None,waves=None):
    # Preserve nominal height, wall and bore at every radial section.
    # Tangency at the seam of the closed washer follows the analytic path.
    a,b=bore/2,outside/2
    rise=height-thickness
    sweep=2*pi if waves else (360-gapDegrees)*pi/180
    count=96
    angles=[sweep*i/count for i in range(count+1)]
    def at(t):
        return rise*(1-cos(t*waves))/2 if waves else rise*t/sweep
    curves=[]
    for rad,base in [(a,0),(b,0),(b,thickness),(a,thickness)]:
        points=[v(rad*cos(t),rad*sin(t),base+at(t)) for t in angles]
        def tangent(t):return v(-rad*sin(t),rad*cos(t),0 if waves else rise/sweep)
        curve=Part.BSplineCurve()
        curve.interpolate(Points=points,Parameters=angles,InitialTangent=tangent(0),
                          FinalTangent=tangent(sweep),Scale=False)
        curves.append(curve)
    faces=[]
    for i,c in enumerate(curves):
        surface=Part.BSplineSurface()
        surface.buildFromPolesMultsKnots([c.getPoles(),curves[(i+1)%4].getPoles()],
            [2,2],c.getMultiplicities(),[0.,1.],c.getKnots(),False,False,1,c.Degree)
        faces.append(surface.toShape())
    if not waves:
        for t in (0,sweep):
            points=[c.value(t) for c in curves]
            faces.append(Part.Face(Part.makePolygon(points+[points[0]])))
    skin=Part.makeCompound(faces)
    skin.sewShape()
    assert len(skin.Shells)==1 and skin.Shells[0].isClosed()
    q=Part.makeSolid(skin.Shells[0])
    if q.Volume<0:q.reverse()
    q.check(True)
    assert abs(q.Volume/(sweep*(b*b-a*a)*thickness/2)-1)<.0001
    for i in range(12):
        t=sweep*(i+.5)/12
        c=v((a+b)*cos(t)/2,(a+b)*sin(t)/2,at(t)+thickness/2)
        assert q.isInside(c,1.e-6,False) and not q.isInside(c+thickness*Z,1.e-6,False)
    name='Wave washer' if waves else 'Split lock washer'
    return q,f'{name} M{nominal}, {bore:g} x {outside:g}, free H {height:g}',steel

def rolled_ridge(s):
    # Four ruled faces per turn. The bottom and top runouts finish flush
    # with the core. No coincident root cylinders or swept boolean cuts.
    p,l,r,R,c,y=(s[k] for k in ('pitch','length','minor','major','crest','lead'))
    r/=2
    R/=2
    flat=s['pilot']/2
    w=c/2+(R-r)/sqrt(3)
    start=.46*p
    slope=sqrt(2)-1
    end=l-.42*p
    turns=(end-start)/p
    assert turns>3 and w<.36*p
    def at(t):
        a=start+t*p
        def core(z):
            if flat:return flat+(r-flat)*min(1,max(0,(z-1.25*p)/(y-1.25*p)))
            return min(r,.025+z*slope)
        def pt(rad,z):
            return v(rad*cos(t*2*pi),rad*sin(t*2*pi),z)
        gain=min(1,(a-start)/(y-start),(end-a)/(.58*p))
        reach=max(0,gain)*(R-r)
        def tooth(dz):return pt(core(a+dz)+reach,a+dz)
        def root(z):return pt(core(z),z)
        return [root(a-w),tooth(-c/2),tooth(c/2),root(a+w),
                root(a+p-w),pt(flat or .025,0),pt(r,l)]
    faces=[]
    caps=[[],[]]
    def patch(u,b,pairs):
        steps=ceil((b-u)*24-1.e-7)
        params=np.linspace(u,b,steps+1).tolist()
        curves=[]
        for i,pts in enumerate(zip(*(at(t) for t in params))):
            curve=Part.BSplineCurve()
            curve.interpolate(Points=list(pts),Parameters=params)
            curves.append(curve)
        for i,j in pairs:
            a,c2=curves[i],curves[j]
            surface=Part.BSplineSurface()
            surface.buildFromPolesMultsKnots([a.getPoles(),c2.getPoles()],[2,2],
                a.getMultiplicities(),[0.,1.],a.getKnots(),False,False,1,a.Degree)
            faces.append(surface.toShape())
            if j in (5,6):caps[j-5].append(c2.toShape())
    # Use matching independent interpolants on shared boundaries.
    step=turns%1
    divs=sorted({0.,.5,round(step,10),1.})
    for n in range(ceil(turns)):
        for left,right in zip(divs,divs[1:]):
            u,b=n+left,n+right
            if b>turns+1.e-8:continue
            pairs=[(0,1),(1,2),(2,3),(3,4) if b<=turns-1+1.e-8 else (3,6)]
            if b<=1:pairs.append((0,5))
            patch(u,b,pairs)
    for rim in caps:faces.append(Part.Face(Part.Wire(rim)))
    skin=Part.makeCompound(faces)
    skin.sewShape()
    assert len(skin.Shells)==1 and skin.Shells[0].isClosed(),(len(faces),len(skin.Shells))
    q=Part.makeSolid(skin.Shells[0])
    if q.Volume<0:q.reverse()
    assert q.isValid()
    return q

def tapping_head(s):
    # Spherical crown and tangential shoulder roll. Bearing plane at z=length.
    l,k,rf,od,depth,m=(s[a] for a in ('length','height','crown','head','gauge','mouth'))
    R=od/2
    fillet=R*.22
    u=R-fillet
    w=sqrt((rf-fillet)**2-u*u)
    side=k-rf+w
    ax=v(u,0,l+side)
    center=(l+k-rf)*Z
    n=(ax-center)/(rf-fillet)
    a,b,c,d,e=Z*l,v(R,0,l),v(R,0,l+side),center+n*rf,Z*(l+k)
    edges=[Part.makeLine(a,b),Part.makeLine(b,c),Part.Arc(c,ax+(n+X).normalize()*fillet,d).toShape(),
           Part.Arc(d,center+(n+Z).normalize()*rf,e).toShape(),Part.makeLine(e,a)]
    head=Part.Face(Part.Wire(edges)).revolve(v(),Z,360)
    return cross_cut(head,l+k,rf,depth,m)

def cross_cut(head,apex,rf,depth,m):
    def cross(z,L,t):
        pts=[]
        for i in range(4):
            for x,y in ((L,-t),(L,t),(1.55*t,t),(t,1.55*t)):
                for j in range(i):x,y=-y,x
                pts.append(v(x,y,z))
        return Part.makePolygon(pts+[pts[0]])
    # Depth is the nominal penetration of a gauge. Wing rake, root relief,
    # slot width and drill bottom are estimates, not a PH driver specification.
    rim=apex-rf+sqrt(rf*rf-(m/2)**2)
    base=apex-depth
    tool=Part.makeLoft([cross(z,m/2+(z-rim)*.62,m*.105+(z-rim)*.05)
                        for z in (base,apex+.12)],True,True)
    q=head.cut(tool).cut(Part.makeCone(m*.151,0,m*.086,Z*base,-Z))
    assert q.isValid() and len(q.Solids)==1
    return q

def check_tapping(q,s):
    bb=q.optimalBoundingBox(False)
    p,l,r,R,y=(s[k] for k in ('pitch','length','minor','major','lead'))
    start=.46*p
    zero=v(bb.Center.x,bb.YMax,bb.Center.z)
    if 'seatDepth' in s:
        # Probe the 80 degree cone, not an arbitrary head bounding box.
        l=s['threadLength']
        for frac in (.12,.5,.86):
            d=frac*(s['head']-R)/2
            h=l+d/tan(s['angle']*pi/360)
            probe=zero-Y*h+X*(R/2+d)
            assert q.isInside(probe-.01*X,.00001,False)
            assert not q.isInside(probe+.01*X,.00001,False)
    assert q.isInside(zero-Y*(l+.1),.00001,False)
    assert not q.isInside(zero-Y*(l+s['height']-.4*s['gauge']),.00001,False)
    if s['pilot']:
        test=zero-Y*.04
        assert q.isInside(test+X*(s['pilot']/2-.02),.00001,False)
        assert not q.isInside(test+X*(s['pilot']/2+.02),.00001,False)
    else:assert not q.isInside(zero-Y*.1+X*.10,.00001,False)
    count=0
    for step in range(1,128):
        a=start+p*step/8
        if not y+.05*p<=a<=l-1.05*p:continue
        angle=pi*step/4
        normal=X*cos(angle)+Z*sin(angle)
        crest=zero-Y*a+normal*((r+R)/4)
        assert q.isInside(crest,.00001,False),(s,a,'ridge')
        assert not q.isInside(crest+.5*p*Y,.00001,False),(s,a,'valley')
        # Check the root toward the head. The previous valley may still
        # bridge the tapered lead even when the crest is already full.
        if step%8==0:
            for z,diam in ((a,R),(a+.5*p,r)):
                pt=zero-Y*z+normal*(diam/2)
                assert q.isInside(pt-.012*normal,.00001,False),(s,a,z,diam)
                assert not q.isInside(pt+.012*normal,.00001,False)
        count+=1
    assert count>=8
    return count

def trim_shape(s):
    # The thread ends k below the rim. The cap rises f above it.
    l=s['length']
    z=s['threadLength']
    r,R,rf=s['major']/2,s['head']/2,s['crown']
    slope=tan(s['angle']*pi/360)
    land=l-z-(R-r)/slope
    assert 0<land<.3
    a,b,c,d,e=Z*z,v(r,0,z),v(R,0,l-land),v(R,0,l),Z*(l+s['rise'])
    center=e-rf*Z
    edges=[Part.makeLine(t,u) for t,u in ((a,b),(b,c),(c,d),(e,a))]
    edges.insert(3,Part.Arc(d,center+((d-center).normalize()+Z).normalize()*rf,e).toShape())
    head=Part.Face(Part.Wire(edges)).revolve(v(),Z,360)
    head=cross_cut(head,e.z,rf,s['gauge'],s['mouth'])
    q=head.fuse(rolled_ridge(dict(s,length=z)))
    q.rotate(v(),X,90)
    assert q.isValid() and len(q.Solids)==1
    q.check(True)
    check_tapping(q,s)
    name='Raised countersunk B {nominal:g} x {length:g}, 80 deg, PH{drive}'.format(**s)
    return q,name+(' black' if s['black'] else ''),'#363839' if s['black'] else steel

def tapping_shape(s):
    shank=rolled_ridge(s)
    head=tapping_head(s)
    q=head.fuse(shank)
    q.rotate(v(),X,90)
    assert q.isValid() and len(q.Solids)==1
    q.check(True)
    check_tapping(q,s)
    name='Pan tapping screw {form} {nominal:g} x {length:g}, pitch {pitch:g}, PH{drive}'.format(**s)
    return q,name,steel

def e_clip_shape(s):
    # Opening toward -Y. Three groove contacts and two relieved quadrants.
    d,a,od,h=(s[k] for k in ('groove','throat','outside','thickness'))
    r=d/2
    R=od/2
    reach=R*.86
    def pt(rad,angle):
        return v(rad*cos(angle*pi/180),rad*sin(angle*pi/180),0)
    # Make the two jaws tangent to parallel datum planes at +/- a/2.
    # An arc tangent to the groove circle and a flared straight entry.
    b=.075*r
    x=a/2+b
    y=-sqrt((r+b)**2-x*x)
    center=v(x,y,0)
    jaw=center*r/(r+b)
    flare=21
    edge=center+pt(b,180+flare)
    direction=pt(1,270+flare)
    u=edge.dot(direction)
    tip=edge+direction*(sqrt(R*R-edge.dot(edge)+u*u)-u)
    p=[tip,edge,jaw,pt(r,6),pt(reach,9),pt(reach,73),pt(r,68)]
    mid=[None,center-X*b,pt(r,-6),None,pt(reach,43),None]
    edges=[]
    mirror=lambda t:v(-t.x,t.y,0)
    for sign in (1,-1):
        pts=[x if sign==1 else mirror(x) for x in p]
        for j,(u,w) in enumerate(zip(pts,pts[1:])):
            if sign<0:u,w=w,u
            via=mid[j]
            if via is None:edges.append(Part.makeLine(u,w))
            else:edges.append(Part.Arc(u,via if sign>0 else mirror(via),w).toShape())
    edges.append(Part.Arc(p[-1],Y*r,mirror(p[-1])).toShape())
    edges.append(Part.Arc(tip,Y*R,mirror(tip)).toShape())
    q=Part.Face(Part.Wire(Part.sortEdges(edges)[0])).extrude(h*Z)
    for radius,positions in ((.047*R,[tip]),(.043*R,p[3:])):
        corners=[e for e in q.Edges if e.BoundBox.ZLength>h-.001 and
                 any((e.CenterOfMass-h/2*Z-x).Length<.00001 for j in positions for x in (j,mirror(j)))]
        assert len(corners)==2*len(positions)
        q=q.makeFillet(radius,corners)
    q.check(True)
    assert not q.common(cyl(0,0,-1,r,h+2)).Solids
    for side in (-1,1):
        probe=v(side*a/2,y,h/2)
        assert q.isInside(probe+side*X*.005,.00001,False)
        assert not q.isInside(probe-side*X*.005,.00001,False)
    return q,f'E clip for {d:g} groove, throat {a:g}, thickness {h:g}','#81888a'

def cotter_shape(s):
    # Sweep semicircular stock around the INSIDE edge of the eye, with the
    # flats facing each other. Both neck bends are tangent to the eye circle.
    d,l,D,c,b,a,g=(s[k] for k in ('hole','length','shank','eyeWidth','eyeLength','extension','gap'))
    r=(D-g)/2
    eye=c/2-r
    offset=g/2
    h=b-c/2
    rho=(h*h+offset*offset-eye*eye)/(2*(eye-offset))
    assert rho>r and eye>offset
    neck=v(offset+rho,0,0)
    center=-h*Y
    contact=center+(neck-center)*(eye/(eye+rho))
    mid=neck+((contact-neck).normalize()-X).normalize()*rho
    arm=offset*X
    right=arm+(l+a)*Y
    left=-arm+l*Y
    mirror=lambda t:v(-t.x,t.y,0)
    path=Part.Wire([Part.makeLine(right,arm),Part.Arc(arm,mid,contact).toShape(),
                    Part.Arc(contact,center-Y*eye,mirror(contact)).toShape(),
                    Part.Arc(mirror(contact),mirror(mid),-arm).toShape(),Part.makeLine(-arm,left)])
    profile=Part.Wire([Part.Arc(right+r*Z,right+r*X,right-r*Z).toShape(),
                       Part.makeLine(right-r*Z,right+r*Z)])
    q=path.makePipeShell([profile],True,False)
    q.check(True)
    assert not q.isInside(center,.00001,False) and not q.isInside(Y*l*.5,.00001,False)
    assert q.isInside(Y*(l+.5*a)+X*.5*r,.00001,False)
    assert not q.isInside(Y*(l+.5*a)-X*.5*r,.00001,False)
    # Gauge the unspread legs, then move the plate into the loop.
    plate=Part.makeBox(2*c,l+a+1,2*c,v(-c,0,-c)).cut(cyl(0,-1,0,d/2,l+a+3,Y))
    assert not q.common(plate).Solids
    # Keep the gauge plane away from the eye equator and the tori seams.
    plate.translate(-.83*h*Y)
    assert q.common(plate).Volume>.01
    # The flats turn through a net half circle. The centroid of the half
    # round follows an additional pi * 4r/(3*pi) of arc in the bends.
    assert abs(q.Volume/((path.Length+4*r/3)*pi*r*r/2)-1)<1.e-6
    return q,f'Split cotter {d:g} x {l}, closed width {D:g}',steel

def formed_shape(s):
    if s['form']=='B':
        return spring_shape(**{k:s[k] for k in ('nominal','bore','outside','thickness','height','waves')})
    # Cylindrical bend with constant normal thickness and circular projected edges.
    a,b,t,h=(s[k] for k in ('bore','outside','thickness','height'))
    sag=h-t
    radius=((b/2)**2+sag*sag)/(2*sag)
    z0=sag-radius
    sheet=cyl(0,-b,z0,radius+t,2*b,Y).cut(cyl(0,-b-1,z0,radius,2*b+2,Y))
    # Short arcs at the trimmed bend improve STEP integral agreement.
    def disk(d):
        arc=Part.makeCylinder(d/2,h+2,-Z,Z,45)
        for angle in (45,90,180):
            other=arc.copy()
            other.rotate(v(),Z,angle)
            arc=arc.fuse(other)
        return arc
    q=disk(b).cut(disk(a)).common(sheet)
    q.check(True)
    return q,'Curved spring washer A{nominal}, {bore:g} x {outside:g}, free H {height:g}'.format(**s),steel

def check_formed(q,s):
    bb=q.optimalBoundingBox(False)
    origin=v(bb.Center.x,bb.Center.y,bb.ZMin)
    R=s['outside']/2
    r=s['bore']/2
    t=s['thickness']
    sag=s['height']-t
    curvature=(R*R+sag*sag)/(2*sag)
    assert abs(bb.ZLength-s['height'])<1.e-5
    for i in range(24):
        a=(i+.3)*pi/12
        for u in (.16,.84):
            rad=r+u*(R-r)
            x,y=rad*cos(a),rad*sin(a)
            if s['form']=='A':
                low,high=[sag-curvature+sqrt(c*c-x*x) for c in (curvature,curvature+t)]
            else:
                low=sag*(1-cos(a*s['waves']))/2
                high=low+t
            p=origin+v(x,y,0)
            assert q.isInside(p+Z*(low+.005),1.e-6,False) and not q.isInside(p+Z*(low-.005),1.e-6,False)
            assert q.isInside(p+Z*(high-.005),1.e-6,False) and not q.isInside(p+Z*(high+.005),1.e-6,False)
    return 48

def latch(d):
    # Installed trial coordinates. Z=0 is the back of the threaded fork.
    p=d['pin']/2
    b=d['strap']/2
    w=d['stock']
    A=36
    foot=A-d['arm']
    y=6.15
    # Riveted pin and its round-ended spring steel tab.
    tip=y-d['grip']
    peg=Part.makeCone(p-.45,p,.7,v(0,tip,A),Y).fuse(Part.makeCylinder(p,d['grip']-.7+w,v(0,tip+.7,A),Y))
    boss=Part.makeCylinder(3.85,d['height']-d['grip']-w,v(0,y+w,A),Y)
    boss=boss.makeFillet(.36,[e for e in boss.Edges if isinstance(e.Curve,Part.Circle) and e.Curve.Center.y>y+w+.5])
    peg=peg.fuse(boss)
    blade=Part.makeBox(2*b,w,d['gap'],v(-b,y,A-d['gap'])).fuse(
        Part.makeCylinder(b,w,v(0,y,A),Y)).removeSplitter()
    blade=blade.makeFillet(.65,[e for e in blade.Edges if abs(e.CenterOfMass.z-(A-d['gap']))<1e-5 and e.Length<w+.01])
    # Curled spring grips the cylindrical tail. Opening faces away from the tab.
    r=d['clipRadius']
    a=d['halfAngle']*pi/180
    def point(t,angle):
        return v(t*sin(angle),t*cos(angle),foot)
    c=[point(t,ang) for t,ang in [(r,-a),(r,a),(r+w,a),(r+w,-a)]]
    wire=Part.Wire([Part.Arc(c[0],point(r,0),c[1]).toShape(),Part.makeLine(c[1],c[2]),
                    Part.Arc(c[2],point(r+w,0),c[3]).toShape(),Part.makeLine(c[3],c[0])])
    clip=Part.Face(wire).extrude(d['clipWidth']*Z)
    # Rounded jog narrower than the tab. It clears the fork shoulder.
    jog=prism([(-2.6,u,t) for u,t in [(r,6.45),(r,7.65),(y,9.0),(y,12.5),
        (y+w,12.5),(y+w,8.71),(r+w,7.36),(r+w,6.45)]],5.2*X)
    jog=jog.makeFillet(.68,[e for e in jog.Edges if abs(e.Length-5.2)<1.e-5 and 7<e.CenterOfMass.z<10])
    q=clip.fuse(jog).fuse(blade).fuse(peg).removeSplitter()
    assert q.isValid() and len(q.Solids)==1
    return q,'Clutch fork pin and spring 6 x 24','#91a0a5'

def clevis(d):
    # Z runs from the tapped end to the virtual cone apex. The pin runs along Y.
    a,b,j,L,g,pin,shank,neck=[d[k] for k in ('body','pin','slot','apex','gap','axis','shank','neck')]
    web=pin-g
    head=Part.makeBox(a,a,L-neck,v(-a/2,-a/2,neck))
    head=head.common(Part.makeCone(a/2,a/2+L*sqrt(3),L,neck*Z))
    head=head.common(Part.makeCone(0,L*sqrt(3),L,L*Z,-Z))
    q=head.fuse(Part.makeCylinder(shank/2,neck))
    def circle(z,r):
        return [e for e in q.Edges if isinstance(e.Curve,Part.Circle)
            and abs(e.Curve.Center.z-z)<1e-6 and abs(e.Curve.Radius-r)<1e-6]
    q=q.makeFillet(.45,circle(neck,shank/2))
    q=q.makeChamfer(.4,circle(0,shank/2))
    slot=[(-j/2,L+1),(-j/2,web+1),(1-j/2,web),(j/2-1,web),(j/2,web+1),(j/2,L+1)]
    q=q.cut(prism([(-a,y,z) for y,z in slot],2*a*X))
    q=q.cut(Part.makeCylinder(b/2,2*a,v(0,-a,pin),Y))
    for sign in (-1,1):
        q=q.cut(Part.makeCone(b/2+d['face'],0,b/2+d['face'],v(0,sign*a/2,pin),-sign*Y))
    # Stop the tap inside a short estimated relief. Avoid cutting tangent
    # helix traces down the parallel inner faces of the open slot.
    diameter,p,minor=d['diameter'],d['pitch'],d['minor']
    end=d['fullThread']
    q=q.cut(Part.makeCylinder(diameter/2+.12,web-end+1,end*Z))
    tap=internal_tool(diameter,p,minor/2,web)
    tap=tap.common(Part.makeCylinder(diameter,3+end,-2*Z))
    q=q.cut(tap)
    q=q.cut(Part.makeCone(.54*diameter,0,.54*diameter))
    assert q.isValid() and len(q.Solids)==1
    return q,'Clutch cable fork G 6 x 24 M6','#b79e6b'

def check_fork(s,d):
    box=s.optimalBoundingBox(False)
    q=s.copy()
    q.translate(v(-box.Center.x,-box.Center.y,-box.ZMin))
    ears=[f for f in q.Faces if isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Axis.y)>.99999]
    assert len(ears)==2
    for f in ears:
        assert abs(f.Surface.Center.z-d['axis'])<1.e-5 and abs(f.Surface.Radius-d['pin']/2)<1.e-5
    gauges=[]
    for size in (d['pin'],d['pin']+.1):
        gauge=Part.makeCylinder(size/2,20,v(0,-10,d['axis']),Y)
        gauges.append(q.common(gauge).Volume)
    for size in (d['slot'],d['slot']+.1):
        gauge=Part.makeBox(8,size,10,v(-4,-size/2,19))
        gauges.append(q.common(gauge).Volume)
    assert max(gauges[0::2])<1.e-5 and min(gauges[1::2])>1,gauges
    assert abs(box.ZLength-(d['apex']-d['slot']/2/sqrt(3)))<1.e-5
    samples=check_thread(q,6,1,d['fullThread'],d['minor'],d['fullThread']*.5*Z)
    return dict(gauges=gauges,leadSamples=samples)

def shape(item):
    spec=item['dimensions']
    title=item['group']
    if title in ('SplitRings','WaveRings'):return spring_shape(**spec)
    if title=='ToothedWashers':return teeth_shape(spec)
    if title=='FormedWashers':return formed_shape(spec)
    if title=='SignalLamps':return lamp_shape(spec)
    if title=='RoadLamps':return road_shape(spec)
    if title=='Cotters':return cotter_shape(spec)
    if title=='Retainers':return e_clip_shape(spec)
    if title=='PanelScrews':return tapping_shape(spec)
    if title=='TrimScrews':return trim_shape(spec)
    if title in ('EngineStuds','RepairStuds'):return stud_shape(spec)
    if title=='MachineScrews':return machine_shape(spec,tapping_head,steel)
    if title=='SocketHeads':return socket_shape(**spec)
    if title in ('MainJournals','RodShells'):
        from carrier import plain
        return plain.shell(spec)
    if title in ('ServiceRubber','MatStock'):
        h=spec['height']
        if 'length' in spec:
            l,w=spec['length'],spec['width']
            q=Part.makeBox(l,w,h,v(-l/2,-w/2,0))
            if title=='MatStock':return q,'Damping sheet 1000 x 500 x 2.6 / uncut PET stock','#474b50'
            return q.cut(cyl(0,0,-1,spec['bore']/2,h+2)),'Headlamp washer pump pad 25 x 20 x 2','#41494d'
        a,b=spec['bore']/2,spec['outside']/2
        q=cyl(0,0,0,b,h).cut(cyl(0,0,-1,a,h+2))
        q=q.makeFillet(spec['edge'],[e for e in q.Edges if isinstance(e.Curve,Part.Circle)])
        if spec['outside']==10:return q,'Radio rubber washer 10 x 3.8 x 4','#485056'
        return q,'Oil passage seal 26 x 19.5 x 8.5','#966343'
    if title=='RearSupport':
        import sway_bush
        return sway_bush.make(spec)
    if title=='AxleHardware':
        from axle_hardware import joint_screw,castellated
        return joint_screw(spec) if 'drive' in spec else castellated(spec,internal_tool)
    if title=='LocatingPins':
        from locating import pin
        return pin(spec)
    if title=='CompressionRings':
        from carrier import ring_parts
        return ring_parts.compression(spec)
    if title=='ClevisForks':return latch(spec) if 'clipRadius' in spec else clevis(spec)
    if title=='WoodruffKeys':
        w,h,d=spec['width'],spec['height'],spec['cutter']
        x=sqrt(h*(d-h))
        a,b=v(-x,0,h),v(x,0,h)
        face=Part.Face(Part.Wire([Part.Arc(a,v(),b).toShape(),Part.makeLine(b,a)]))
        return face.extrude(w*Y),f'Woodruff key {w} x {h} D{d}',steel
    if title=='HoseStock':
        a,b,h=spec['bore'],spec['outside'],spec['sample']
        q=Part.makeCylinder(b/2,h).cut(Part.makeCylinder(a/2,h+2,-Z))
        color={'Vent tube trial':'#c79f72','PVC overflow':'#9bafa7','Fuel':'#393838'}.get(spec['usage'],'#485059')
        return q,spec['usage']+f' section {a:g} ID x {b:g} OD',color
    if title=='Pins':return pin_shape(**spec)
    if title=='ShaftSeals':return shaft_seal(**spec)
    if title in ('HexNuts','DriveNuts'):return nut_shape(**spec)
    if title=='HexBolts':
        q=bolt_shape(**spec)
        d,l,p,k=map(spec.get,('diameter','length','pitch','height'))
        name=f'Hex bolt M{d} x {p:g}, {l} long, AF {spec["flats"]}'
        assert abs(q.optimalBoundingBox(False).YLength-l-k)<1.e-5
        return q,name,steel
    bore=spec['bore']
    if title in ('ORings','KitRings'):
        c=spec['section']
        q=Part.makeTorus((bore+c)/2,c/2)
        ideal=pi**2*(bore+c)*c*c/4
        name=f'O-ring {bore:g} ID x {c:g} section'
        color='#a33e31' if title=='KitRings' and bore==23.5 else '#4a4743'
    else:
        d,h=spec['outside'],spec['height']
        q=cyl(0,0,0,d/2,h).cut(cyl(0,0,-1,bore/2,h+2))
        ideal=pi*(d*d-bore*bore)*h/4
        name=('Washer' if title in ('WideWashers','Washers') else 'Seal')+f' {bore:g} x {d:g} x {h:g}'
        color=steel if title in ('WideWashers','Washers') or d>90 else '#bd8864'
        if title=='WideWashers':name='Wide washer'+name[6:]
        if title=='CylinderRings':
            name=f"Cylinder {spec['location']} seal {bore:g} x {d:g} x {h:g}"
            color='#aab2b7'
        if title=='CarrierRings':
            name=f'Differential adjusting ring {h:.2f} mm, trial OD {d:g}'
            color=steel
        if title=='EndFloat':
            name=f'End float shim {bore:g} x {d:g} x {h:.2f}'
            color=steel
    assert abs(q.Volume-ideal)<1.e-5
    return q,name,color

def layout(items):
    # Shelf packing with an explicit gap. Identical nominal parts remain separate.
    packed=[]
    cache={}
    for key,item in items:
        if item['group'] in ('DriveNuts','PanelScrews','TrimScrews','MachineScrews','ToothedWashers','EngineStuds','RepairStuds','ClevisForks'):
            signature=json.dumps(item['dimensions'])
            if signature not in cache:cache[signature]=shape(item)
            q,name,color=cache[signature]
            q=q.copy()
            print(key,name,flush=True)
        else:q,name,color=shape(item)
        assert len(q.Solids)==1 and q.isValid() and q.Volume>0,key
        b=q.optimalBoundingBox(False)
        packed.append((key,item,q,name,color,b))
    packed.sort(key=lambda row:(-row[-1].YLength,row[0]))
    area=sum((b.XLength+6)*(b.YLength+6) for *_,b in packed)
    width=max(sqrt(area*1.6),max(b.XLength for *_,b in packed))
    x=y=height=0
    for key,item,q,name,color,b in packed:
        if x and x+b.XLength>width:
            y-=height+6
            x=height=0
        # Keep a single blank at its drawing origin. A solitary STEP product
        # has no parent assembly occurrence to carry a layout translation.
        if item['group'] not in ('MatStock','RearSupport'):q.translate(v(x-b.XMin,y-b.YMax,-b.Center.z))
        x+=b.XLength+6
        height=max(height,b.YLength)
        yield key,item,q,name,color

def build(title,items):
    if title in ('RearBearing','GeneratorBearings','CarrierBearings','RadialSeals','OilControl','RingPack','MainSets'):
        from carrier import export_bearings
        return export_bearings(title,items)
    doc=App.newDocument(title)
    result={}
    for k,item,q,name,color in layout(items):
        obj=doc.addObject('Part::Feature',k)
        obj.Label=k+'  '+name
        obj.Shape=q
        for key,val in dict(PartNumberPET=item['number'],Tracker=' '.join(item['rows']),DisplayColor=color,
                            CADCategory='image reference CAD',EvidencePath='cad/catalog/README.md',
                            DimensionsMM=json.dumps(item['dimensions'])).items():
            obj.addProperty('App::PropertyString',key,'Open914')
            setattr(obj,key,val)
        lin,ang=(.035,.35) if title in ('EngineStuds','RepairStuds') else (.015,.16)
        mesh=MeshPart.meshFromShape(Shape=q,LinearDeflection=lin,AngularDeflection=ang,Relative=False)
        assert mesh.isSolid(),k
        verts,faces=mesh.Topology
        np.savez(stage/(k+'.npz'),v=np.asarray(verts),f=np.array(faces,dtype=np.int32))
        bb=q.optimalBoundingBox(False)
        result[k]=dict(**item,name=name,color=color,volume=q.Volume,
                       lo=[bb.XMin,bb.YMin,bb.ZMin],hi=[bb.XMax,bb.YMax,bb.ZMax])
    doc.recompute()
    native=here/(title+'.FCStd')
    doc.saveAs(str(native))
    def compare(path,key,a,b,dv,dc):
        if title in ('HexNuts','DriveNuts'):
            spec=result[key]['dimensions']
            result[key]['leadSamples']=check_thread(b,spec['diameter'],spec['pitch'],spec['height'],spec['minor'])
        if title in ('MainJournals','RodShells'):
            from carrier import plain
            result[key]['checks']=plain.check_shell(b,result[key]['dimensions'])
            if title=='MainJournals':result[key]['difference']=plain.compare_shell(a,b)
        if title=='ServiceRubber':
            d=result[key]['dimensions']
            b.check(True)
            sizes=sorted(set(round(2*f.Surface.Radius,6) for f in b.Faces if isinstance(f.Surface,Part.Cylinder)))
            assert d['bore'] in sizes
            if 'outside' in d:assert d['outside'] in sizes
            bb=b.optimalBoundingBox(False)
            g=cyl(bb.Center.x,bb.Center.y,bb.ZMin-1,d['bore']/2,d['height']+2)
            assert b.distToShape(g)[0]<1.e-6 and not b.common(g).Solids
            result[key]['gauges']=sizes
        if title=='RearSupport':
            import sway_bush
            result[key]['checks']=sway_bush.audit(b,result[key]['dimensions'])
        if title=='AxleHardware':
            from axle_hardware import audit
            result[key]['checks']=audit(b,result[key]['dimensions'],check_thread)
            if 'slots' in result[key]['dimensions']:
                delta=[x.cut(y) for x,y in ((a,b),(b,a))]
                assert all(q.isValid() and not q.Solids for q in delta)
                result[key]['difference']=[len(q.Solids) for q in delta]
        if title=='LocatingPins':
            from locating import measure
            result[key]['checks']=measure(b,result[key]['dimensions'])
        if title=='CompressionRings':
            from carrier import ring_parts
            result[key]['measuredGap']=ring_parts.check_compression(b,result[key]['dimensions'])
        if title=='ClevisForks':
            d=result[key]['dimensions']
            if 'clipRadius' in d:
                b.check(True)
                assert any(isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-d['pin']/2)<1.e-6
                    and abs(f.Surface.Axis.y)>.99999 for f in b.Faces)
            else:result[key]['checks']=check_fork(b,d)
        if title=='WoodruffKeys':
            d=result[key]['dimensions']
            arc,=[f.Surface for f in b.Faces if isinstance(f.Surface,Part.Cylinder)]
            assert abs(arc.Radius*2-d['cutter'])<1.e-6 and abs(arc.Axis.y)>.999999
            assert abs(b.optimalBoundingBox(False).XLength-d['chord'])<.005
            result[key]['stepRadius']=arc.Radius
        if title=='HoseStock':
            d=result[key]['dimensions']
            sizes=sorted(2*f.Surface.Radius for f in b.Faces if isinstance(f.Surface,Part.Cylinder))
            assert len(sizes)==2 and max(abs(i-j) for i,j in zip(sizes,[d['bore'],d['outside']]))<.00001
            result[key]['stepDiameters']=sizes
        if title=='ToothedWashers':
            result[key]['checkedTeeth']=check_teeth(b,result[key]['dimensions'])
        if title=='FormedWashers':
            result[key]['sections']=check_formed(b,result[key]['dimensions'])
        if title in ('EngineStuds','RepairStuds'):
            result[key]['profileSamples']=check_stud(b,result[key]['dimensions'])
        if title=='MachineScrews':
            result[key]['profileSamples']=check_machine(b,result[key]['dimensions'])
        if title=='SignalLamps':check_lamp(b,result[key]['dimensions'])
        if title=='RoadLamps':check_road(b,result[key]['dimensions'])
        if title in ('PanelScrews','TrimScrews'):
            result[key]['leadSamples']=check_tapping(b,result[key]['dimensions'])
        result[key]['exchange']=[dv,dc]
        return False
    export_checked(here/(title+'.step'),doc.Objects,compare)
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(native))
    assert len(doc.Objects)==len(result)
    for o in doc.Objects:
        assert o.Shape.isValid() and len(o.Shape.Solids)==1
        assert abs(o.Shape.Volume-result[o.Name]['volume'])<1.e-5
    App.closeDocument(doc.Name)
    for a,b in itertools.combinations(result.values(),2):
        assert max(max(u-v,w-z) for u,v,w,z in zip(a['lo'],b['hi'],b['lo'],a['hi']))>5.99
    save(here/(title+'.json'),result)

if __name__=='__main__':
    data=register()
    for title in sys.argv[1:] or sorted({item['group'] for item in data.values()}):
        print(title,flush=True)
        build(title,[(k,i) for k,i in data.items() if i['group']==title])
