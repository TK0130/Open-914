"""Open-914 • 1974 US • center tub study. Run with FreeCAD's Python, in millimetres."""
from pathlib import Path
import math, json, itertools
import FreeCAD as App
import Part, Import
import interior

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TMP = ROOT / "build"
TMP.mkdir(exist_ok=True)
D = json.loads((HERE/"dimensions.json").read_text())
m, p = D["manual"], D["estimated"]
V = App.Vector
Z, X, Y = V(0,0,1), V(1,0,0), V(0,1,0)
B = m["body_u_inner_span"]/2
E, F = m["underbody_e_front_span"]/2, m["underbody_f_rear_span"]/2
DIA = m["underbody_d_diagonal"]
L = math.sqrt(DIA**2 - (E+F)**2)  # ASSUMPTION: the four recess centers are coplanar
start, split, end = -p["front_extension"], p["split"], L+p["rear_extension"]
t, g, s = p["floor_gauge"], p["rail_gauge"], p["panel_gauge"]
h, w = p["rail_height"], p["rail_width"]
b, top = p["tunnel_half_base"], p["tunnel_height"]
r = p["corner_radius"]
doc = App.newDocument("CenterTub")
doc.Label = "Open-914 | 1974 US | provisional center structure"
group = doc.addObject("App::DocumentObjectGroup","Panels")
group.Label = "R04 | Estimated panels | NOT FOR FABRICATION"
parts, meshes, manifest = [], [], []
def put(key,name,pid,rd,shape,color):
    shape = shape.removeSplitter()
    assert len(shape.Solids)==1 and shape.isValid() and shape.Volume>0, key
    obj = doc.addObject("Part::Feature",key)
    obj.Label = key+"  "+name
    obj.Shape = shape
    for field,value in dict(Tracker=pid,Reference=rd,Maturity="Unverified approximation",
                            Revision="R04",SourceFile="cad/center.py").items():
        obj.addProperty("App::PropertyString",field,"Open914")
        setattr(obj,field,value)
    group.addObject(obj)
    parts.append(obj)
    verts,faces=shape.tessellate(0.5)
    meshes.append([key,name,color,[[round(q,3) for q in v] for v in verts],faces])
    manifest.append(dict(key=key,name=name,row=pid,reference=rd,volume_mm3=round(shape.Volume,2)))
    print(key,name,round(shape.Volume),flush=True)

def poly(pts):
    pts=[V(*q) for q in pts]
    return Part.makePolygon(pts+[pts[0]])

def prism(pts,d):
    return Part.Face(poly(pts)).extrude(d)

def box(x,y,z,dx,dy,dz):
    return Part.makeBox(dx,dy,dz,V(x,y,z))

def roundbox(x,y,z,dx,dy,dz,rad,axis=Z):
    a=box(x,y,z,dx,dy,dz)
    return a.makeFillet(rad,[e for e in a.Edges if abs(e.tangentAt(0).dot(axis))>.999])

def bore(x,y,z,radius,dz):
    return Part.makeCylinder(radius,dz,V(x,y,z))

def slot(x,y,z,dx,dy,dz):
    return roundbox(x-dx/2,y-dy/2,z,dx,dy,dz,min(dx,dy)*.46)

def stamp(x,y,length,z0,z1,width,inset):
    # Two rounded outlines lofted with draft. Subtract a smaller die from the underside.
    def wire(z,a):
        R=width/2-a
        P,Q=V(x,y-length/2+width/2,z), V(x,y+length/2-width/2,z)
        return Part.Wire([Part.makeLine(P-X*R,Q-X*R),Part.Arc(Q-X*R,Q+Y*R,Q+X*R).toShape(),
                          Part.makeLine(Q+X*R,P+X*R),Part.Arc(P+X*R,P-Y*R,P-X*R).toShape()])
    return Part.makeLoft([wire(z0,inset),wire(z1,inset+5)],True,True)

# Separate replacement-panel regions. Both relate to position 1, not two complete factory pans.
for i,(x0,x1) in enumerate([(start,split),(split,end)]):
    pan=box(x0,-B,-t,x1-x0,2*B,t)
    if not i:
        for sign in [-1,1]:
            pan=pan.cut(bore(start,sign*B,-3*t,r,6*t))
        # Small asymmetric scallop at the pedal support.
        pan=pan.cut(roundbox(start-25,-244,-3*t,67,161,6*t,14))
    ribs=[]
    for sign in [-1,1]:
        holex=split+0.53*(end-split) if i else start+0.32*(split-start)
        holey=sign*(344 if i else 296)
        pan=interior.draw_drain(pan,holex,holey,p["drain_radius"],t)
        if i:
            stations=[(q,399) for q in [.17,.27,.37,.69,.79,.89]]
            stations.extend([(.53,108),(.531,-106)])
        else:
            stations=[(.16,226),(.46,416),(.59,416),(.78,416),(.91,416)]
        for q,length in stations:
            y=351 if abs(length)>300 else (222 if length>0 else 480)
            if not i and q==.16:y=274
            ribs.append((x0+q*(x1-x0),sign*y,abs(length)))
    width, rise=p["rib_width"],p["rib_rise"]
    pan=pan.fuse([stamp(x,y,l,0,rise,width,0) for x,y,l in ribs])
    pan=pan.cut([stamp(x,y,l,-t,rise-t,width,0.6*t) for x,y,l in ribs])
    put("C0"+str(i+1),["Front cabin pan","Rear cabin pan"][i],"P291-03",["PP344","PP345"][i],pan,["#89a6b7","#93b0bf"][i])

# Formed tunnel with extended bottom flanges and access openings.
profile=[(-b-14,0),(-b,0),(-b+14,top-14),(-b+28,top),(b-28,top),(b-14,top-14),(b,0),(b+14,0),
         (b+14,s),(b+s,s),(b-14+s,top-14+s/2),(b-28+s/2,top+s),(-b+28-s/2,top+s),
         (-b+14-s,top-14+s/2),(-b-s,s),(-b-14,s)]
tunnel=prism([(start,y,z) for y,z in profile],X*(end-start))
for x,a,c in [(start+100,126,94),(start+367,116,86),(end-118,158,102)]:
    tunnel=tunnel.cut(slot(x,0,top-4,a,c,12))
tunnel=interior.covers(put,tunnel,start,end,top+s)
put("C03","Center tunnel","P291-14","PET 801-05 / 6",tunnel,"#e6a051")
# A single bent seat crosspiece, raised above the tunnel. Section follows the bridge.
def hat(y,z):
    return poly([(p["cross_x"]+x,y,k+z) for x,k in [
        (-56,0),(-36,0),(-27,51),(27,51),(36,0),(56,0),(56,s),(36+s,s),
        (27+s,51+s),(-27-s,51+s),(-36-s,s),(-56,s)]])
cross=Part.makeLoft([hat(y,z) for y,z in [(-B,0),(-b-30,0),(-b+4,top+s+2),
     (b-4,top+s+2),(b+30,0),(B,0)]],True,True)
for sign in (-1,1):
    for y in (220,470):
        for dx in (-15,15):
            cross=cross.cut(bore(p["cross_x"]+dx,sign*y,48,3.5,7))
    cross=cross.cut(roundbox(p["cross_x"]-12,sign*344-52,47,24,104,9,11))
put("C04","Seat crossmember","P291-16","PP355",cross,"#cf8034")

# Lower firewall with service ports and a top return. The upper backwall is a separate part.
H=p["firewall_height"]
wall=prism([(x,-B,z) for x,z in [(end,0),(end+s,0),(end+s,H-s),(end+18,H-s),(end+18,H),(end,H)]],Y*(2*B))
for y,z,rad in [(-551,182,38),(551,182,38),(-94,204,27),(89,205,34),(-15,169,13),(256,85,11),(-226,79,11)]:
    wall=wall.cut(Part.makeCylinder(rad,12,V(end-3,y,z),X))
for y in [-340,340]:
    wall=wall.fuse(roundbox(end+s,y-11,20,9,22,H-39,9,X))
    wall=wall.cut(roundbox(end-2,y-10,21,11,20,H-41,8,X))
put("C05","Lower engine firewall","P297-53","PP326",wall,"#598b93")
for j,(side,sign) in enumerate([("L",-1),("R",1)]):
    def handed(shape):
        return shape if sign==1 else shape.mirror(V(0,0,0),Y)
    x0=start+r
    span=end-x0
    # Inside wall, folded returns, two oval access ports and a round heater passage.
    rail=prism([(x0,B+y,z) for y,z in [(0,-t),(w-g,-t),(w-g,g-t),(g,g-t),
        (g,h-g),(w-g,h-g),(w-g,h),(0,h)]],X*span)
    for x,a,d in [(x0+116,68,62),(end-386,99,49),(end-203,104,55)]:
        rail=rail.cut(roundbox(x-a/2,B-5,76-d/2,a,12,d,d*.44,Y))
    for x in [x0+357,end-570]:
        rail=rail.cut(box(x-10,B-3,62,20,9,20))
    put("C06"+side,"Inner longitudinal "+side,["P294-03","P294-11"][j],"PP352"+side+" / cabin section",handed(rail),"#296278")
    # Pressed outer closure with jacking aperture. No exterior rocker cover in this assembly.
    cx=end-p["jack_x_from_rear"]
    y=B+w
    sill=box(x0,y-g,-t,span,g,h+t)
    sill=sill.cut(roundbox(cx-20,y-5,56,40,12,40,4,Y))
    sill=interior.outer(sill,x0,y,g)
    put("C10"+side,"Door sill "+side,["P298-40","P298-43"][j],"PET 801-15 / 19",handed(interior.threshold(x0,end,y,h)),"#7cb2b1")
    put("C07"+side,"Sill closure "+side,["P298-36","P298-38"][j],"PP301"+side,handed(sill),"#457d8f")
    tube=roundbox(cx-19,B+8,57,38,w+60,38,4,Y).cut(roundbox(cx-16,B+5,60,32,w+70,32,2,Y))
    put("C08"+side,"Jack receiver tube "+side,"P299-02","PP303",handed(tube),"#9b5736")
    def frame(y0,a):
        return poly([(cx+xx,y0,76+zz) for xx,zz in [(-a,-a),(a,-a),(a,a),(-a,a)]])
    plate=Part.makeLoft([frame(y,67),frame(y+28,29)],True,True)
    plate=plate.cut(Part.makeLoft([frame(y-1,65),frame(y+26,28)],True,True))
    plate=plate.cut(roundbox(cx-20,y-1,56,40,35,40,4,Y))
    put("C09"+side,"Jack receiver reinforcement "+side,"P298-62","PP302",handed(plate),"#e3a354")

interior.seats(put,1135,t)

# A separate datum network, deliberately absent from solid STEP and part counts.
refs=doc.addObject("App::DocumentObjectGroup","Checks")
refs.Label="Workshop spans | assumed level plane"
coords=[V(0,-E,-t),V(0,E,-t),V(L,-F,-t),V(L,F,-t)]
for code,i,j,target in [("Front_e",0,1,2*E),("Rear_f",2,3,2*F),("Cross_d1",0,3,DIA),("Cross_d2",1,2,DIA)]:
    a=doc.addObject("Part::Feature",code)
    a.Shape=Part.makeLine(coords[i],coords[j])
    a.Label=code+"  "+str(target)+" mm"
    assert abs(a.Shape.Length-target)<1e-6
    refs.addObject(a)
    a.Visibility=False
doc.recompute()
clashes=[]
for a,c in itertools.combinations(parts,2):
    if a.Shape.BoundBox.intersect(c.Shape.BoundBox):
        common=a.Shape.common(c.Shape).Volume
        if common>.01: clashes.append([a.Name,c.Name,round(common,3)])
print("Volume clashes",clashes,flush=True)
assert not clashes, clashes
doc.saveAs(str(HERE/"center.FCStd"))
from body_tools import export_checked
export_checked(HERE/"center.step",parts)
App.closeDocument(doc.Name)
readback=App.openDocument(str(HERE/"center.FCStd"))
assert len(readback.Panels.Group)==len(parts)
assert all(o.Shape.isValid() for o in readback.Panels.Group)
(TMP/"mesh.json").write_text(json.dumps(meshes))
(HERE/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",newline="\n")
print("Validated",len(parts),"solids, datum run",L,"mm")
