"""R08 glass, regulators and mouldings. Run last in FreeCAD Python."""
import json, math, sys
from pathlib import Path
from body_tools import *
HERE=Path(__file__).resolve().parent
TMP=HERE.parent/"build"
TMP.mkdir(exist_ok=True)
def load(file):
    return json.loads((HERE/file).read_text(encoding="utf8"))
def save(file,data):
    file.write_text(json.dumps(data,indent=2)+"\n",encoding="utf8",newline="\n")

d=load("glazing-dimensions.json")
p=d["study"]
rear=load("rear-dimensions.json")["study"]
doc=App.newDocument("Glazing")
doc.Label="Open-914 | R08 | glass, regulators and mouldings"
def group(name):
    return doc.addObject("App::DocumentObjectGroup",name)
fixed,side,lifts,weather,decor=map(group,["FixedGlass","DoorGlass","Regulators","Weatherstrips","Brightwork"])
parts,manifest,meshes=[],[],[]
def put(group,key,name,row,ref,obj,col):
    obj=obj.removeSplitter()
    assert obj.isValid() and len(obj.Solids)==1 and obj.Volume>0,(key,len(obj.Solids),obj.isValid())
    a=doc.addObject("Part::Feature",key)
    a.Label=key+"  "+name
    a.Shape=obj.Solids[0]
    for field,value in dict(Tracker=row,Reference=ref,Maturity="Unmeasured study",Revision="R08",SourceFile="cad/glazing.py").items():
        a.addProperty("App::PropertyString",field,"Open914")
        setattr(a,field,value)
    group.addObject(a)
    parts.append(a)
    manifest.append(dict(key=key,name=name,row=row,reference=ref,volume_mm3=round(a.Shape.Volume,2)))
    vs,fs=a.Shape.tessellate(.4)
    meshes.append([key,name,col,[[round(k,3) for k in pt] for pt in vs],fs])
    print(key,name,flush=True)
def pair(group,key,name,ids,ref,obj,col):
    for i,hand in enumerate("LR"):
        put(group,key+hand,name+" "+hand,ids[i],ref,obj if i else obj.mirror(v(),Y),col)
def section(points,y,dy):
    return prism([(x,y,z) for x,z in points],Y*dy)
def along(shape,origin,axis,angle):
    shape.rotate(v(),axis,angle)
    shape.translate(origin)
    return shape

glass,bright,rubber,alloy,arm,bush="#87c4d1","#d1dade","#263d49","#7197a6","#d08c49","#efc77b"
up=load("upper-dimensions.json")
m,u=up["workshop"],up["study"]
ext=load("exterior-dimensions.json")["study"]
sx,sz=u["screen_base_x"],u["screen_base_z"]
angle=u["screen_rake_from_horizontal_deg"]
lo=u["screen_bottom_margin"]
hi=lo+m["l_screen_center"]
tip=hi+u["screen_top_margin"]
wide,narrow=u["screen_lower_half"],m["m_roof_width"]/2
def screen(shape):
    return along(shape,v(sx,0,sz),Y,-angle)
def rim(a,n,h):
    # Chord the outline only. Plane/cylinder trims keep the crown analytic
    # and avoid unstable curve/curve integration on STEP round-trip.
    q=screen_blank(lo,hi,narrow,wide,a,n,h)
    base=min(q.Faces,key=lambda f:f.CenterOfMass.z)
    line=[]
    for e in base.OuterWire.OrderedEdges:
        pts=e.discretize(Number=(25 if e.Length>500 else 10) if isinstance(e.Curve,Part.Circle) else 2)
        if e.Orientation=="Reversed":pts.reverse()
        if line:assert (line[-1]-pts[0]).Length<.001
        line.extend(pts if not line else pts[1:])
    if (line[-1]-line[0]).Length<.001:line.pop()
    solid=Part.Face(Part.makePolygon(line+[line[0]])).extrude(Z*h)
    if solid.Volume<0:solid.reverse()
    assert solid.isValid() and solid.Volume>0,(len(line),solid.Volume)
    return solid

# The lower surface has a shallow transverse crown. Clip each offset
# cylindrical sheet with the same bowed perimeter as the U04 reveal.
bow=p["windshield_bow"]
lam=p["laminate"]
def arch(n,h):
    return arc_panel([(0,-680,n),((0,0,n+bow),(0,680,n)),
        (0,680,n+h),((0,0,n+h+bow),(0,-680,n+h))],X*800)
def strip(a,b):
    return rim(a,-11,48).cut(rim(b,-12,50))
blank=rim(10,-10,45)
pane=blank.common(arch(-4,lam))
put(fixed,"G01","Clear laminated windshield","P334-27","805-00/8, GA and EC occurrence P334-30",screen(pane),glass)
manifest[-1]["also"]=["P334-30"]
seat=-9+u["sheet"]
bead=strip(9,1).common(box(0,-700,seat,800,1400,35)).cut(arch(-4,42))
put(fixed,"G02","Windshield bonding bead","P334-59","805-00, seal set bead only",screen(bead),rubber)
# Split the reveal into the three bright strips, with bridge pieces
# across both lower joints and the upper centerline.
mt=p["moulding_thickness"]
surround=strip(17,3).common(arch(lam-4,mt))
upper=surround.common(box(116,1,-12,685,700,60))
lower=surround.common(box(0,-700,-12,115,1400,60))
pair(fixed,"G03","Windshield upper reveal",["P334-43","P334-47"],"805-00/9",screen(upper),bright)
put(fixed,"G04","Windshield lower reveal","P334-49","805-00/10",screen(lower),bright)
joints=strip(18,2).common(arch(lam-4+mt,1.3))
pair(fixed,"G05","Lower reveal joint",["P334-54"]*2,"805-00/11",screen(joints.common(box(98,560,-10,34,130,55))),alloy)
put(fixed,"G06","Upper reveal joint","P334-58","805-00/12",screen(joints.common(box(680,-19,-10,100,38,55))),alloy)

# U09/10 backlight. Use the virtual workshop corners before radiusing.
c=load("dimensions.json")
cm,ce=c["manual"],c["estimated"]
end=math.sqrt(cm["underbody_d_diagonal"]**2-((cm["underbody_e_front_span"]+cm["underbody_f_rear_span"])/2)**2)+ce["rear_extension"]
wx=end+18+2*u["sheet"]
sill=u["rear_glass_sill_z"]
ph=m["p_backlight_height"]
gw=math.sqrt(m["o_backlight_diagonal"]**2-ph**2)/2
def back(a,x,t):
    return rounded(wx+x,-gw-a,sill-a,t,2*(gw+a),ph+2*a,25+a,X)
put(fixed,"G07","Clear rear window","P335-06","805-00/14, unheated",back(10,4,p["rear_glass"]),glass)
put(fixed,"G08","Backlight bonding bead","P334-62","805-00, repair kit bead only",
    back(9,0,4).cut(back(1,-1,6)),rubber)
pair(fixed,"G09","Rear setting block",["P335-11"]*2,"805-00/15",
     box(wx+2,386,sill-12.6,7,41,2.6),bush)

# Door glass and paired U channels are drawn on a tilted plane. Below
# the raised panes the tracks change direction to stay inside the skin.
sx0,sy0,sz0=p["divider_x"],p["glass_y"],p["glass_z"]
lean=p["side_lean"]
drop=p["drop_below_belt"]
ht=414
a,b=sx0,p["rear_guide_x"]
th=p["door_glass"]/2
def door(q):
    return along(q,v(0,sy0,sz0),X,lean)
def soften(q,r):
    return q.makeFillet(r,[e for e in q.Edges if abs(e.tangentAt(0).dot(Y))>.999])
quarter=section([(159,12),(a-6,12),(a-6,249)],-th,2*th)
pair(side,"G10","Fixed triangle",["P334-02","P334-07"],"805-00/1, clear",door(soften(quarter,5)),glass)
main=section([(a+10,-drop),(b-9,-drop),(b-9,2),(1292,ht),
              (705,ht),(a+10,266)],-th,2*th)
pair(side,"G11","Raised door window",["P335-17","P335-25"],"805-00/18, late clear pane",door(soften(main,7)),glass)

# Wrap rubber around the base and upright of each fixed light.
seal=section([(134,3),(a,3),(a,259),(a-10,252),(a-10,19),(156,19)],-6,12)
seal=seal.cut(box(150,-th,11,a-155,2*th,250))
pair(weather,"G12","Triangle setting rubber",["P335-15","P335-16"],"805-00/17",door(seal),rubber)
cap=section([(a-12,257),(a+20,257),(a+20,275),(a+13,275)],-10,20)
cap=cap.cut(box(a+6,-4,254,17,8,25)).cut(box(a-15,-7,255,15,14,5))
cap=cap.cut(cyl(a+3,-11,264,2,22,Y))
pair(side,"G13","Divider end cap",["P334-12"]*2,"805-00/2",door(cap),rubber)

def run(x,sgn,start,end,profile):
    pts=[(x+sgn*i,j,start) for i,j in profile]
    straight=prism(pts,Z*(end-start))
    return door(straight.fuse(prism(pts,v(0,-274*math.tan(math.radians(lean)),-274))))
metal=[(0,-9),(18,-9),(18,-7),(2,-7),(2,7),(18,7),(18,9),(0,9)]
felt=[(2,-7),(17,-7),(17,-4),(14,-2.2),(8,-3.5),(6,-3.5),(6,3.5),
      (8,3.5),(14,2.2),(17,4),(17,7),(2,7)]
for i,(x,sgn,top) in enumerate([(a,1,257),(b,-1,-4)]):
    rail=run(x,sgn,-119,top,metal)
    # Pierced L-shaped adjuster foot at the base of each guide.
    xx=x if not i else x-18
    foot=box(xx,750,255,18,24,2)
    foot=foot.cut(rounded(xx+5,753,254,8,13,4,3))
    rail=rail.fuse(foot)
    if not i:
        pair(side,"G14","Divider guide",["P331-46","P331-48"],"804-10/15",rail,bright)
        pair(weather,"G15","Front glass run",["P331-54"]*2,"804-10/17",run(x,sgn,-119,257,felt),rubber)
    else:
        pair(side,"G16","Rear guide",["P331-50","P331-52"],"804-10/16",rail,alloy)
        pair(weather,"G17","Rear glass run",["P331-56"]*2,"804-10/18",run(x,sgn,-119,-4,felt),rubber)

# Extrusions at the waist. A pierced bright carrier wraps a wipe blade.
def across(x1,x2,profile):
    return prism([(x1,yy,zz) for yy,zz in profile],X*(x2-x1))
ret=across(121,1121,[(764,623),(766,623),(766,638),(777,638),(777,640),
                     (762,640),(762,635),(764,635)])
for x in range(151,1121,138):
    ret=ret.cut(cyl(x,761,629,2,6,Y))
pair(decor,"G18","Outer scraper retainer",["P329-13","P329-14"],"804-05/6",ret,bright)
wipe=across(517,1116,[(762,637),(762,641),(762,644),(753,647),(752,646),(760,641),(760,637)])
pair(weather,"G19","Outer window scraper",["P329-12"]*2,"804-05/5",wipe,rubber)
wipe=across(517,1113,[(730,621),(731,621),(731,633),(732,633),(732,625),
                      (735,625),(735,634),(744,640),(745,642),(732,637),(730,635)])
pair(weather,"G20","Inner belt felt",["P329-15"]*2,"804-05/7",wipe,rubber)

# Late hand-crank mechanism. Pivots are shared by both arms, the sash
# rollers and the fixed guide. This is a static raised-window study.
lx,lz=p["sector_x"],p["sector_z"]
cx,cz=p["crank_x"],p["crank_z"]
span,rise,offset=p["scissor_span"],p["scissor_rise"],p["sash_inset"]
ax,az=lx+span/2,lz+rise/2
rx,rz=lx+span,lz+rise
ids=["P329-06","P329-07"]
def lift(key,name,obj,color=arm):
    pair(lifts,key,name,ids,"804-05/2, regulator subcomponent",obj,color)
def journal(x,y,z,r,length,bore):
    return cyl(x,y,z,r,length,Y).cut(cyl(x,y-1,z,bore,length+2,Y))
def link(x,z,x2,z2,y,w,t):
    distance=math.hypot(x2-x,z2-z)
    blank=rounded(-w/2,y,-w/2,distance+w,t,w,w/2-.05,Y)
    return along(blank,v(x,0,z),Y,-math.degrees(math.atan2(z2-z,x2-x)))
# Drawn mounting bridge with return lips and progressively smaller lightening holes.
carrier=link(cx,cz,lx,lz,696,61,3)
for zz in [-1,1]:
    flange=box(0,699,27 if zz>0 else -30,122,8,3)
    carrier=carrier.fuse(along(flange,v(cx,0,cz),Y,math.degrees(math.atan2(cz-lz,lx-cx))))
for q,r in [(0,10),(.28,10),(.52,9),(.74,7),(1,9)]:
    carrier=carrier.cut(cyl(cx+(lx-cx)*q,694,cz+(lz-cz)*q,r,16,Y))
for x,z in [(cx-18,cz+11),(lx+16,lz-14)]:
    carrier=carrier.cut(cyl(x,694,z,3.2,12,Y))
lift("G21","Winder mounting bridge",carrier,alloy)

# Tooth silhouettes indicate the travel sector. Pitch and mesh are unmeasured.
direction=math.atan2(cz-lz,cx-lx)
def polar(radius,angle):
    return (lx+radius*math.cos(angle),lz+radius*math.sin(angle))
points=[polar(14,direction-1)]
for i in range(23):
    for fraction,radius in [(0,102),(.22,106),(.7,106),(.93,102)]:
        points.append(polar(radius,direction-.87+(i+fraction)*1.74/23))
points.append(polar(14,direction+1))
gear=section(points,709,4).fuse(cyl(lx,709,lz,20,4,Y))
for ang,r in [(0,20),(-.54,10),(.54,10)]:
    x,z=polar(68,direction+ang)
    gear=gear.cut(cyl(x,708,z,r,6,Y))
gear=gear.cut(cyl(lx,708,lz,8,6,Y))
lift("G22","Pierced toothed sector",gear)
main=link(lx,lz,rx,rz,713,28,3)
aux=link(lx+offset,rz,rx-offset,lz,717,24,3)
for x,z,r in [(ax,az,6),(lx,lz,8),(rx,rz,5)]:
    main=main.cut(cyl(x,711,z,r,7,Y))
for x,z,r in [(ax,az,6),(lx+offset,rz,5),(rx-offset,lz,5)]:
    aux=aux.cut(cyl(x,715,z,r,7,Y))
lift("G23","Long lift arm",main)
lift("G24","Cross arm",aux,alloy)
lift("G25","Cross pivot",cyl(ax,710,az,6,12,Y).fuse(cyl(ax,722,az,10,2,Y)),bush)
lift("G26","Sector pivot",cyl(lx,692,lz,8,26,Y).fuse(cyl(lx,718,lz,12,3,Y)),bush)
pinion=cyl(cx,659,cz,7.5,57,Y).fuse(cyl(cx,709,cz,14,4,Y))
pinion=pinion.cut(cyl(cx,658,cz,2.5,20,Y))
lift("G27","Crank spindle and drive boss",pinion,alloy)
for i,(x,z,y) in enumerate([(lx+offset,rz,717),(rx,rz,713),(rx-offset,lz,717)]):
    shaft=cyl(x,y,z,5,743-y,Y).fuse(cyl(x,737,z,10,9,Y))
    shaft=shaft.fuse(cyl(x,739,z,11,5,Y)).cut(cyl(x,741,z,3,6,Y))
    lift("G"+str(28+i),["Forward sash roller","Rear sash roller","Guide roller"][i],shaft,bush)
def slide(x1,x2,z):
    return across(x1,x2,[(731,z-13),(750,z-13),(750,z+13),(731,z+13),
        (731,z+6),(733,z+6),(733,z+11.5),(748,z+11.5),(748,z-11.5),
        (733,z-11.5),(733,z-6),(731,z-6)])
slideway=slide(rx-offset-90,rx-offset+105,lz)
for x in [rx-offset-75,rx-offset+90]:
    slideway=slideway.cut(cyl(x,746,lz,3.3,8,Y))
pair(lifts,"G31","Fixed roller track",["P329-08","P329-09"],"804-05/3",slideway,bright)
sash=slide(a+23,b-34,rz)
sash=sash.fuse(across(a+23,b-34,[(748,rz-8),(751,rz-8),(751,545),(781,545),
                                  (781,548),(748,548)]))
for x in [a+31,b-128]:
    pad=door(across(x,x+87,[(-6,-drop-9),(6,-drop-9),(6,-drop+13),(th,-drop+13),
                            (th,-drop),(-th,-drop),(-th,-drop+13),(-6,-drop+13)]))
    sash=sash.fuse(pad)
pair(side,"G32","Glass clamp and sash rail",["P335-17","P335-25"],"805-00/18, glass assembly subregion",sash,alloy)
handle=link(cx,cz,cx-37,cz-75,650,20,8).fuse(cyl(cx,648,cz,16,11,Y))
handle=handle.fuse(cyl(cx-37,629,cz-75,6,22,Y)).fuse(cyl(cx-37,611,cz-75,13,29,Y))
handle=handle.cut(cyl(cx,647,cz,3,15,Y))
pair(lifts,"G33","Window crank",["P329-19"]*2,"804-05/10",handle,rubber)
pair(lifts,"G34","Crank escutcheon",["P329-23"]*2,"804-05/12",journal(cx,660,cz,22,4,9),alloy)

# Door edge weatherstrips. Both nested U profiles stop at the waist.
def frame(y,t,inner):
    x0,x1,low=104+inner,1135-inner,164+inner
    outside=rounded(x0,y,low,x1-x0,t,510,27,Y)
    inside=rounded(x0+8,y-1,low+8,x1-x0-16,t+2,530,19,Y)
    return outside.cut(inside).common(box(100,y-1,160,1050,t+2,441))
pair(weather,"G35","Inner door seal",["P326-04","P326-06"],"804-00/34",frame(675,10,9),rubber)
pair(weather,"G36","Outer door perimeter seal",["P325-61","P326-02"],"804-00/33",frame(665,9,1),rubber)
# Front and rear roof interfaces. Leave the R06 side extrusions with E10.
tx=sx+tip*math.cos(math.radians(angle))+u["screen_section_depth"]*math.sin(math.radians(angle))+m["f_roof_gap"]
lock=u["hinge_face_x"]+m["h_door_gap"]
base=632+rear["sheet"]
def tilt(q):
    return along(q,v(0,761,base),X,u["sail_lean_deg"])
leading=section([(lock-22,13),(tx-29,406),(tx-15,406),(lock-8,13)],-9,16)
leading=leading.cut(section([(lock-18,12),(tx-25,407),(tx-20,407),(lock-13,12)],-5,8))
pair(weather,"G37","Forward sail seal",["P326-17","P326-23"],"804-00/36, 1974 on",tilt(leading),rubber)
# Crossbar seal follows the sloping windshield frame across its upper edge.
top=screen_blank(lo,hi+33,narrow+35,wide,0,0,5)
top=top.cut(screen_blank(lo,hi+18,narrow+19,wide,0,-1,7)).common(box(694,-592,-2,106,1184,10))
put(weather,"G38","Windshield frame top seal","P368-38","811-00/9, upper run only",screen(top),rubber)
def crown(x,dx,z,drop,t):
    return arc_panel([(x,-635,z-drop),((x,0,z),(x,635,z-drop)),
        (x,635,z-drop-t),((x,0,z-t),(x,-635,z-drop-t))],X*dx)
put(weather,"G39","Rear roof seal","P368-57","811-00/14, late roll bar",crown(tx-10,10,1056,21,10),rubber)

# Exterior targa finish. Use the U12 arc for the swept rear bright edge.
def sail(a,h):
    return arc_panel([(lock,0,0),(tx-6,0,419),(tx+176-a,0,419),
          ((tx+227-a,0,167),(1814-a,0,0))],Y*h)
def layer(q,y):
    q.translate(Y*y)
    return tilt(q)
skin=u["sheet"]
lining=sail(0,p["sail_facing"])
pair(decor,"G40","Textured sail facing",["P366-16","P366-18"],"810-00/40",layer(lining,skin),rubber)
trim_y=skin+p["sail_facing"]
sweep=sail(0,3).cut(sail(23,5)).common(box(1200,-3,18,640,12,415))
sweep=sweep.fuse(sail(0,5).cut(sail(5,7)).common(box(1200,-3,18,640,12,415)))
pair(decor,"G41","Curved sail moulding",["P364-14","P364-18"],"810-00/3, optional anodised",layer(sweep,trim_y),bright)
foot=section([(lock+12,7),(1772,7),(1754,17),(lock+16,17)],0,4)
foot=foot.cut(box(lock+25,-1,9,570,3.5,6))
pair(decor,"G42","Sail base moulding",["P364-49","P364-51"],"810-00/13",layer(foot,trim_y),bright)
put(decor,"G43","Targa bar covering","P366-13","810-00/39",crown(tx+11,145,1060.9,21,.9),rubber)
put(decor,"G44","Rear targa bright strip","P364-08","810-00/1",crown(tx+157,17,1063,21,3),bright)

# Two descending runs of the same header seal. Keep them independently
# selectable at the corner joints for cross-section and fit surveys.
post=section([(113,4),(674,412),(692,412),(131,4)],-8,16)
post=post.cut(section([(118,3),(682,413),(689,413),(125,3)],-4,8))
pair(weather,"G45","Windshield pillar seal run",["P368-38"]*2,"811-00/9, same seal as G38",door(post),rubber)

doc.recompute()
(TMP/"glazing-mesh.json").write_text(json.dumps(meshes))
save(TMP/"glazing-draft.json",manifest)
if "--mesh" in sys.argv:sys.exit()
if "--trial" in sys.argv:
    export_checked(TMP/"trial.step",parts)
    sys.exit()
modules=[]
for name,listing in [("front","front-manifest.json"),("center","manifest.json"),("rear","rear-manifest.json"),("upper","upper-manifest.json")]:
    original=App.openDocument(str(HERE/(name+".FCStd")))
    objects=[original.getObject(o["key"]) for o in load(listing)]
    assert all(a and a.Shape.isValid() for a in objects)
    modules.append((name.title()+"Module",objects))
e=App.openDocument(str(HERE/"exterior.FCStd"))
modules.extend((g.Name+"Module",g.Group) for g in [e.Wings,e.Doors,e.Lids,e.RemovableRoof])
b=App.openDocument(str(HERE/"trim.FCStd"))
modules.extend((g.Name+"Module",g.Group) for g in [b.Bumpers,b.Rockers,b.EngineLid,b.SideGrilles])
existing=[a for _,objects in modules for a in objects]
hits=[]
for i,a in enumerate(parts):
    for other in parts[i+1:]+existing:
        ab,bb=a.Shape.BoundBox,other.Shape.BoundBox
        if not ab.intersect(bb):continue
        if any(min(getattr(ab,k+"Max"),getattr(bb,k+"Max"))-max(getattr(ab,k+"Min"),getattr(bb,k+"Min"))<1e-6 for k in "XYZ"):continue
        overlap=a.Shape.common(other.Shape)
        if overlap.Volume>.01:
            hits.append([a.Name,other.Name,round(overlap.Volume,3)])
            print("Collision",hits[-1],overlap.BoundBox,flush=True)
print("Intersections",hits,flush=True)
assert not hits
if "--check" in sys.argv:sys.exit()
doc.saveAs(str(HERE/"glazing.FCStd"))
export_checked(HERE/"glazing.step",parts)
modules.extend((g.Name+"Module",g.Group) for g in [fixed,side,lifts,weather,decor])
export_checked(HERE/"regulators.step",lifts.Group)
export_checked(HERE/"chassis.step",existing+parts)
full=App.newDocument("Open914")
full.Label="Open-914 | 1974 US | R08 | Unmeasured body study"
for title,objects in modules:
    group=full.addObject("App::DocumentObjectGroup",title)
    for source in objects:
        part=full.addObject("Part::Feature",source.Name)
        part.Shape=source.Shape.copy()
        part.Label=source.Label
        for field in ("Tracker","Reference","Maturity","Revision","SourceFile"):
            part.addProperty("App::PropertyString",field,"Open914")
            setattr(part,field,getattr(source,field))
        group.addObject(part)
full.recompute()
full.saveAs(str(HERE/"chassis.FCStd"))
App.closeDocument(full.Name)
native=App.openDocument(str(HERE/"chassis.FCStd"))
for a in existing+parts:
    obj=native.getObject(a.Name)
    assert obj.Tracker==a.Tracker and obj.Label==a.Label and obj.Shape.isValid()
    assert len(obj.Shape.Solids)==1 and abs(obj.Shape.Volume-a.Shape.Volume)<.01
App.closeDocument(native.Name)
App.closeDocument(doc.Name)
read=App.openDocument(str(HERE/"glazing.FCStd"))
assert all(read.getObject(a["key"]).Shape.isValid() for a in manifest)
save(HERE/"glazing-manifest.json",manifest)

print("Glazing complete",len(parts),len(existing+parts))
