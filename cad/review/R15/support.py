"""One-part review of PET 801-15/23. Run with FreeCAD's Python from repo root."""
from pathlib import Path
import math, json, sys
import FreeCAD as App
import Part, Import
V=App.Vector
here=Path(__file__).resolve().parent
tmp=here.parents[2]/'build'
tmp.mkdir(exist_ok=True)
X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1)
t=1.0                       # provisional, normalized with all dimensions below
def unit(p): return p/p.Length
def avg(q): return sum(q,V())/len(q)
def normal(q): return unit((q[1]-q[0]).cross(q[2]-q[0]))
def perp(v,e): return unit(v-e*v.dot(e))
def project(p,o,n):return p-(p-o).dot(n)*n
def line(a,b):return Part.makeLine(a,b)
def arc(a,b,c):return Part.Arc(a,b,c).toShape()
def sheet(q,corner=0):
    n=normal(q)
    assert max(abs((p-q[0]).dot(n)) for p in q)<1e-6
    s=Part.Face(Part.makePolygon(q+[q[0]])).extrude(t*n)
    s.translate(-.5*t*n)
    if corner:
        edges=[e for e in s.Edges if abs(e.tangentAt(0).dot(n))>.99999 and
               min((e.CenterOfMass-v).Length for v in q[2:])<.01]
        s=s.makeFillet(corner,edges)
    return s
def clip(q,p,n):
    out=[]
    for a,b in zip(q,q[1:]+q[:1]):
        da,db=(a-p).dot(n),(b-p).dot(n)
        if da>=0:out.append(a)
        if da*db<0:out.append(a+(b-a)*da/(da-db))
    return out
def cylinder_bend(c,a,b,length):
    r=a.Length
    mid=unit(a+b)
    def track(k):
        return (c+k*unit(a),c+k*mid,c+k*unit(b))
    i,j,k=track(r-t/2)
    u,v,w=track(r+t/2)
    return Part.Face(Part.Wire([arc(i,j,k),line(k,w),arc(w,v,u),line(u,i)])).extrude(length)
# Local x follows the long tray edge. The inboard web slopes outward as it descends.
A=V();B=180*X;C=V(39,80.56,-152);D=V(156.5,89*.53,-89)
E=V(-37.8,136,0);G=V(203.4,104,0)
F=project(V(21.6,145,-153.5),A,normal([A,C,E]))
H=project(V(174.6,108,-79),B,normal([B,D,G]))
panels={'web':[A,B,D,C],'deep':[A,C,F,E],'short':[B,G,H,D]}
flats={key:q[:] for key,q in panels.items()}
bends=[]
def fold(name,a,b,target,rad,first,last,profile=None):
    e=unit(b-a)
    u=perp(avg(panels[name])-a,e)
    v=perp(avg(panels[target])-a,e) if profile is None else perp(target,e)
    phi=u.getAngle(v)
    inset=rad/math.tan(phi/2)
    def crop(key,w):
        flats[key]=clip(flats[key],a+w*inset,w)
    crop(name,u)
    if profile is None:crop(target,v)
    center=a+unit(u+v)*rad/math.sin(phi/2)
    bends.append((name,a,b,u,v,inset,center,first,last,profile,target))
# Bend radii measured to the neutral plane. Ends leave tool relief between returns.
fold('web',A,C,'deep',3.3,3.5,4)
fold('web',B,D,'short',3.3,4,7)
fold('web',A,B,-Y+.16*Z,2.6,8,5,[(8,14),(53,26),(132,26),(175,14)])
L=(D-C).Length
fold('web',C,D,V(0,5,-23),5,4,8,[(-3,15.5),(18,28.5),(L-13,25.5)])
fold('deep',A,E,V(-1,0,0),2.6,5,4,[(5,15),((E-A).Length-4,14)])
fold('deep',E,F,-X-.6*Y,2.4,5,4,[(5,7),((F-E).Length-4,7)])
fold('deep',C,F,V(-10,1,-9),2.4,14,4,[(14,12),((F-C).Length-4,12)])
fold('short',B,G,X,2.5,10,2,[(10,12),((G-B).Length-2,12)])
fold('short',D,H,V(-12,0,-6),2.5,16,2,[(19,12),((H-D).Length-2,12)])
# The side emboss is revolved from a constant-thickness section, with a flat pierced annulus.
n=normal(panels['deep'])
if n.x>0:n=-n
O=project(V(-1,86.3,-60.6),A,n)
def emboss():
    r=unit(C-A)
    def p(x,z):return O+x*r+z*n
    a=math.sqrt(.5)
    # Two tangent quarter bends on each surface, 4.4 rise, with a short axial wall.
    edges=[line(p(43,.5),p(41,.5)),arc(p(41,.5),p(41-1.5*a,2-1.5*a),p(39.5,2)),
           line(p(39.5,2),p(39.5,2.4)),arc(p(39.5,2.4),p(37+2.5*a,2.4+2.5*a),p(37,4.9)),
           line(p(37,4.9),p(34,4.9)),line(p(34,4.9),p(34,3.9)),line(p(34,3.9),p(37,3.9)),
           arc(p(37,3.9),p(37+1.5*a,2.4+1.5*a),p(38.5,2.4)),line(p(38.5,2.4),p(38.5,2)),
           arc(p(38.5,2),p(41-2.5*a,2-2.5*a),p(41,-.5)),line(p(41,-.5),p(43,-.5)),line(p(43,-.5),p(43,.5))]
    return Part.Face(Part.Wire(edges)).revolve(O,n,360)
pieces=[]
for name,q in flats.items():
    s=sheet(q)
    if name=='deep':
        print('collar clearances', [round(Part.makeLine(a,b).distToShape(Part.Vertex(O))[0],2) for a,b in zip(q,q[1:]+q[:1])])
        s=s.cut(Part.makeCylinder(42,12,O-6*n,n)).fuse(emboss()).removeSplitter()
    pieces.append(s)
P=V(86.5,-15,2.4)
for name,a,b,u,v,d,center,start,end,profile,target in bends:
    e=unit(b-a)
    lo,hi=start,(b-a).Length-end
    for key,w in [(name,u)]+([] if profile else [(target,v)]):
        contact=[(p-a).dot(e) for p in flats[key] if abs((p-a).dot(w)-d)<1.e-5]
        assert len(contact)==2
        lo=max(lo,min(contact)+.05)
        hi=min(hi,max(contact)-.05)
    pieces.append(cylinder_bend(center+lo*e,a+d*u-center,a+d*v-center,(hi-lo)*e))
    if profile:
        if a!=C or b!=D:
            profile[0]=(lo,profile[0][1]);profile[-1]=(hi,profile[-1][1])
        q=[a+hi*e+d*v,a+lo*e+d*v]+[a+i*e+j*v for i,j in profile]
        pieces.append(sheet(q,1.6))
for i,s in enumerate(pieces):
    assert s.isValid() and len(s.Solids)==1,(i,s.Volume)
    for j,b in enumerate(pieces[:i]):
        if b.BoundBox.intersect(s.BoundBox):
            vol=s.common(b).Volume
            assert vol<.001,(i,j,vol)
part=pieces[0].multiFuse(pieces[1:]).removeSplitter()
assert part.isValid() and len(part.Solids)==1,(len(part.Solids),part.isValid())
part=part.cut(Part.makeCylinder(6.2,10,P-5*unit(Z+.16*Y),unit(Z+.16*Y)))
# Half-round bend relief where the short cheek, foot and body meet.
for pt,r in [(D,6.5),(C,3.8)]:
    part=part.cut(Part.makeSphere(r,pt))
assert len(part.Solids)==1
part=part.removeSplitter().Solids[0]
scale=260/part.BoundBox.XLength
part.scale(scale)
# GRV photo. Coordinates in mm along and down the developed plane, from virtual A.
hole_points=[(47.5,13.5),(124,13.5),(30,64),(75,51)]
down=unit(V(0,.53,-1))
web_axis=X.cross(down)
for x,h in hole_points:
    pt=x*X+h*down
    before=part.Volume
    part=part.cut(Part.makeCylinder(2,8,pt-4*web_axis,web_axis))
    assert abs(before-part.Volume-math.pi*4*scale*t)<.0001
assert len(part.Solids)==1
part=part.Solids[0]
print(part.BoundBox,'scale',scale,'volume',part.Volume,'valid',part.isValid(),len(part.Faces),flush=True)
assert part.isValid() and len(part.Solids)==1
# Export the isolated review candidate. Keep the current assembly unchanged.
doc=App.newDocument('R15Review')
obj=doc.addObject('Part::Feature','R15')
obj.Label='R15  Battery tray support'
obj.Shape=part
for k,val in {'PartNumber':'914 501 073 10','CatalogRow':'P298-55 / P298-56 (GRV photo)','Status':'Photo reconstruction for review only','Source':'JP 1682700200 form, GRV web holes','Coordinates':'Local to upper bend, independent of rear.FCStd'}.items():
    obj.addProperty('App::PropertyString',k,'Identification')
    setattr(obj,k,val)
for k,val in {'WebBore':4,'StockThickness':t*scale,'SideOpening':68*scale,'FlangeBore':12.4*scale,'FormRise':4.4*scale,'ScaleReference':260}.items():
    obj.addProperty('App::PropertyLength',k,'Study')
    setattr(obj,k,val);obj.setEditorMode(k,1)
doc.recompute()
native=here/'R15.FCStd'
step=here/'R15.step'
doc.saveAs(str(native))
Import.export([obj],str(step))
App.closeDocument(doc.Name)
doc=App.openDocument(str(native))
def check(shape):
    assert shape.isValid() and len(shape.Solids)==1 and shape.Volume>0
    shape=shape.Solids[0]
    assert abs(shape.Volume-part.Volume)<.1 and (shape.CenterOfMass-part.CenterOfMass).Length<.001
    assert abs(shape.BoundBox.XLength-260)<.01
    assert sum(isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-2)<.001 and
               abs(f.Surface.Axis.dot(web_axis))>.99999 for f in shape.Faces)==4
    for p,z,r in [(P,unit(Z+.16*Y),6.2),(O,n,34)]:
        gage=Part.makeCylinder(r*scale-.01,14,p*scale-z*6,z)
        assert shape.common(gage).Volume<.001
        assert any(isinstance(f.Surface,Part.Cylinder) and abs(f.Surface.Radius-r*scale)<.001 and
                   abs(f.Surface.Axis.dot(z))>.99999 for f in shape.Faces)
check(doc.getObject('R15').Shape);check(Part.read(str(step)))
print('Native and STEP checks passed.')
def mesh(s):
    import MeshPart
    m=MeshPart.meshFromShape(Shape=s,LinearDeflection=.035,AngularDeflection=.095,Relative=False)
    v,f=m.Topology
    return [[[round(c,5) for c in p] for p in v],f]
def geo():
    v,f=mesh(part)
    print(len(v),len(f))
    return {'v':v,'f':f,'scale':scale,'mm3':part.Volume,'landmarks':[[k*scale for k in p] for p in [A,B,C,D,E,F,G,H,P,O+4.4*n]],'extents':[part.BoundBox.XLength,part.BoundBox.YLength,part.BoundBox.ZLength]}
(tmp/'r15-geo.json').write_text(json.dumps(geo()))

