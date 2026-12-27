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
    neck=cyl(0,0,-run+lead if run==l else -l+lead,d/2,run-lead)
    if run<l:neck=neck.fuse(cyl(0,0,-l+run,d/2,l-run))
    q=head.fuse(neck).fuse(Part.makeCone(d/2-lead,d/2,lead,-l*Z,Z))
    edge=[e for e in q.Edges if e.BoundBox.ZLength<1.e-5 and abs(e.CenterOfMass.z)<1.e-5 and abs(e.Length-pi*d)<1.e-5]
    assert len(edge)==1
    q=q.makeFillet(r,edge)
    q.rotate(v(),X,90)
    return q

def shape(item):
    spec=item['dimensions']
    title=item['group']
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
