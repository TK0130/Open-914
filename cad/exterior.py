"""R06 exterior panels and detachable top. Run before trim.py in FreeCAD Python."""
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

d=load("exterior-dimensions.json")
p=d["study"]
light=load("lighting-dimensions.json")["study"]
front=load("front-dimensions.json")["study"]
rear=load("rear-dimensions.json")["study"]
upper=load("upper-dimensions.json")
u=upper["study"]
doc=App.newDocument("Exterior")
doc.Label="Open-914 | R06 | panel and closure study"
def group(name):
    return doc.addObject("App::DocumentObjectGroup",name)
wings,doors,lids,roof=map(group,["Wings","Doors","Lids","RemovableRoof"])
parts,manifest,meshes=[],[],[]
def put(group,key,name,row,ref,obj,col):
    obj=obj.removeSplitter()
    assert obj.isValid() and len(obj.Solids)==1 and obj.Volume>0,(key,len(obj.Solids),obj.isValid())
    a=doc.addObject("Part::Feature",key)
    a.Label=key+"  "+name
    a.Shape=obj.Solids[0]
    for field,value in dict(Tracker=row,Reference=ref,Maturity="Unmeasured study",Revision="R06",SourceFile="cad/exterior.py").items():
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
def face(points):
    # Each tuple pair denotes the via and end point of a circular edge.
    edges=[]
    start=last=v(*points[0])
    for a in points[1:]:
        if isinstance(a[0],tuple):
            mid,nxt=map(lambda q:v(*q),a)
            edges.append(Part.Arc(last,mid,nxt).toShape())
        else:
            nxt=v(*a)
            edges.append(Part.makeLine(last,nxt))
        last=nxt
    if (last-start).Length>1e-7:edges.append(Part.makeLine(last,start))
    return Part.Face(Part.Wire(edges))


t=p["sheet"]
oy,belt,sr=p["outer_y"],p["belt_z"],p["shoulder_radius"]
bottom=p["bottom_z"]
hx=u["hinge_face_x"]
lock=hx+upper["workshop"]["h_door_gap"]
gap=d["workshop"]["door_gap"]
nose,tail=p["front_cut_x"],rear["tail_x"]
center=v(hx,0,belt-p["front_radius"])
def sweep(f):
    return f.revolve(center,-Y,29)
def flank(x,inside,base):
    # Tangent quarter-circle shoulder shared by door, wing and rear quarter.
    def pts(r):
        h=belt-sr
        a=oy-sr
        return [(x,a+r,h),(x,a+r/math.sqrt(2),h+r/math.sqrt(2)),(x,a,h+r)]
    a,b,c=pts(sr)
    i,j,k=pts(sr-t)
    return face([(x,oy,base),a,(b,c),(x,inside,belt),(x,inside,belt-t),k,(j,i),(x,oy-t,base)])
def limit(x0,x1,low=0):
    return box(x0,-1100,low,x1-x0,2200,1400-low)
def corner_mask(x,y,z,l,w,h,r):
    # Chordal perimeter die on crowned surfaces keeps the trim faces planar.
    pts=[]
    for i,(xx,yy) in enumerate([(x+l-r,y+w-r),(x+r,y+w-r),(x+r,y+r),(x+l-r,y+r)]):
        for j in range(9):
            a=(i+j/8)*math.pi/2
            pts.append((xx+r*math.cos(a),yy+r*math.sin(a),z))
    return prism(pts,Z*h)
def round_die(x,y,z,r,h):
    return prism([(x+r*math.cos(i*math.pi/16),y+r*math.sin(i*math.pi/16),z) for i in range(32)],h*Z)
def wheel_lip(shell,cx,z,r,h,inner):
    # Cylinder punches the wheel opening. Model the rolled edge and the inboard
    # turned flange as one continuous section, trimmed at the rocker height.
    shell=shell.cut(cyl(cx,oy-53,z,r,80,Y))
    section=[(0,inner),(0,oy+3),(3,oy+6),(10,oy+6),(16,oy),(16,oy-t),
             (15,oy-t),(9.5,oy+5),(3.5,oy+5),(t,oy+2.5),(t,inner)]
    edge=Part.Face(poly([(cx+r+a,y,z) for a,y in section])).revolve(v(cx,0,z),-Y,180)
    return shell.fuse(edge.common(limit(cx-r-40,cx+r+40,h)))
front_ids=["S25","S26"]
back_ids=["P301-16","P301-20"]
# A radial trim leaves the rolled shoulder analytic along the slanted nose.
nose_angle=math.degrees(math.asin((hx-nose)/p["front_radius"]))
wing=flank(hx,p["hood_half_width"]+p["lid_gap"],110).revolve(center,-Y,nose_angle)
wing=wing.common(limit(nose-10,hx+1,bottom))
wing=wing.cut(box(-140,650,580,260,89,200))
wing=wheel_lip(wing,front["arch_x"],p["front_arch_z"],p["front_lip_radius"],bottom,807)
# Slant the front lower corner, pierce the US lateral marker and the top signal.
wing=wing.cut(section([(nose-10,130),(nose+106,130),(nose-10,325)],670,190))
mx,mz,spacing=light["marker_x"],light["marker_z"],light["marker_half_pitch"]
for x,z,r in [(mx,mz,17),(mx-spacing,mz,2.5),(mx+spacing,mz,2.5)]:
    wing=wing.cut(cyl(x,oy-15,z,r,28,Y))
wing=wing.cut(corner_mask(light["signal_x"]-76.5,light["signal_y"]-23.5,337,153,47,200,23))
wing=wing.fuse(box(hx-t,781,bottom, t,oy-t-781,407))
for zz in [232,366,523]:
    wing=wing.cut(cyl(hx-4,795,zz,3,9,X))
pair(wings,"E01","US front fender",front_ids,"801-20/6, model-year service number unresolved",wing,"#c67642")
quarter=flank(lock,p["deck_half_width"]+p["lid_gap"],bottom).extrude(X*(tail-lock))
quarter=quarter.cut(box(lock-5,690,620,1818-lock+5,76,80))
quarter=wheel_lip(quarter,u["arch_center_x"],u["arch_center_z"],p["rear_lip_radius"],bottom,u["arch_outer_y"])
quarter=quarter.cut(section([(2400,130),(tail+5,130),(tail+5,298),(2615,242)],758,92))
# The upper return of the US rear lens wraps through the shoulder.
cut_top=light["tail_z"]+light["tail_height"]/2+2
quarter=quarter.cut(rounded(tail-82,808,479,107,35,102,12,Y))
quarter=quarter.cut(section([(tail-82,550),(tail+4,550),(tail+4,cut_top),
                              (tail-72,cut_top),(tail-79,cut_top-3),(tail-82,cut_top-9)],808,38))
# Bent tab below the lamp pocket at the rear end of the quarter.
quarter=quarter.fuse(box(tail-t,726,306,t,oy-726-t,153))
quarter=quarter.cut(cyl(tail-4,766,384,14,7,X))
quarter=quarter.fuse(box(lock,775,bottom,t,oy-t-775,410))
for z in [233,391,551]:
    quarter=quarter.cut(cyl(lock-2,798,z,3,6,X))
pair(wings,"E02","Rear quarter outer panel",back_ids,"801-20/4, narrow body and tail lamp return",quarter,"#bd6c40")

# Bare door shell. The hem leaves a continuous slot for the descending side glass.
door_ids=["P324-06","P324-08"]
x0,x1=hx+gap,lock-gap
span=x1-x0
dy=p["door_inner_y"]
skin=flank(x0,766,bottom).extrude(span*X)
skin=skin.fuse(box(x0,766,belt-14,span,t,14-t))
skin=skin.fuse(box(x0,811,bottom,span,oy-811-t,t))
for x in [x0,x1-t]:
    skin=skin.fuse(box(x,811,bottom+t,t,oy-t-811,409))
# Recess under the paddle, two handle fasteners and a round lock opening.
skin=skin.fuse(rounded(x1-196,oy-12,488,163,12-t,70,19,Y))
skin=skin.cut(rounded(x1-196+t,oy-12+t,488+t,163-2*t,16,70-2*t,18,Y))
for x,z,rad in [(x1-176,531,3.5),(x1-88,531,3.5),(x1-56,511,10)]:
    skin=skin.cut(cyl(x,oy-17,z,rad,24,Y))
# The two-mirror configuration uses the same stud pitch on both shoulders.
ang=light["mirror_angle"]
for sign in [-1,1]:
    die=round_die(light["mirror_x"]+sign*light["mirror_pitch"]/2,0,sr-8,3.5,16)
    skin=skin.cut(along(die,v(0,oy-sr,belt-sr),X,-ang))
pair(doors,"E03","Door skin with folded hems",door_ids,"804-00/1, skin region",skin,"#d78b4e")
def punch(points,rad,y=dy-4,depth=17):
    tool=section([(x0+a,bottom+b) for a,b in points],y,depth)
    edges=[e for e in tool.Edges if abs(e.tangentAt(0).dot(Y))>.999]
    return tool.makeFillet(rad,edges)
panel=box(x0+5,dy,bottom+6,span-10,t,443)
windows=[[(44,221),(193,232),(170,369),(58,369)],
         [(266,233),(578,251),(578,369),(235,369)],
         [(657,259),(903,286),(903,369),(657,369)],
         [(61,39),(248,39),(189,100),(50,176)],
         [(297,39),(913,39),(935,218),(585,164),(328,104)]]
# Form a reveal around each opening, then use the original die for the through cut.
for points in windows:
    inset=[(sum(w[i] for w in points)/len(points)) for i in (0,1)]
    def grow(mm):
        return [(a+math.copysign(mm,a-inset[0]),b+math.copysign(mm,b-inset[1])) for a,b in points]
    panel=panel.fuse(punch(grow(9),25,dy+t,6))
    panel=panel.cut(punch(grow(8),24,dy-1,7))
    panel=panel.cut(punch(points,17))
for x,z,rad in [(209,319,11),(215,356,3.8),(631,327,6),(630,349,5),(630,299,4),
                (955,338,12),(567,199,3),(263,65,4),(950,125,4),(136,412,5),(719,412,5)]:
    panel=panel.cut(cyl(x0+x,dy-5,bottom+z,rad,19,Y))
# R08 hand-winder boss and vertical adjusting slots in the waist rail.
# Blind recesses on the back preserve the pressing's nominal sheet gauge.
wc=load("glazing-dimensions.json")["study"]
cx,cz=wc["crank_x"],wc["crank_z"]
panel=panel.fuse(cyl(cx,dy-5,cz,20,5,Y))
panel=panel.cut(cyl(cx,dy-5+t,cz,20-t,8,Y))
panel=panel.cut(cyl(cx,dy-7,cz,11,11,Y))
panel=panel.cut(cyl(cx-18,dy-7,cz+11,3.2,12,Y))
for x in [wc["divider_x"],wc["rear_guide_x"]]:
    panel=panel.cut(rounded(x-5,699,bottom+444,10,21,9,4))
for x in range(40,1000,109):
    for z in [21,429]:
        panel=panel.cut(cyl(x0+x,dy-4,bottom+z,2.5,12,Y))
panel=panel.fuse(box(x0+5,dy+t,bottom+6,span-10,oy-dy-2*t,t))
panel=panel.fuse(box(x0+5,dy+t,bottom+449-t,span-10,45,t))
panel=panel.fuse(box(x0+5,dy+45,bottom+449,span-10,t,18))
for x in [x0+5,x1-5-t]:
    panel=panel.fuse(box(x,dy+t,bottom+6+t,t,oy-dy-2*t,401))
    panel=panel.fuse(box(x,dy+t,bottom+408,t,60,41-t))
for z in [246,496]:
    for y,dz in [(751.5,0),(703.5,-21),(703.5,21)]:
        panel=panel.cut(cyl(x0, y,z+dz,5,14,X))
panel=panel.cut(rounded(x1-12,708,360,20,48,61,10,X))
for xx in [x0+95,x0+490,x1-95]:
    panel=panel.cut(rounded(xx-18,775,bottom+3,36,9,9,4))
pair(doors,"E04","Pierced inner door pressing",door_ids,"804-00/1, five service openings and R08 winder pressing",panel,"#739ba6")


# Lid skins carry a transverse crown. Sweeping about Y gives the hood the same
# longitudinal curvature as the front wings. Masks preserve the lamp cutaways.
def transverse(x,width,z,rise,thick):
    return face([(x,-width,z),((x,0,z+rise),(x,width,z)),(x,width,z-thick),
                 ((x,0,z+rise-thick),(x,-width,z-thick))])
hw=p["hood_half_width"]
lid_gap=p["lid_gap"]
lamp=load("front-dimensions.json")["workshop"]["body_b_headlamp_gap"]/2
back=front["headlight_back_x"]
hood_end=front["nose_x"]+load("front-dimensions.json")["workshop"]["body_d_front_length"]-lid_gap
def hood_mask(a):
    body=box(nose+a,-hw+a,330,hood_end-nose-2*a,2*(hw-a),360)
    for k in [-1,1]:
        yc=lamp-a if k>0 else -hw-15
        body=body.cut(box(nose-8,yc,300,back-nose+a+8,hw+15-lamp+a,450))
    return body
def hood_sheet(lower,thick):
    return sweep(transverse(hx,hw,belt-lower,p["hood_crown"],thick))
hood=hood_sheet(0,t).common(hood_mask(0))
put(lids,"E05","Front lid outer skin","P314-03","803-00/1, double crown and two headlamp cutouts",hood,"#dfa160")
# Perimeter hat pressing with a dropped web and inner and outer upstands.
def hood_ring(lower,thick,outer,inner):
    return hood_sheet(lower,thick).common(hood_mask(outer)).cut(hood_mask(inner))
frame=hood_ring(t,11,12,54).cut(hood_ring(t-.5,10.5,13,53))
for k in [-1,1]:
    for x in (-263,-216):
        frame=frame.cut(box(x-4,k*649-5,550,8,10,120))
put(lids,"E06","Front lid inner perimeter","P314-03","803-00/1, estimated return depth and hinge holes",frame,"#819eaa")
# The raised leading curve of each pop-up cover leaves the eyebrow region clear.
lamp_width=hw-lamp-lid_gap
lamp_x=light["lid_rear_x"]
lamp_mask=face([(lamp_x,lamp+lid_gap,300),(lamp_x,hw,300),(nose+77,hw,300),
       ((nose+22,lamp+lid_gap+lamp_width/2,300),(nose+77,lamp+lid_gap,300))]).extrude(Z*400)
cover=hood_sheet(0,1.3).common(lamp_mask)
# Turned trailing flange with two reliefs inboard of the outside corners.
lip=hood_sheet(1.3,7).common(box(lamp_x-1.2,lamp+16,300,1.2,lamp_width-24,400))
cover=cover.fuse(lip)
for yy in [lamp+45,hw-45]:
    cover=cover.cut(box(lamp_x-3,yy-7,415,6,14,53))
pair(lids,"E07","Pop-up headlamp cover",["P302-16","P302-19"],"801-20/9, R09 relieved hinge edge",cover,"#c98847")
# Rear trunk lid above the R03 seal return. A separate pressed inner frame has
# a broad central window, hinge holes and a latch landing.
dw=p["deck_half_width"]
run=rear["tail_x"]-math.sqrt(load("rear-dimensions.json")["workshop"]["s_opening_diagonal"]**2-
                            load("rear-dimensions.json")["workshop"]["r_opening_width"]**2)
dl=tail-run
def deck_sheet(offset,thickness):
    return transverse(run,dw,belt-offset,p["deck_crown"],thickness).extrude(X*dl)
def deck_mask(a):
    return corner_mask(run+a,-dw+a,530,dl-2*a,2*dw-2*a,180,max(8,24-a/2))
deck=deck_sheet(0,t).common(deck_mask(0))
put(lids,"E08","Rear trunk lid skin","P320-03","803-10/1, crowned outer sheet",deck,"#e2a562")
def inner_mask(a):
    outer=deck_mask(15+a)
    hole=corner_mask(run+64-a,-dw+79-a,506,dl-141+2*a,2*dw-158+2*a,223,99-a)
    return outer.cut(hole)
rib=deck_sheet(t,13).common(inner_mask(0)).cut(deck_sheet(t-.5,12.5).common(inner_mask(t)))
for k in [-1,1]:
    for x in (run+98,run+144):
        rib=rib.cut(round_die(x,k*656,590,4.5,85))
    for yy in [187,537]:
        rib=rib.cut(round_die(tail-46,k*yy,600,7,65))
for yy in [-31,31]:
    rib=rib.cut(round_die(tail-45,yy,608,3.4,60))
put(lids,"E09","Rear lid inner pressing","P320-03","803-10/1, rolled return and lock drilling",rib,"#7a9ca7")

# Late removable roof. All members are exported together, separately from the roll bar.
rx,rr=p["roof_front_x"],p["roof_back_x"]
rw,rz,rc,rt=[p[k] for k in ["roof_half_width","roof_edge_z","roof_crown","roof_thickness"]]
def roof_blank(offset,thick):
    return transverse(rx,rw,rz-offset,rc,thick).extrude((rr-rx)*X)
def roof_mask(a):
    return corner_mask(rx+a,-rw+a,980,rr-rx-2*a,2*(rw-a),160,24-a*.45)
shell=roof_blank(0,rt).common(roof_mask(0))
shell=shell.fuse(roof_blank(rt,5).common(roof_mask(0)).cut(roof_mask(9)))
# Side attachment strips lie on molded, locally flat mounting lands.
for k in (-1,1):
    y0=rw-38 if k==1 else -rw+12
    shell=shell.fuse(box(rx+45,y0,rz-10,rr-rx-90,26,8))
put(roof,"E10","Removable targa panel","P368-07","811-00/1, late panel with perimeter lip",shell,"#3f5360")
lining=roof_blank(rt,3).common(corner_mask(rx+62,-570,970,rr-rx-125,1140,180,45))
put(roof,"E11","Roof inner lining","P368-15","811-00/2, late lining envelope, check GA applicability",lining,"#90a3a7")
rail=prism([(rx+48,y,z) for y,z in [(rw-38,rz-10),(rw-38,rz-17),(rw-36.5,rz-17),
     (rw-36.5,rz-11.5),(rw-13.5,rz-11.5),(rw-13.5,rz-17),(rw-12,rz-17),(rw-12,rz-10)]],X*(rr-rx-96))
for i in range(7):
    rail=rail.cut(cyl(rx+66+i*(rr-rx-132)/6,rw-25,rz-20,2.2,15))
pair(roof,"E12","Roof lateral attachment strip",["P369-02","P369-06"],"811-00/15-16, late retaining channel",rail,"#96b8c2")
seal=prism([(rx+49,y,z) for y,z in [(rw-36,rz-11.5),(rw-14,rz-11.5),(rw-14,rz-20),
    (rw-10,rz-28),(rw-14,rz-28),(rw-20,rz-22),(rw-31,rz-22),(rw-37,rz-26),
    (rw-39,rz-24),(rw-36,rz-19)]],X*(rr-rx-98))
seal=seal.cut(box(rx+46,rw-32,rz-19,rr-rx-92,14,4))
pair(roof,"E13","Roof side seal",["P369-25","P369-27"],"811-00/20, uncompressed section",seal,"#233849")

doc.recompute()
(TMP/"exterior-mesh.json").write_text(json.dumps(meshes))
save(TMP/"exterior-draft.json",manifest)
if "--mesh" in sys.argv:sys.exit()
modules=[]
for name,listing in [("front","front-manifest.json"),("center","manifest.json"),("rear","rear-manifest.json"),("upper","upper-manifest.json")]:
    original=App.openDocument(str(HERE/(name+".FCStd")))
    objects=[original.getObject(o["key"]) for o in load(listing)]
    assert all(a and a.Shape.isValid() for a in objects)
    modules.append((name.title()+"Module",objects))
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
doc.saveAs(str(HERE/"exterior.FCStd"))
export_checked(HERE/"exterior.step",parts)
export_checked(HERE/"roof.step",roof.Group)
App.closeDocument(doc.Name)
read=App.openDocument(str(HERE/"exterior.FCStd"))
assert all(read.getObject(a["key"]).Shape.isValid() for a in manifest)
save(HERE/"exterior-manifest.json",manifest)

print("Exterior complete",len(parts),len(existing+parts))
