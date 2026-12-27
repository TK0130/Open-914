"""FreeCAD Python. Build independent review trays in millimetres, never vehicle placements."""
from records import *
from math import pi, sqrt, cos, sin, ceil
import itertools, sys
sys.path.insert(0,str(here.parent))
from body_tools import App, Part, v, X, Y, Z, cyl, prism, export_checked
import MeshPart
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

def check_thread(q,d,p,h,minor):
    center=q.optimalBoundingBox(False).Center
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

def nut_shape(diameter,pitch,flats,height,minor):
    # Right hand basic metric internal profile. Each flank spans 5/16 pitch.
    d,p,f,h=diameter,pitch,flats,height
    r=minor/2
    a=f/sqrt(3)
    q=prism([(a*cos(i*pi/3),a*sin(i*pi/3),0) for i in range(6)],h*Z)
    for z,axis in [(0,Z),(h,-Z)]:
        q=q.common(Part.makeCone(f*.455,f*.455+h*sqrt(3),h,z*Z,axis))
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

def shape(item):
    spec=item['dimensions']
    title=item['group']
    if title in ('SplitRings','WaveRings'):return spring_shape(**spec)
    if title=='SocketHeads':return socket_shape(**spec)
    if title=='Pins':return pin_shape(**spec)
    if title=='ShaftSeals':return shaft_seal(**spec)
    if title=='HexNuts':return nut_shape(**spec)
    if title=='HexBolts':
        q=bolt_shape(**spec)
        d,l,p,k=map(spec.get,('diameter','length','pitch','height'))
        name=f'Hex bolt M{d} x {p:g}, {l} long, AF {spec["flats"]}'
        assert abs(q.optimalBoundingBox(False).YLength-l-k)<1.e-5
        return q,name,steel
    bore=spec['bore']
    if title=='ORings':
        c=spec['section']
        q=Part.makeTorus((bore+c)/2,c/2)
        ideal=pi**2*(bore+c)*c*c/4
        name=f'O-ring {bore:g} ID x {c:g} section'
        color='#4a4743'
    else:
        d,h=spec['outside'],spec['height']
        q=cyl(0,0,0,d/2,h).cut(cyl(0,0,-1,bore/2,h+2))
        ideal=pi*(d*d-bore*bore)*h/4
        name=('Washer' if title=='Washers' else 'Seal')+f' {bore:g} x {d:g} x {h:g}'
        color=steel if title=='Washers' or d>90 else '#bd8864'
        if title=='EndFloat':
            name=f'End float shim {bore:g} x {d:g} x {h:.2f}'
            color=steel
    assert abs(q.Volume-ideal)<1.e-5
    return q,name,color

def layout(items):
    # Shelf packing with an explicit gap. Identical nominal parts remain separate.
    packed=[]
    for key,item in items:
        q,name,color=shape(item)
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
        q.translate(v(x-b.XMin,y-b.YMax,-b.Center.z))
        x+=b.XLength+6
        height=max(height,b.YLength)
        yield key,item,q,name,color

def build(title,items):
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
        mesh=MeshPart.meshFromShape(Shape=q,LinearDeflection=.015,AngularDeflection=.16,Relative=False)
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
        if title=='HexNuts':
            spec=result[key]['dimensions']
            result[key]['leadSamples']=check_thread(b,spec['diameter'],spec['pitch'],spec['height'],spec['minor'])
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
