"""Open-914 R04. Generate front module and registered center + front assembly in FreeCAD."""
import json, math, itertools
from pathlib import Path
import FreeCAD as App
import Part, Import

HERE=Path(__file__).resolve().parent
TMP=HERE.parent/"build"
TMP.mkdir(exist_ok=True)
def load(name):
    return json.loads((HERE/name).read_text(encoding="utf8"))
d=load("front-dimensions.json")
m,p=d["workshop"],d["study"]
center=load("dimensions.json")
C=center["estimated"]
join=-C["front_extension"]
B=center["manual"]["body_u_inner_span"]/2-C["corner_radius"]
E=center["manual"]["underbody_e_front_span"]/2
v=App.Vector
X,Y,Z=v(1,0,0),v(0,1,0),v(0,0,1)
t,g=p["panel"],p["mount_plate"]
nose,deck,high=p["nose_x"],p["floor_z"],p["shelf_z"]
rise,flat,fall=p["ramp_start_x"],p["ramp_end_x"],p["shelf_end_x"]
outer=m["body_a_fender_gap"]/2
lamp=m["body_b_headlamp_gap"]/2
back=p["headlight_back_x"]
cx,cz,R=p["arch_x"],p["arch_z"],p["arch_radius"]
tx,ty,tz,tr=p["tower_x"],p["tower_y"],p["tower_z"],p["tower_outer_radius"]
top=p["nose_height"]
doc=App.newDocument("FrontBody")
doc.Label="Open-914 | R04 | front structure study"
def group(key,name):
    a=doc.addObject("App::DocumentObjectGroup",key)
    a.Label=name
    return a
trunk=group("Trunk","01   Trunk and front panel")
arches=group("Arches","02   Wheelhouses and strut seats")
mounts=group("Mounts","03   Lower suspension supports")
checks=group("Checks","04   Reference geometry only")
parts,manifest,meshes,spans=[],[],[],[]
def put(folder,key,name,row,ref,shape,col):
    shape=shape.removeSplitter()
    assert shape.isValid() and len(shape.Solids)==1 and shape.Volume>0,(key,len(shape.Solids))
    a=doc.addObject("Part::Feature",key)
    a.Shape=shape
    a.Label=key+"  "+name
    for field,val in dict(Tracker=row,Reference=ref,Maturity="Study only / not measured",
                          Revision="R04",SourceFile="cad/front.py").items():
        a.addProperty("App::PropertyString",field,"Open914")
        setattr(a,field,val)
    folder.addObject(a)
    parts.append(a)
    manifest.append(dict(key=key,name=name,row=row,reference=ref,volume_mm3=round(shape.Volume,2)))
    pts,faces=shape.tessellate(.45)
    meshes.append([key,name,col,[[round(k,3) for k in pt] for pt in pts],faces])
    print(key,name,flush=True)

def poly(pts):
    pts=[v(*q) for q in pts]
    return Part.makePolygon(pts+[pts[0]])
def prism(pts,axis):
    return Part.Face(poly(pts)).extrude(axis)
def box(x,y,z,l,w,h):
    return Part.makeBox(l,w,h,v(x,y,z))
def cyl(x,y,z,r,l,axis=Z):
    return Part.makeCylinder(r,l,v(x,y,z),axis)
def rounded(x,y,z,l,w,h,r,axis=Z):
    a=box(x,y,z,l,w,h)
    return a.makeFillet(r,[e for e in a.Edges if abs(e.tangentAt(0).dot(axis))>.999])
def press(pan,x,y,r,depth):
    # Downward drawn circular pocket, tapered wall and a flat bottom.
    die=Part.makeCone(r-depth,r,depth,v(x,y,deck-t-depth))
    cavity=Part.makeCone(r-depth-.5*t,r+1-.5*t,depth+1,v(x,y,deck-depth))
    return pan.fuse(die).cut(cavity)
def side(obj):
    return obj if hand=="R" else obj.mirror(v(),Y)
def span(key,a,b,target,note):
    line=Part.makeLine(a,b)
    assert abs(line.Length-target)<1e-5,(key,line.Length,target)
    ref=doc.addObject("Part::Feature",key)
    ref.Shape=line
    ref.Label=f"{key}   {target:g} mm"
    checks.addObject(ref)
    ref.Visibility=False
    spans.append(dict(key=key,mm=target,start=list(a),end=list(b),interpretation=note))

# Pan and rack kick-up are one section at the R01 interface. True gauge on the flats.
stations=[(nose,deck),(rise,deck),(flat,high),(fall,high),(join,0)]
skin=[(x,-B,z) for x,z in stations]+[(x,-B,z-t) for x,z in reversed(stations)]
pan=prism(skin,2*B*Y)
well=p["well_center_x"]
pan=press(pan,well,0,p["well_radius"],p["well_depth"])
for k in (-1,1):
    pan=press(pan,-743,151*k,77,7)
    # Long pressing down either side of the spare, and smaller water reliefs.
    for x,y,l,w,h in [(-1162,385,469,30,9),(-1180,63,30,164,6)]:
        y=y if k==1 else -y-w
        pan=pan.fuse(rounded(x,y,deck,l,w,h,13))
        pan=pan.cut(rounded(x+t,y+t,deck-2*t,l-2*t,w-2*t,h+t,11))
    for x,y,rad in [(-1161,343,12),(-743,151,9),(-490,290,13)]:
        pan=pan.cut(cyl(x,y*k,0,rad,high+5))
for angle in (0,45,90,135,180,225,270,315):
    # Keep radial ribs short of both secondary pressings.
    length=47 if angle in (45,315) else 78
    for flip in [False,True]:
        a=t if flip else 0
        rib=rounded(well+119+a,-10+a,deck-2*a,length-2*a,20-2*a,5+a,8-a)
        rib.rotate(v(well,0,0),Z,angle)
        pan=pan.cut(rib) if flip else pan.fuse(rib)
# Lower seat XY is a conditional reconstruction using the level front recesses as bead proxies.
base_z=-C["floor_gauge"]
ay=p["front_outer_y"]
az=deck-t-p["front_mount_drop"]
by=m["underbody_h_cross_tube_span"]/2
bz=high-t-p["cross_mount_drop"]
ax=-math.sqrt(m["underbody_a_to_bolt_head"]**2-(E-ay)**2-(az-m["underbody_a_projection"]-base_z)**2)
bx=-math.sqrt(m["underbody_b_to_cross_tube"]**2-(E-by)**2-(bz-base_z)**2)
assert flat < bx-60 < bx+60 < fall and nose<ax-66<ax+66<rise
for k in (-1,1):
    for dx,dy in [(0,0),(0,-77),(-62,-38.5)]:
        # Each nominal mounting axis needs a flat patch of 10 mm radius before boring.
        patch=cyl(ax+dx,k*(ay+dy),deck-4,10,16)
        assert abs(pan.common(patch).Volume-math.pi*100*t)<.01
        pan=pan.cut(cyl(ax+dx,k*(ay+dy),deck-4,6,8))
    assert abs(pan.common(cyl(bx,k*by,high-5,12,15)).Volume-math.pi*144*t)<.01
    pan=pan.cut(cyl(bx,k*by,high-5,7.5,10))
put(trunk,"F01","Front pan and raised rack shelf","P291-04","801-05/2 + RD PP337 repair region",pan,"#94b5c6")

# Small hold-down bridge fits the local floor of the center dish.
z=deck-p["well_depth"]
profile=[(-85,0),(-56,0),(-35,27),(35,27),(56,0),(85,0),(85,g),(57,g),
         (36,27+g),(-36,27+g),(-57,g),(-85,g)]
br=prism([(well-24,y,z+dz) for y,dz in profile],48*X)
br=br.fuse(cyl(well,0,z+16,11,11)).cut(cyl(well,0,z+12,5,24))
put(trunk,"F02","Spare wheel hold-down bridge","S24","RD PP337H",br,"#e49a45")
# Underside tow point. The saddle and the two-eyed plate are separate catalog items.
z0=deck-t
xc=nose+58
saddle=rounded(xc-56,-38,z0-3,112,76,3,9)
for k in [-1,1]:
    saddle=saddle.fuse(prism([(xc+x,y,z0+z) for x,y,z in
        [(-49,2.5*k,-3),(49,2.5*k,-3),(28,2.5*k,-19),(-31,2.5*k,-19)]],Y*(k*2)))
    for xx in [xc-36,xc+36]:
        saddle=saddle.cut(cyl(xx,k*25,z0-5,4,8))
put(trunk,"F11","Tow lug saddle","P292-07","801-05/21 through MY74",saddle,"#8c5e46")
lug=prism([(xc+x,-2.5,z0+z) for x,z in [(-48,-3),(48,-3),(33,-78),(-33,-78)]],5*Y)
lug=lug.fuse(cyl(xc,-2.5,z0-78,33,5,Y))
lug=lug.cut(cyl(xc,-5,z0-78,22,10,Y)).cut(cyl(xc,-5,z0-30,13,10,Y))
for sign in [-1,1]:
    lip=cyl(xc,sign*2.5,z0-78,25,2,sign*Y)
    lug=lug.fuse(lip.cut(cyl(xc,-6,z0-78,22,12,Y)))
put(trunk,"F12","Front towing lug","P291-13","PP337D two apertures",lug,"#dca25e")
# Front closing panel, return at the upper edge and central latch relief.
face=prism([(nose-t,-outer,deck-t),(nose,-outer,deck-t),(nose,-outer,top-t),
            (nose+16,-outer,top-t),(nose+16,-outer,top),(nose-t,-outer,top)],2*outer*Y)
for k in [-1,1]:
    for y,z0,r0 in [(296,174,32),(478,111,13),(526,111,13),(575,250,19)]:
        face=face.cut(cyl(nose-5,k*y,z0,r0,12,X))
    for y in [97,207]:
        yc=y*k
        face=face.fuse(rounded(nose-9,yc-10,105,9-t,20,179,9,X))
        face=face.cut(rounded(nose-9+t,yc-10+t,105+t,14,20-2*t,179-2*t,7,X))
face=face.cut(rounded(nose-6,-42,top-35,30,84,53,8,X))
put(trunk,"F03","Front closing panel","P297-07","801-15/3, through MY74",face,"#518397")
# Sloping divider between the luggage compartment and tank bay, with four recessed fields.
xbase=p["partition_base_x"]
dx=p["partition_top_x"]-xbase
dz=tz-high-8
length=math.hypot(dx,dz)
wall=box(0,-B,0,t,B*2,length)
for yc in [-306,-102,102,306]:
    wall=wall.fuse(rounded(t,yc-88,65,11,176,242,19,X))
    wall=wall.cut(rounded(-1,yc-88+t,65+t,12,176-2*t,242-2*t,18,X))
wall=wall.fuse(box(t,-B,length-19,16,2*B,19))
wall=wall.cut(box(2*t,-B-1,length-19-.1,16,2*B+2,19-t+.1))
wall.rotate(v(),Y,math.degrees(math.atan2(dx,dz)))
wall.translate(v(xbase,0,high+t*dx/length))
put(trunk,"F04","Strut bulkhead and top return","P297-16","801-15/4, through MY74",wall,"#497e88")

for hand,k in [("L",-1),("R",1)]:
    def pair(folder,idx,name,ids,ref,obj,color):
        put(folder,idx+hand,name+" "+hand,ids[0 if k<0 else 1],ref,side(obj),color)
    wheel=["P297-05","P297-06"]
    # Inner cheek ending exactly at the cabin cutout, cropped to the cylindrical arch.
    inner=prism([(x,B,z) for x,z in stations]+[(join,B,cz+R),(cx-R,B,cz+R),
                (cx-R,B,top),(nose,B,top)],Y*t)
    # Clip the crown to a horizontal strut landing. Use concentric radii on both folded sides.
    land=cz+R-p["arch_flat_drop"]
    def barrel_to(radius,height):
        return cyl(cx,B-1,cz,radius,outer-B+4,Y).common(
            box(cx-R-2,B-2,cz,2*R+4,outer-B+8,height-cz))
    barrel=barrel_to(R,land)
    underside=barrel_to(R-t,land-t)
    crop=box(cx-R,B-1,cz,2*R,outer-B+5,R+10).cut(barrel)
    inner=inner.cut(crop).cut(box(nose-1,B-2,171,back-nose+1,6,top))
    # Arch extends rearward beyond the front pan. End exposed pending construction of the cowl.
    arch=barrel.cut(underside).common(box(cx-R-3,B+t,cz-1,2*R+6,outer-B-t,R+3))
    arch=arch.cut(cyl(tx,ty,cz+200,tr-7,380))
    # Outer cheek follows the wheel opening, with rising top line and narrow flange.
    edge=[(nose,deck-t),(cx-R,deck-t),(cx-R,cz),(cx+R,cz),(cx+R,555),
          (-232,582),(-465,580),(-730,519),(back,418),(nose,top)]
    outerwall=prism([(x,outer,z) for x,z in edge],Y*t).cut(underside)
    outerwall=outerwall.cut(cyl(-169,outer-2,446,31,8,Y))
    outerwall=outerwall.cut(cyl(-169,outer-2,365,20,8,Y))
    # Folded fender ledge following the sloping upper edge of the wheelhouse.
    ledge=edge[4:]
    flange=prism([(x,outer+t,z) for x,z in ledge]+
                 [(x,outer+t,z-t) for x,z in reversed(ledge)],Y*17)
    for xx in [-1146,-1016,-886,-756,-626,-496,-366,-236,-131]:
        flange=flange.cut(cyl(xx,outer+10,310,3.1,290))
    outerwall=outerwall.fuse(flange)
    skin=inner.fuse(arch).fuse(outerwall)
    pair(arches,"F05","Front wheelhouse",wheel,"801-15/2 integrated cheek, arch and wing rail",skin,"#618eaa")
    # A hollow, drafted cup sits on the flat landing with an open underside.
    base=land
    assert (abs(tx-cx)+tr+15)**2+(land-cz)**2<R**2
    cup=Part.makeCone(tr+15,tr-6,tz-base,v(tx,ty,base))
    cup=cup.cut(Part.makeCone(tr+15-g,tr-6-g,tz-base-g,v(tx,ty,base)))
    cup=cup.cut(cyl(tx,ty,tz-12,p["top_opening_radius"],25))
    for angle in (30,150,270):
        slot=rounded(tx+57,ty-16,tz-8,12,32,16,5.9)
        slot.rotate(v(tx,ty,0),Z,angle)
        cup=cup.cut(slot)
    # Rolled opening and lower landing rim, kept clear of the three slots.
    inside=p["top_opening_radius"]
    cup=cup.fuse(cyl(tx,ty,tz,inside+4,4).cut(cyl(tx,ty,tz-1,inside,6)))
    cup=cup.fuse(cyl(tx,ty,base,tr+16,g).cut(cyl(tx,ty,base-1,tr+14,g+2)))
    pair(arches,"F06","Upper strut seat",wheel,"Part of wheelhouse, slot pattern provisional",cup,"#d88a3b")
    # Lamp box open at top. Inboard walls referenced to body b.
    x0=nose+16
    floor_z=171
    tray=box(x0,lamp,floor_z,back-x0,outer-lamp,t)
    tray=tray.fuse(box(x0,lamp,floor_z+t,back-x0,t,top-floor_z-t))
    tray=tray.fuse(box(back-t,lamp+t,floor_z+t,t,outer-lamp-t,top-floor_z-t))
    tray=tray.cut(cyl(-1064,536,floor_z-4,33,9))
    for x,z0,rr in [(-1119,231,29),(-1010,241,12)]:
        tray=tray.cut(cyl(x,lamp-3,z0,rr,7,Y))
    tray=tray.cut(cyl(back-5,538,268,47,12,X))
    # Drive register and three radial adjustment slots in the inboard cheek.
    lift=json.loads((HERE/"lighting-dimensions.json").read_text())["study"]
    mx,mz=lift["crank_x"],lift["crank_z"]
    tray=tray.cut(cyl(mx,lamp-2,mz,16,8,Y))
    for angle in [0,120,240]:
        blank=rounded(mx+lift["motor_mount_pitch_radius"]-3.5,lamp-3,mz-7,7,8,14,3,Y)
        blank.rotate(v(mx,0,mz),Y,angle)
        tray=tray.cut(blank)
    # Upper return on the back of the formed bucket.
    tray=tray.fuse(box(back-t,lamp,top,t,outer-lamp,t))
    # Raised rim on the lamp wiring opening and two rainwater drains.
    tray=tray.fuse(cyl(-1064,536,floor_z+t,36,5).cut(cyl(-1064,536,floor_z,33,9)))
    for yy in [446,604]:
        tray=tray.cut(cyl(-1151,yy,floor_z-3,6,8))
    tray=tray.fuse(box(x0,lamp,top,back-x0-t,13,t))
    for xx in [x0+36,back-36]:
        tray=tray.cut(cyl(xx,lamp+7,top-3,2.7,8))
    pair(trunk,"F07","Headlamp pocket",["P297-24","P297-27"],"801-15/5, R09 drive register and adjusting slots",tray,"#6a9eac")
    # Formed triangular plate and simplified captive bosses, following the PP337A photo.
    tri=[(-89,-43),(-37,-104),(18,-104),(29,-93),(29,18),(16,27),(-34,27),(-89,-29)]
    basez=deck-t
    plate=prism([(ax+x,ay+y,basez-g) for x,y in tri],Z*g)
    for ox,oy in [(0,0),(0,-77),(-62,-38.5)]:
        xx,yy=ax+ox,ay+oy
        plate=plate.fuse(Part.makeCone(14,21,basez-g-az,v(xx,yy,az)))
        plate=plate.cut(cyl(xx,yy,az-2,5,basez-az+5))
    pair(mounts,"F08","A-arm front reinforcement",["P291-10"]*2,"RD PP337A, simplified bosses",plate,"#c77b32")
    # Flanged mounting saddle with a separate through-bored insert.
    foot=high-t
    saddle=rounded(bx-58,by-46,foot-g,116,92,g,12)
    saddle=saddle.fuse(Part.makeCone(22,39,foot-g-bz,v(bx,by,bz)))
    saddle=saddle.cut(cyl(bx,by,bz-1,15,foot-bz+4))
    pair(mounts,"F09","Cross-tube mounting saddle",["P291-40","P291-43"],"PP335C form, right ID unresolved",saddle,"#c17b3c")
    boss=cyl(bx,by,bz,15,foot-bz).cut(cyl(bx,by,bz-1,6,foot-bz+3))
    pair(mounts,"F10","Cross-tube seat insert",["P291-06"]*2,"801-05/3, interface proxy",boss,"#e4b35c")
    # The suspension distance to the front plate is to the simulated bolt head, not the seat face.
    bead=v(0,k*E,base_z)
    span("A_"+hand,bead,v(ax,k*ay,az-m["underbody_a_projection"]),m["underbody_a_to_bolt_head"],"Assumed bead and vertical bolt, projected head")
    span("B_"+hand,bead,v(bx,k*by,bz),m["underbody_b_to_cross_tube"],"Assumed bead to seat center")
span("Cross_h",v(bx,-by,bz),v(bx,by,bz),m["underbody_h_cross_tube_span"],"Cross-tube attachment centers")
span("Fender_a",v(nose,-outer,top),v(nose,outer,top),2*outer,"Forward inner edges, seam proxy")
span("Lamps_b",v(back,-lamp,top),v(back,lamp,top),2*lamp,"Lamp-box weatherstrip references")
rear=nose+m["body_d_front_length"]
span("Front_d",v(nose,0,top),v(rear,0,top),m["body_d_front_length"],"Projected centerline only, cowl missing")
span("Opening_c",v(rear,-m["body_c_rear_opening"]/2,top),v(rear,m["body_c_rear_opening"]/2,top),m["body_c_rear_opening"],"Unbuilt rear weatherstrip reference")
doc.recompute()
original=App.openDocument(str(HERE/"center.FCStd"))
r01=original.Panels.Group
def clashes(objects):
    hits=[]
    for a,b in itertools.combinations(objects,2):
        if a in r01 and b in r01:continue
        if a.Shape.BoundBox.intersect(b.Shape.BoundBox):
            common=a.Shape.common(b.Shape).Volume
            if common>.01:hits.append((a.Name,b.Name,round(common,3)))
    return hits
hits=clashes(parts+r01)
print("Intersections",hits,flush=True)
assert not hits
def export(name,objects):
    path=HERE/(name+".step")
    Import.export(objects,str(path))
    body=path.read_text()
    assert all(a.Label in body for a in objects)
    solid=Part.read(str(path))
    delta=abs(solid.Volume-sum(a.Shape.Volume for a in objects))
    print(name,len(solid.Solids),"valid",solid.isValid(),"volume error",delta,flush=True)
    assert solid.isValid() and len(solid.Solids)==len(objects) and delta<.5
    remaining=list(solid.Solids)
    for obj in objects:
        native=obj.Shape.Solids[0]
        other=min(remaining,key=lambda s:(s.CenterOfMass-native.CenterOfMass).Length+abs(s.Volume-native.Volume)*.001)
        assert abs(other.Volume-native.Volume)<.1 and (other.CenterOfMass-native.CenterOfMass).Length<.001,obj.Name
        remaining.remove(other)
doc.saveAs(str(HERE/"front.FCStd"))
export("front",parts)
# The complete assembly is written by rear.py after all three modules are current.
App.closeDocument(doc.Name)
read=App.openDocument(str(HERE/"front.FCStd"))
assert all(read.getObject(a["key"]).Shape.isValid() for a in manifest)
for data,path in [(manifest,"front-manifest.json"),(spans,"front-checks.json")]:
    (HERE/path).write_text(json.dumps(data,indent=2)+"\n",newline="\n")
(TMP/"front-mesh.json").write_text(json.dumps(meshes))
print("R04 done",len(parts),len(spans))
