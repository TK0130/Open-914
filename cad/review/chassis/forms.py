"""Shared geometric construction and independent STEP checks for the review parts."""
from pathlib import Path
import sys, math, json, itertools
import FreeCAD as App
import Part, Import, MeshPart
from math import sin, cos, pi, sqrt
here=Path(__file__).resolve().parent
root=here.parents[2]
build=root/'build'
build.mkdir(exist_ok=True)
sys.path.insert(0,str(root/'cad'))
from body_tools import *
V=v
O=V()
def unit(a):return a/a.Length
def moved(a,d):
    b=a.copy();b.translate(d);return b
def spun(a,ax,angle,c=O):
    b=a.copy();b.rotate(c,ax,angle);return b
def line(p,q):return Part.makeLine(p,q)
def arc(p,q,r):return Part.Arc(p,q,r).toShape()
def outline(pts,radii):
    # Tangent arcs and straight runs in any planar polygon.
    q=[]
    for i,p in enumerate(pts):
        r=radii[i] if isinstance(radii,(tuple,list)) else radii
        if r==0:q.append((p,p,None));continue
        a,b=unit(pts[i-1]-p),unit(pts[(i+1)%len(pts)]-p)
        h=a.getAngle(b)/2
        d=r/math.tan(h)
        q.append((p+a*d,p+b*d,p+unit(a+b)*r*(1/sin(h)-1)))
    es=[]
    for i,(a,b,c) in enumerate(q):
        if (a-q[i-1][1]).Length>1e-6:es.append(line(q[i-1][1],a))
        if c is not None:es.append(arc(a,c,b))
    return Part.Wire(es)
def profile(pts,r,vec):
    return Part.Face(outline(pts,r)).extrude(vec)
def rect(w,h,r,z,x=0,y=0):
    return outline([V(x+u*w/2,y+k*h/2,z) for u,k in [(-1,-1),(1,-1),(1,1),(-1,1)]],r)
def loft(rows,ruled=True):return Part.makeLoft([rect(*a) for a in rows],True,ruled)
def slab(w,h,r,z,d,x=0,y=0):return Part.Face(rect(w,h,r,z,x,y)).extrude(Z*d)
def lathe(p,r=0):
    return Part.Face(outline([V(x,0,z) for x,z in p],r)).revolve(O,Z,360)
def hexagon(af,z,h):
    return prism([(af/sqrt(3)*cos(i*pi/3),af/sqrt(3)*sin(i*pi/3),z) for i in range(6)],h*Z)
def edge_round(s,r,select):
    return s.makeFillet(r,[e for e in s.Edges if select(e)])
def strip(pts,axis,t,rad):
    # Sheet swept along axis, paired radii result from offsets either side of the neutral path.
    n=unit(axis)
    side=[];rd=[]
    for k in [1,-1]:
        q=[];rr=[]
        for i,p in enumerate(pts):
            a=unit(p-pts[i-1]) if i else unit(pts[1]-p)
            b=unit(pts[i+1]-p) if i+1<len(pts) else a
            s=n.cross(a+b)/(1+a.dot(b))
            q.append(p+s*(t*k/2))
            rr.append(0 if i in (0,len(pts)-1) else rad-k*math.copysign(t/2,a.cross(b).dot(n)))
        side+=q[::k];rd+=rr[::k]
    return profile(side,rd,axis)
def verify(s,key):
    assert len(s.Solids)==1 and s.isValid() and s.Volume>0,(key,len(s.Solids),s.isValid(),s.Volume)
    return s.Solids[0]
def clear(a,b,tag):
    if a.BoundBox.intersect(b.BoundBox):
        d=a.common(b).Volume
        assert abs(d)<.01,(tag,d)
def export(group,objects,notes=None):
    doc=App.newDocument('Review'+group)
    manifest=[];mesh=[];out=[]
    for key,shape,offset,color in objects:
        q=verify(shape.removeSplitter(),key)
        for p in out:clear(q,p.Shape,(key,p.Name))
        original=index[key]
        ob=doc.addObject('Part::Feature',key)
        ob.Label=key+'  '+original['name']
        ob.Shape=q
        for k,val in {'Tracker':original['row'],'Evidence':original['reference'],'Maturity':'Photo study / unmeasured','Frame':group+' local','Status':'For review only'}.items():
            ob.addProperty('App::PropertyString',k,'Open914');setattr(ob,k,val)
        out.append(ob)
        bounds=q.optimalBoundingBox(False)
        size=[round(j,3) for j in (bounds.XLength,bounds.YLength,bounds.ZLength)]
        print(key,size,round(q.Volume,2),flush=True)
        manifest.append(dict(key=key,group=group,row=original['row'],name=original['name'],size_mm=size,volume_mm3=round(q.Volume,3)))
        m=MeshPart.meshFromShape(Shape=q,LinearDeflection=.04,AngularDeflection=.14,Relative=False)
        vs,fs=m.Topology
        mesh.append([key,original['name'],color,[[round(c,5) for c in p] for p in vs],fs,list(offset)])
    doc.recompute()
    d=here/group;d.mkdir(exist_ok=True)
    doc.saveAs(str(d/(group+'.FCStd')))
    export_checked(d/(group+'.step'),out)
    App.closeDocument(doc.Name)
    doc=App.openDocument(str(d/(group+'.FCStd')))
    for row in manifest:
        q=verify(doc.getObject(row['key']).Shape,row['key'])
        assert abs(q.Volume-row['volume_mm3'])<.002
    App.closeDocument(doc.Name)
    (d/'check.json').write_text(json.dumps(dict(parts=manifest,checks=notes or {}),indent=2)+'\n')
    (build/(group+'-review.json')).write_text(json.dumps(mesh))
index={r['key']:r for p in (root/'cad').glob('*manifest.json') for r in json.loads(p.read_text())}
steel='#89a5b1';dark='#415c69';zinc='#d1b388';rubber='#253843';alloy='#b6bfc1'

def drawn(w,h,a,b,start,end,r):
    front=prism([(x,-h,z) for x,z in [(-w/2,start),(w/2,start),(a/2,end),(-a/2,end)]],2*h*Y)
    side=prism([(-w,y,z) for y,z in [(-h/2,start),(h/2,start),(b/2,end),(-b/2,end)]],2*w*X)
    return edge_round(front.common(side),r,lambda e:e.BoundBox.ZLength>abs(end-start)*.9)

