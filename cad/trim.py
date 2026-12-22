"""R07 bumpers, rockers and engine lid. Run last in FreeCAD Python."""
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

d=load("trim-dimensions.json")
p=d["study"]
rear=load("rear-dimensions.json")["study"]
doc=App.newDocument("Trim")
doc.Label="Open-914 | R07 | bumpers, rockers and engine lid"
def group(name):
    return doc.addObject("App::DocumentObjectGroup",name)
bumpers,rockers,engine,sides=map(group,["Bumpers","Rockers","EngineLid","SideGrilles"])
parts,manifest,meshes=[],[],[]
def put(group,key,name,row,ref,obj,col):
    obj=obj.removeSplitter()
    assert obj.isValid() and len(obj.Solids)==1 and obj.Volume>0,(key,len(obj.Solids),obj.isValid())
    a=doc.addObject("Part::Feature",key)
    a.Label=key+"  "+name
    a.Shape=obj.Solids[0]
    for field,value in dict(Tracker=row,Reference=ref,Maturity="Unmeasured study",Revision="R07",SourceFile="cad/trim.py").items():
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
steel,rubber,apron,slat="#b2c9d2","#273945","#4a606f","#dfbb80"
paint,mesh,liner="#c57745","#344d59","#7896a1"
nose=load("exterior-dimensions.json")["study"]["front_cut_x"]
tail=rear["tail_x"]
def band(depth,w,r,wrap,z,height,t):
    # Parallel offsets keep the wall gauge constant around both quarter bends.
    def envelope(q,base,h):
        return rounded(-wrap-200,-w+q,base,200+wrap+depth-q,2*(w-q),h,r-q)
    return envelope(0,z,height).cut(envelope(t,z-1,height+2)).common(
        box(-wrap,-w-1,z-1,wrap+depth+1,2*w+2,height+2))

for back in [False,True]:
    spec=p["rear" if back else "front"]
    d,w,r,z,h,wrap,g=[spec["depth"],p["bumper_outer_y"],p["bend_radius"],spec["base"],
                      spec["height"],spec["wrap"],spec["guard_y"]]
    def install(s):
        item=s.copy() if back else s.mirror(v(),X)
        item.translate(X*(tail if back else nose))
        return item
    t=p["bumper_sheet"]
    def sweep(base,height,thickness):
        return band(d,w,r,wrap,base,height,thickness)
    # Stop the wide returns short of the quarters. Narrow hems continue to the tips.
    skin=sweep(z,h,t)
    for level in [z,z+h-t]:
        edge=sweep(level,t,12)
        edge=edge.fuse(box(d-35,-713,level,34,1426,t))
        skin=skin.fuse(edge)
    pad=band(d+6,w+6,r+6,wrap+5,z+h,spec["pad"],21)
    pad=pad.fuse(box(d-85,-718,z+h,75,1436,spec["pad"]))
    pad=pad.removeSplitter()
    crown=[e for e in pad.Edges if e.BoundBox.ZMin>z+h+spec["pad"]-.01 and e.BoundBox.XMin>d+5]
    pad=pad.makeFillet(11,crown)
    for side in [-1,1]:
        # Cap fixings and guard studs.
        for y in [113,330,645]:
            skin=skin.cut(cyl(d-23,side*y,z+h-5,3.5,8))
        for offset in [-38,38]:
            skin=skin.cut(cyl(d-6,side*g,z+h/2+offset,5,12,X))
    # Slightly drafted guard with rounded outer corners and a hollow back.
    guard=section([(d,z+10),(d+58,z+10),(d+87,z+33),(d+97,z+h-23),
                   (d+76,z+h-6),(d,z+h-6)],g-44,88)
    guard=guard.makeFillet(9,[e for e in guard.Edges if e.BoundBox.XMin>d+1])
    guard=guard.cut(rounded(d-2,g-31,z+24,49,62,h-45,8,X))
    for offset in [-38,38]:
        guard=guard.fuse(cyl(d,g,z+h/2+offset,10,48,X)).cut(cyl(d-1,g,z+h/2+offset,4,36,X))
    if not back:
        gy,gw,gh=p["grille_y"],p["grille_width"],p["grille_height"]
        gz=z+(h-gh)/2
        for side in [-1,1]:
            skin=skin.cut(rounded(d-5,side*gy-gw/2,gz,10,gw,gh,10,X))
            skin=skin.cut(rounded(d-5,side*99-8,z+102,10,16,9,3,X))
        grate=rounded(d-12,gy-gw/2+1,gz+1,12,gw-2,gh-2,9,X)
        # Vertical backing webs support the eight open horizontal slots.
        pitch=(gh-12)/8
        for i in range(8):
            grate=grate.cut(rounded(d-13,gy-gw/2+6,gz+8+i*pitch,15,gw-12,pitch-4,2,X))
        for off in [-62,48]:
            grate=grate.fuse(box(d-12,gy+off,gz+4,5,4,gh-8))
        put(bumpers,"B01","Front bumper, chrome","P305-05","802-00/15, through MY74",install(skin),steel)
        put(bumpers,"B02","Front rubber top","P304-03","802-00/1",install(pad),rubber)
        pair(bumpers,"B03","Front guard",["P305-36","P305-38"],"802-00/27, US",install(guard),rubber)
        pair(bumpers,"B04","Horn grille",["P364-63","P365-08"],"No auxiliary lamp, item 18",install(grate),slat)
    else:
        # Licence recess is open at the top. Fold side and bottom walls back to a pierced inset.
        floor=z+22
        skin=skin.cut(box(d-50,-212,floor,70,424,h+20))
        pad=pad.cut(box(d-58,-212,z+h-1,75,424,spec["pad"]+3))
        pocket=box(d-50,-212,floor,50,424,h-22)
        pocket=pocket.cut(box(d-50+t,-212+t,floor+t,54,424-2*t,h))
        for side in [-1,1]:
            for level in [floor+17,floor+126]:
                pocket=pocket.cut(rounded(d-55,side*92-10,level,12,20,9,4,X))
        skin=skin.fuse(pocket)
        ty=p["tow_y"]
        skin=skin.cut(cyl(d-5,ty,z+87,19,10,X))
        plug=cyl(d,ty,z+87,23,5,X).fuse(cyl(d-12,ty,z+87,18,12,X))
        plug=plug.cut(cyl(d-14,ty,z+87,15,15,X))
        put(bumpers,"B05","Rear bumper, chrome","P306-04","802-00/38, MY74",install(skin),steel)
        put(bumpers,"B06","Rear rubber top","P304-15","802-00/5",install(pad),rubber)
        pair(bumpers,"B07","Rear guard",["P306-27","P306-28"],"802-00/44, US",install(guard),rubber)
        put(bumpers,"B08","Tow socket plug","P306-15","802-00/43",install(plug),rubber)

    # Folded apron with an inset lower edge and pierced top return.
    ht=139 if back else 138
    bottom=z-5-ht
    a=p["apron_sheet"]
    def skirt(level,height,width):
        return band(66,835,135,wrap+35,level,height,width)
    val=skirt(bottom,ht,a)
    for level in [bottom,bottom+ht-a]:
        val=val.fuse(skirt(level,a,8)).fuse(box(42,-699,level,24,1398,a))
    for y in [-630,-376,-149,149,376,630]:
        val=val.cut(rounded(48,y-6,z-9,8,12,6,3))
    if back:
        for y in [-464,-330,-198,-66,66,198,330,464,591]:
            val=val.fuse(rounded(66,y-12,bottom+22,6,24,ht-44,10,X))
            val=val.cut(rounded(61,y-11,bottom+23,10,22,ht-46,9,X))
        yy=p["exhaust_y"]
        val=val.cut(cyl(30,yy,bottom+17,57,56,X)).cut(box(30,yy-57,bottom-1,56,114,18))
        put(bumpers,"B10","Rear valance, left exhaust relief","P305-49","802-00/31",install(val),apron)
    else:
        for side in [-1,1]:
            y=side*381
            val=val.fuse(cyl(66,y,bottom+41,34,10,X))
            val=val.cut(cyl(62,y,bottom+41,33,13,X)).cut(cyl(68,y,bottom+41,20,10,X))
            for yy in [142,551]:
                val=val.fuse(rounded(66,side*yy-83,bottom+73,5,166,22,10,X))
                val=val.cut(rounded(63,side*yy-82,bottom+74,7,164,20,9,X))
        put(bumpers,"B09","Front valance, standard","P304-23","802-00/9",install(val),apron)

# The sill cover is removable. Transfer C10's clip pattern and C08's jack center.
center=load("dimensions.json")
m,c=center["manual"],center["estimated"]
end=math.sqrt(m["underbody_d_diagonal"]**2-((m["underbody_e_front_span"]+m["underbody_f_rear_span"])/2)**2)+c["rear_extension"]
cx=end-c["jack_x_from_rear"]
x0=c["corner_radius"]-c["front_extension"]
y0=m["body_u_inner_span"]/2+c["rail_width"]
x1,x2,y,t=p["rocker_start"],p["rocker_end"],p["rocker_y"],p["rocker_sheet"]
edge=c["rail_height"]-3.8
profile=[(y0+7,edge),(y-15,edge),(y,132),(y,39),(y-18,13),(y0+6,4),
         (y0+6,4-t),(y-18+t*.5,13-t),(y+t,39-t*.3),(y+t,132+t*.3),
         (y-15+t*.5,edge+t),(y0+7,edge+t)]
cover=prism([(x1,yy,zz) for yy,zz in profile],X*(x2-x1))
for pos in [x0+90,x0+325,x0+560,x0+795,x0+1030,end-80]:
    cover=cover.cut(cyl(pos,y0+12,edge-2,3.2,6))
for pos in [x1+14,x2-14]:
    for level in [60,116]:cover=cover.cut(cyl(pos,y-2,level,2.7,6,Y))
for pos in [x1+172,690,x2-172]:
    cover=cover.cut(rounded(pos-8,755,0,16,9,12,4))
cover=cover.cut(rounded(cx-26,y-4,50,52,10,52,7,Y))
pair(rockers,"B11","Outer rocker cover",["P302-23","P302-24"],"801-20/10, C10 clip pattern",cover,apron)
cap=rounded(cx-30,y+t,46,60,7,60,10,Y)
cap=cap.makeFillet(4,[e for e in cap.Edges if e.BoundBox.YMin>y+t+6.99])
cap=cap.fuse(rounded(cx-25,y-12,51,50,12+t,50,6,Y))
cap=cap.cut(rounded(cx-22,y-13,54,44,17,44,4,Y)).cut(box(cx-10,y-13,45,20,18,10))
pair(rockers,"B12","Jack aperture cap",["P302-25"]*2,"801-20/10-1, see S16",cap,rubber)

# The solid half of the engine lid faces the rear glass. Its aft lattice
# carries a removable expanded-metal screen over five flanged windows.
ref=load("rear-dimensions.json")["workshop"]
start=p["engine_front"]
stop=tail-math.sqrt(ref["s_opening_diagonal"]**2-ref["r_opening_width"]**2)-p["engine_gap"]
w,z,t=p["lid_half_width"],p["engine_skin_z"],p["engine_sheet"]
length=stop-start
vent=p["vent_length"]
vx=stop-vent
def rim(x,y,z,dx,dy,h,r,t):
    return rounded(x,y,z,dx,dy,h,r).cut(rounded(x+t,y+t,z-1,dx-2*t,dy-2*t,h+2,r-t))
lid=rounded(start,-w,z-t,length,2*w,t,10)
lid=lid.fuse(rim(start,-w,z-16,length,2*w,16,10,t))
lid=lid.fuse(rim(start,-w,z-16,length,2*w,t,10,8))
span=(2*w-34)/5
for i in range(5):
    left=-w+17+i*span+10
    lid=lid.fuse(rounded(vx+9,left,z-10,vent-23,span-20,10,12))
    lid=lid.cut(rounded(vx+9+t,left+t,z-11,vent-23-2*t,span-20-2*t,13,12-t))
for side in [-1,1]:
    # Underside channels, hinge seats and screen stud holes.
    y=side*435
    rail=rounded(start+12,y-25,z-17,vx-start-20,50,16,9)
    rail=rail.cut(rounded(start+13,y-24,z-16,vx-start-22,48,18,8))
    for x in [start+35,start+82]:
        rail=rail.cut(cyl(x,y,z-19,4.5,6))
    for x in [start+143,start+218]:
        rail=rail.cut(rounded(x-24,y-12,z-19,48,24,6,10))
    lid=lid.fuse(rail)
    for x in [vx+22,stop-26]:
        lid=lid.cut(cyl(x,side*(w-15),z-4,2.6,8))
put(engine,"B13","Engine compartment lid","P317-03","803-05/1, five flanged openings",lid,paint)

def screen(x,y,dx,dy):
    # Perforated sheet surrogate. Build the inner wires directly in the
    # planar face before extrusion to avoid hundreds of sequential cuts.
    Z0=z
    wires=[poly([(x,y,Z0),(x+dx,y,Z0),(x+dx,y+dy,Z0),(x,y+dy,Z0)])]
    n=max(1,int((dy-12)/p["mesh_pitch"]))
    rows=p["mesh_rows"]
    a,b=(dx-12)/rows,(dy-12)/n
    for i in range(rows):
        for j in range(n-(i%2)):
            xx,yy=x+6+(i+.5)*a,y+6+(j+.5+.5*(i%2))*b
            wires.append(poly([(xx-a*.44,yy,Z0),(xx,yy+b*.46,Z0),
                               (xx+a*.44,yy,Z0),(xx,yy-b*.46,Z0)]))
    return Part.Face(wires).extrude(Z*1.5)

grille=screen(vx,-w+8,vent-7,2*w-16)
for side in [-1,1]:
    for x in [vx+22,stop-26]:
        grille=grille.cut(cyl(x,side*(w-15),z-1,2.6,4))
put(engine,"B14","Center engine grille","P317-08","803-05/4, coarse mesh",grille,mesh)
trim=section([(vx-4,z),(vx,z),(vx,z+1.5),(vx+6,z+1.5),(vx+6,z+4),(vx-4,z+4)],-w+8,2*w-16)
put(engine,"B15","Grille leading edge strip","P317-10","803-05/5",trim,rubber)
si,so=w+p["engine_gap"],p["side_outer_y"]
width=so-si
wing=rounded(start,si,z-t,length,width,t,7)
wing=wing.fuse(rim(start,si,z-13,length,width,13,7,t))
wing=wing.cut(rounded(vx+8,si+10,z-3,vent-21,width-20,6,8))
for x in [start+45,start+193]:
    wing=wing.cut(cyl(x,so-14,z-4,3.5,7))
pair(sides,"B16","Fixed engine side cover",["P302-50","P302-47"],"801-20/21",wing,paint)
pair(sides,"B17","Lateral engine grille",["P317-16","P317-18"],"803-05/9, coarse mesh",
     screen(vx,si+4,vent-7,width-8),mesh)
bead=prism([(vx,y,zz) for y,zz in [(si,z),(si+4,z),(si+4,z+1.5),(si+10,z+1.5),
           (si+10,z+4),(si,z+4)]],X*(vent-7))
pair(sides,"B18","Lateral grille piping",["P317-20","P317-21"],"803-05/10",bead,rubber)

# Splash tray with drained end wells, drawn ribs and a turned upper lip.
base=p["tray_floor"]
tx,tw=vx-13,w-28
tl=stop-tx-13
tray=rounded(tx,-tw,base,tl,2*tw,48,23)
tray=tray.cut(rounded(tx+2,-tw+2,base+2,tl-4,2*tw-4,50,21))
tray=tray.fuse(rim(tx-6,-tw-6,base+46,tl+12,2*tw+12,2,29,8))
for i in range(-4,5):
    y=i*101
    tray=tray.fuse(rounded(tx+24,y-12,base+2,tl-48,24,11,10))
    tray=tray.cut(rounded(tx+26,y-10,base-1,tl-52,20,12,8))
dx,dy=tx+tl*.5,tw-45
for sign in [-1,1]:
    tray=tray.cut(cyl(dx,sign*dy,base-2,18,8))
    for x in [tx+30,tx+tl-50]:
        tab=box(x,tw+4,base+46,20,2,z-16-base-46)
        tab=tab.fuse(box(x,tw+6,z-18,20,21,2)).cut(cyl(x+10,tw+16,z-20,3,6))
        tray=tray.fuse(tab if sign==1 else tab.mirror(v(),Y))
put(engine,"B19","Rain tray","P318-17","803-05/34, four-cylinder cars",tray,liner)
funnel=Part.makeCone(10,17,23,v(dx,dy,base-21)).fuse(cyl(dx,dy,base+2,22,3))
funnel=funnel.fuse(cyl(dx,dy,base-43,10,22))
funnel=funnel.cut(Part.makeCone(8,16,27,v(dx,dy,base-21))).cut(cyl(dx,dy,base-45,8,25))
pair(engine,"B20","Rain drain funnel",["P318-25"]*2,"803-05/37",funnel,rubber)
plate=rounded(start+15,435-20,z-20,90,40,3,6)
for x in [start+35,start+82]:
    plate=plate.cut(rounded(x-8,430,z-22,16,10,8,4))
for y in [415,452]:
    ear=section([(start+15,z-20),(start-3,z-29),(start+4,z-46),
                 (start+34,z-46),(start+76,z-20)],y,3)
    ear=ear.cut(cyl(start+12,y-1,z-35,5,6,Y))
    plate=plate.fuse(ear)
pair(engine,"B21","Lid hinge leaf",["P317-56","P317-59"],"803-05/28, static",plate,slat)

doc.recompute()
(TMP/"trim-mesh.json").write_text(json.dumps(meshes))
save(TMP/"trim-draft.json",manifest)
if "--mesh" in sys.argv:sys.exit()
modules=[]
for name,listing in [("front","front-manifest.json"),("center","manifest.json"),("rear","rear-manifest.json"),("upper","upper-manifest.json")]:
    original=App.openDocument(str(HERE/(name+".FCStd")))
    objects=[original.getObject(o["key"]) for o in load(listing)]
    assert all(a and a.Shape.isValid() for a in objects)
    modules.append((name.title()+"Module",objects))
e=App.openDocument(str(HERE/"exterior.FCStd"))
modules.extend((g.Name+"Module",g.Group) for g in [e.Wings,e.Doors,e.Lids,e.RemovableRoof])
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
doc.saveAs(str(HERE/"trim.FCStd"))
export_checked(HERE/"trim.step",parts)
modules.extend((g.Name+"Module",g.Group) for g in [bumpers,rockers,engine,sides])
export_checked(HERE/"engine-lid.step",engine.Group+sides.Group)
export_checked(HERE/"chassis.step",existing+parts)
full=App.newDocument("Open914")
full.Label="Open-914 | 1974 US | R07 | Unmeasured body study"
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
read=App.openDocument(str(HERE/"trim.FCStd"))
assert all(read.getObject(a["key"]).Shape.isValid() for a in manifest)
save(HERE/"trim-manifest.json",manifest)

print("Trim complete",len(parts),len(existing+parts))
