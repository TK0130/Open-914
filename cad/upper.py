"""R05 upper body. Run with FreeCAD Python after the lower three modules."""
import json, math, sys, itertools
from pathlib import Path
from body_tools import *
HERE=Path(__file__).resolve().parent
TMP=HERE.parent/"build"
TMP.mkdir(exist_ok=True)
def load(file):
    return json.loads((HERE/file).read_text(encoding="utf8"))
def save(file,data):
    file.write_text(json.dumps(data,indent=2)+"\n",encoding="utf8",newline="\n")
d=load("upper-dimensions.json")
m,p=d["workshop"],d["study"]
c=load("dimensions.json")
cm,ce=c["manual"],c["estimated"]
f=load("front-dimensions.json")
r=load("rear-dimensions.json")
t,g=p["sheet"],p["post_sheet"]
end=math.sqrt(cm["underbody_d_diagonal"]**2-((cm["underbody_e_front_span"]+cm["underbody_f_rear_span"])/2)**2)+ce["rear_extension"]
doc=App.newDocument("UpperBody")
doc.Label="Open-914 | R05 | upper body study"
def folder(name):
    return doc.addObject("App::DocumentObjectGroup",name)
front,bar,tubs,refs=map(folder,["Scuttle","Targa","Wheelhouses","Checks"])
parts,manifest,meshes,spans=[],[],[],[]
def put(group,key,name,row,ref,obj,col):
    obj=obj.removeSplitter()
    assert obj.isValid() and len(obj.Solids)==1 and obj.Volume>0,(key,len(obj.Solids),obj.isValid())
    a=doc.addObject("Part::Feature",key)
    a.Label=key+"  "+name
    a.Shape=obj.Solids[0]
    for field,value in dict(Tracker=row,Reference=ref,Maturity="Unmeasured study",Revision="R05",SourceFile="cad/upper.py").items():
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
def span(key,a,b,mm,description):
    line=Part.makeLine(a,b)
    assert abs(line.Length-mm)<1e-6,(key,line.Length,mm)
    item=doc.addObject("Part::Feature",key)
    item.Shape=line
    item.Label=key+"   "+str(mm)+" mm"
    refs.addObject(item)
    item.Visibility=False
    spans.append(dict(key=key,start=list(a),end=list(b),mm=mm,interpretation=description))
def section(points,y,dy):
    return prism([(x,y,z) for x,z in points],Y*dy)
def along(shape,origin,axis,angle):
    shape.rotate(v(),axis,angle)
    shape.translate(origin)
    return shape
def arc_panel(points,depth):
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
    return Part.Face(Part.Wire(edges)).extrude(depth)

# Cowl in its own sloped plane. Separate scuttle box below the punched intake.
nose=f["study"]["nose_x"]+f["workshop"]["body_d_front_length"]
half=f["workshop"]["body_c_rear_opening"]/2
z0=p["cowl_front_z"]
sx,sz=p["screen_base_x"],p["screen_base_z"]
slope=math.degrees(math.atan2(sz-z0,sx-nose))
run=math.hypot(sz-z0,sx-nose)
def scuttle(shape):
    return along(shape,v(nose,0,z0),Y,-slope)
skin=prism([(x,y,-t) for x,y in [(0,-half),(0,half),(45,half+25),(run,734),
             (run,-734),(45,-half-25)]],t*Z)
skin=skin.fuse(box(0,-half,-18,t,2*half,18-t)).fuse(box(-14,-half,-18,14,2*half,t))
skin=skin.fuse(box(-14,-half,-18+t,t,2*half,10))
# Recessed center stamping with sixteen obround intake openings.
skin=skin.fuse(rounded(32,-165,-5-t,112,330,5,18))
skin=skin.cut(rounded(32+t,-165+t,-5,112-2*t,330-2*t,9,18-t))
skin=skin.cut([rounded(43,(i-7.5)*19-5,-10,90,10,16,4.95) for i in range(16)])
for k in [-1,1]:
    y=k*189
    skin=skin.fuse(Part.makeCone(17,24,6,v(109,y,-6-t)))
    skin=skin.cut(Part.makeCone(16.4,24.4,7,v(109,y,-6))).cut(cyl(109,y,-10,9,16))
    skin=skin.cut(cyl(77,k*336,-5,4,9))
    for yy in [441,511,581,651]:
        skin=skin.cut(cyl(-7,k*yy,-22,2.6,10))
put(front,"U01","Cowl grille and hood seal channel","P301-08","801-20/2, intake and wiper pockets",scuttle(skin),"#65a1ae")
duct=section([(14,-t),(14,-34),(39,-79),(147,-79),(160,-31),(160,-t),
              (160-t,-t),(160-t,-31),(146,-79+t),(40,-79+t),(14+t,-34),(14+t,-t)],-255,510)
for yy in [-255,255-t]:
    duct=duct.fuse(section([(14,-t),(14,-34),(39,-79),(147,-79),(160,-31),(160,-t)],yy,t))
duct=duct.cut(rounded(58,-151,-88,72,302,20,30))
for yy in [-221,221]:
    duct=duct.cut(cyl(89,yy,-85,10,18))
put(front,"U02","Fresh air trough","P301-05","801-20/1, estimated underside",scuttle(duct),"#477585")

# Glass opening in local coordinates. U follows the screen slope and N is normal to it.
angle=p["screen_rake_from_horizontal_deg"]
ang=math.radians(angle)
depth=p["screen_section_depth"]
L=m["l_screen_center"]
lo=p["screen_bottom_margin"]
hi=lo+L
tip=hi+p["screen_top_margin"]
wide=p["screen_lower_half"]
narrow=m["m_roof_width"]/2
def screen(shape):
    return along(shape,v(sx,0,sz),Y,-angle)
def point(u,y,n=0):
    return v(sx+u*math.cos(ang)-n*math.sin(ang),y,sz+u*math.sin(ang)+n*math.cos(ang))
def rim(a,n,h):
    # Radiused corners with a crowned upper edge and bowed lower glass bed.
    top,base=hi+a,lo-a
    w,b=narrow+a,wide+a
    return arc_panel([(base+45,-b+35,n),((base,0,n),(base+45,b-35,n)),
        ((base+57,b-7,n),(base+84,b,n)),(top-60,w,n),
        ((top-33,w-9,n),(top-20,w-37,n)),((top,0,n),(top-20,-w+37,n)),
        ((top-33,-w+9,n),(top-60,-w,n)),(base+84,-b,n),
        ((base+57,-b+7,n),(base+45,-b+35,n))],Z*h)
def outline(a,n,h):
    w=narrow+p["screen_top_margin"]-a
    b=wide+54-a
    return arc_panel([(a,-b,n),(a,b,n),(108,b,n),(tip-64-a,w,n),
        ((tip-31-a,w-13,n),(tip-21-a,w-42,n)),((tip-a,0,n),(tip-21-a,-w+42,n)),
        ((tip-31-a,-w+13,n),(tip-64-a,-w,n)),(108,-b,n)],Z*h)
frame=outline(0,-depth,depth).cut(rim(15,-depth-2,depth+4))
frame=frame.cut(outline(t,-depth+t,depth-2*t).cut(rim(15+t,-depth,depth+2)))
# Thin offset bond ledge, pierced along the lower arc and sides for trim clips.
ledge=rim(15,-9,t).cut(rim(0,-10,t+2))
for k in [-1,1]:
    for y in (53,211,369,527):
        ledge=ledge.cut(cyl(lo-7+45*(y/(wide-35))**2,k*y,-12,2.2,9))
    for u in (184,316,448,580):
        y=wide+7-(wide-narrow)*(u-lo-84)/(hi-60-lo-84)
        ledge=ledge.cut(cyl(u,k*y,-12,2.2,9))
    for y in (325,493):
        frame=frame.cut(cyl(tip-24,k*y,-depth-2,4,depth+6))
put(front,"U03","Windshield header and inclined A-pillars","P301-05","801-20/1, hollow formed surround",screen(frame),"#417885")
put(front,"U04","Recessed windshield seating flange","P301-05","801-20/1, aperture subregion",screen(ledge),"#d79b53")
span("Screen_l",point(lo,0,-9),point(hi,0,-9),L,"Opening along inclined centerline at bond ledge")
span("Roof_m",point(hi-60,-narrow,-9),point(hi-60,narrow,-9),2*narrow,"Upper side tangencies used as roof edge proxies")
# Lower hinge posts. Hinge mounting faces close a folded channel on each side.
hx=p["hinge_face_x"]
hy=m["i_pillar_pitch"]/2
ids=["P297-36","P297-37"]
bottom=ce["rail_height"]+1.2
post=prism([(x,y,bottom) for x,y in [(-80,614),(hx,614),(hx,771),(hx-19,771),
           (hx-19,771-g),(hx-g,771-g),(hx-g,614+g),(-80,614+g)]],Z*(z0-bottom))
post=post.fuse(box(-80,614+g,bottom,g,133,z0-bottom))
post=post.fuse(box(-80,746,bottom,hx+80-g,g,z0-bottom))
for z in [246,496]:
    for yy,dz in [(hy,0),(hy-48,-21),(hy-48,21)]:
        post=post.cut(cyl(hx-8,yy,z+dz,5,14,X))
    post=post.cut(rounded(-38,610,z-38,87,10,76,22,Y))
post=post.cut(cyl(hx-7,723,386,10,14,X))
post=post.cut(cyl(5,740,378,29,13,Y))
post=post.fuse(rounded(-57,606,318,121,8,101,21,Y))
post=post.cut(rounded(-57+g,606+g,318+g,121-2*g,12,101-2*g,19,Y))
def sill_clearance(obj,x):
    for y in [643,683]:
        obj=obj.cut(box(x-3,y-9,bottom-1,6,18,5.5))
    return obj
post=sill_clearance(post,hx)
pair(front,"U05","Lower A-pillar and hinge face",ids,"801-15/7, switch and hinge references",post,"#4a8095")
span("Pillars_i",v(hx,-hy,246),v(hx,hy,246),2*hy,"Lower outer hinge holes used as assumed pair")
# Boxed shoulders beneath the base of the windshield.
a,b=point(0,0,-depth),point(0,0,-6)
shoulder=section([(-80,z0),(hx,z0),(hx,z0+g),(52,z0+g),(a.x,a.z),(b.x,b.z),
                  (b.x-2,b.z),(a.x-2,a.z),(50,z0+g),(-80,z0+g)],614,120)
shoulder=shoulder.cut(cyl(-16,665,z0-3,20,10))
pair(front,"U06","Cowl corner tie",["P297-38"]*2,"801-15/8, approximate corner return",shoulder,"#79a4b1")

# Front of the footwell, with a cut-back over the center tunnel. The upper
# transverse return sits below the air intake and ties into both hinge posts.
height=502
foot=section([(-232,0),(-230.6,0),(-74,331),(-74,height-t),(25,height-t),
              (25,height),(-74-t,height),(-74-t,331)],-426,852)
foot=foot.cut(box(-250,-123,-1,105,246,96))
for k in [-1,1]:
    yy=426 if k>0 else -614
    foot=foot.fuse(section([(-74-t,331),(-74,331),(-74,height-t),(25,height-t),
                            (25,height),(-74-t,height)],yy,188))
    for yc in (110,329,522):
        w=134 if yc==522 else 159
        y=k*yc-w/2
        foot=foot.fuse(rounded(-74,y,364,8,w,93,18,X))
        foot=foot.cut(rounded(-77,y+t,364+t,11-t,w-2*t,93-2*t,17,X))
    foot=foot.cut(rounded(-51,k*356-74,height-5,56,148,12,25))
    foot=foot.cut(cyl(-18,k*520,height-5,30,12))
foot=foot.cut(cyl(-105,-329,403,25,65,X))
foot=foot.cut(cyl(-105,115,403,17,65,X))
put(front,"U18","Front bulkhead and cowl lower shelf","P301-05","801-20/1, footwell envelope and service ports",foot,"#5b8594")

# Targa crossmember. Both skins follow a transverse crown with folded front and rear edges.
roof=point(tip,0,-depth)
tx=roof.x+m["f_roof_gap"]
wx=end+18
base=632+r["study"]["sheet"]
sill=p["rear_glass_sill_z"]
ph=m["p_backlight_height"]
diag=m["o_backlight_diagonal"]
gw=math.sqrt(diag**2-ph**2)/2
barw=635
def crown(x,length,z,drop,thick):
    return arc_panel([(x,-barw,z-drop),((x,0,z),(x,barw,z-drop)),
        (x,barw,z-drop-thick),((x,0,z-thick),(x,-barw,z-drop-thick))],length*X)
cap=crown(tx,174,1060,21,t)
for xx in [tx,tx+174-t]:
    cap=cap.fuse(crown(xx,t,1060-t,21,27))
for k in [-1,1]:
    for yy in [275,407,555]:
        cap=cap.cut(cyl(tx-3,k*yy,1039-21*(yy/barw)**2,2.7,10,X))
put(bar,"U07","Targa bar outer crown","P301-30","801-20/5, open roof cap",cap,"#54899b")
# A flat pierced web with curved upturned end walls avoids cutting the
# mounting holes through a curved skin. The cap above retains its full crown.
cap_bottom=1060-t-27
az=cap_bottom-21-3-g
liner=box(tx,-barw,az,174,2*barw,g)
for xx in [tx,tx+174-g]:
    liner=liner.fuse(arc_panel([(xx,-barw,az+g),(xx,-barw,cap_bottom-21),
        ((xx,0,cap_bottom),(xx,barw,cap_bottom-21)),(xx,barw,az+g)],X*g))
for k in [-1,1]:
    for yy in (186,376,550):
        liner=liner.cut(rounded(tx+58,k*yy-42,995,40,84,50,18))
    for yy in (415,465):
        liner=liner.cut(cyl(tx+18,k*yy,995,4.5,55))
put(bar,"U08","Targa bar inner closing plate","P298-21","801-15/15",liner,"#84b4ba")
span("Roof_f",roof,v(tx,0,roof.z),m["f_roof_gap"],"Horizontal separation of projected header and forward cap planes")
# Flat backlight seat, based on the virtual sharp corners of its radiused opening.
edges=[(-711,base),(711,base),(636,994),(-636,994)]
web=prism([(wx,y,z) for y,z in edges],X*t)
web=web.cut(rounded(wx-4,-gw-13,sill-13,10,2*gw+26,ph+26,38,X))
web=web.fuse(box(wx+t,-614,base,17,1228,t))
for y in [-471,-237,0,237,471]:
    web=web.fuse(rounded(wx-7,y-78,643,7,156,22,10,X))
    web=web.cut(rounded(wx-7+t,y-78+t,643+t,10,156-2*t,22-2*t,8,X))
web=web.fuse(box(wx,-barw,994,t,2*barw,az-994))
put(bar,"U09","Rear window inner panel","P297-45","801-15/10, upper continuation",web,"#4e7d8b")
reveal=rounded(wx+t,-gw-14,sill-14,11,2*gw+28,ph+28,39,X)
reveal=reveal.cut(rounded(wx+t-1,-gw,sill,14,2*gw,ph,25,X))
reveal=reveal.cut(rounded(wx+2*t,-gw-12.8,sill-12.8,13,2*gw+25.6,ph+25.6,37.8,X))
put(bar,"U10","Rear window seat and return","P297-45","801-15/10, folded aperture edge",reveal,"#d39c55")
span("Rear_p",v(wx+t,0,sill),v(wx+t,0,sill+ph),ph,"Center height of rear window seat")
for k,hand in [(-1,"L"),(1,"R")]:
    span("Rear_o_"+hand,v(wx+t,k*gw,sill),v(wx+t,-k*gw,sill+ph),diag,"Opposite virtual corners before filleting")
# Lock jambs and door switch targets. Lower folded edges land on the sill.
lock=hx+m["h_door_gap"]
sideids=["P301-16","P301-20"]
jamb=prism([(x,y,bottom) for x,y in [(lock,619),(lock+152,619),(lock+152,619+g),
        (lock+g,619+g),(lock+g,761-g),(lock+181,761-g),(lock+181,761),(lock,761)]],Z*(base-bottom))
jamb=jamb.fuse(rounded(lock+g,682,341,8,70,106,12,X))
jamb=jamb.cut(rounded(lock-2,682+g,341+g,10,70-2*g,106-2*g,11,X))
for zz in (369,417):
    jamb=jamb.cut(cyl(lock+3,719,zz,4.6,11,X))
for zz in (264,510):
    jamb=jamb.cut(rounded(lock+35,614,zz-34,66,12,68,26,Y))
jamb=jamb.cut(cyl(lock+95,754,449,22,13,Y))
jamb=jamb.fuse(box(lock+g,619+g,base-g,178,761-619-2*g,g))
jamb=sill_clearance(jamb,lock)
pair(bar,"U11","Lock pillar and sail foot",sideids,"801-20/4, jamb region only",jamb,"#568497")
for k,hand in [(-1,"L"),(1,"R")]:
    span("Door_h_"+hand,v(hx,k*723,386),v(lock,k*723,386),lock-hx,"Switch and striker reference planes")
# Sloped outer sail. A circular trailing transition rolls into the rear fender line.
lean=p["sail_lean_deg"]
def tilt(a):
    return along(a,v(0,761,base),X,lean)
sail=arc_panel([(lock,0,0),(tx-6,0,419),(tx+176,0,419),
          ((tx+227,0,167),(1814,0,0))],t*Y)
# Narrow flange along the leading edge, plus mounting holes along both trim runs.
sail=sail.fuse(section([(lock+2,5),(tx-13,403),(tx+1,403),(lock+16,5)],-12,12))
for zz in [65,170,275,380]:
    xx=lock+(tx-6-lock)*zz/419+25
    sail=sail.cut(cyl(xx,-3,zz,2.4,9,Y))
pair(bar,"U12","Outer sail panel",sideids,"801-20/4, sail region only",tilt(sail),"#71a1b3")
reinforce=section([(lock+27,8),(tx+14,407),(tx+153,407),(tx+215,158),(tx+365,8)],-13.6,g)
for xx,deg,height in [(1267,19,305),(1397,0,318),(1564,-20,268)]:
    # Press three diverging beads with matching cores.
    def bead(inset):
        tool=rounded(-14+inset,-22+inset,0,28-2*inset,10,height-2*inset,11-inset,Y)
        return along(tool,v(xx,0,34+inset),Y,deg)
    reinforce=reinforce.fuse(bead(0)).cut(bead(g))
reinforce=reinforce.fuse(section([(lock+27,8),(tx+365,8),(tx+365,8+g),(lock+28,8+g)],-12,12))
pair(bar,"U13","Ribbed sail reinforcement",["P298-15","P298-18"],"801-15/14, fan beads",tilt(reinforce),"#507584")


# Short corner brackets bridge the inner skin to each inclined reinforcement.
def sail_inside(z):
    rad=math.radians(lean)
    return 761-(12+g)/math.cos(rad)-(z-base)*math.tan(rad)
a,b=sail_inside(az),sail_inside(az-28)
strap=prism([(tx+97,y,z) for y,z in [(barw,az),(a,az),(b,az-28),(b-g,az-28),
            (a-g,az-g),(barw,az-g)]],X*48)
pad=box(tx+97,598,az-g,48,37,g)
strap=strap.fuse(pad).cut(cyl(tx+121,617,az-4,4,12))
pair(bar,"U17","Upper sail corner tie",["P298-25","P298-27"],"801-15/16, corner joint study",strap,"#d9a463")
# Transverse wheel tubs. Each crown is a revolved sheet section with two formed
# circumferential beads and an outboard turned lip. No outer quarter skins.
cx,cz,radius=p["arch_center_x"],p["arch_center_z"],p["arch_radius"]
yi,yo=p["arch_inner_y"],p["arch_outer_y"]
wid=["P297-60","P298-08"]
profile=[(yi+t,0),(yi+20,0),(yi+26,5),(yi+36,5),(yi+42,0),
         (yo-42,0),(yo-36,5),(yo-26,5),(yo-20,0),(yo,0)]
cross=[(cx+radius+q,y,cz) for y,q in profile]+[(cx+radius+t+q,y,cz) for y,q in reversed(profile)]
tub=Part.Face(poly(cross)).revolve(v(cx,0,cz),-Y,180)
lip=Part.Face(poly([(cx+radius+q,y,cz) for y,q in
    [(yo-t,0),(yo,0),(yo,15),(yo-t,15)]])).revolve(v(cx,0,cz),-Y,180)
tub=tub.fuse(lip)
for deg in range(12,180,13):
    a=math.radians(deg)
    tub=tub.cut(cyl(cx+(radius+8)*math.cos(a),yo-4,cz+(radius+8)*math.sin(a),2.6,9,Y))
pair(tubs,"U14","Rear wheelhouse crown and arch lip",wid,"801-15/13, estimated wheel envelope",tub,"#8db2c5")
# Formed cheeks forward and aft of wheel. Folded shelves land against the R14
# engine wall and the R13 luggage wall without duplicating those sheets.
cheek=section([(1320,321),(1438,321),(1524,cz),(2458,cz),(2507,352),(2471,519),
               (2252,586),(1850,586),(1700,610),(1320,610)],yi,t)
cheek=cheek.cut(cyl(cx,yi-2,cz,radius,7,Y))
for xx,zz,rad in [(1406,389,39),(1457,528,19),(1526,523,23),(1596,496,16),
                  (2282,437,21),(2382,358,26),(2398,486,11)]:
    cheek=cheek.cut(cyl(xx,yi-2,zz,rad,9,Y))
for xx,zz,hh in [(1351,458,117),(1558,314,136),(2343,234,169),(2431,278,142)]:
    cheek=cheek.fuse(rounded(xx,yi+t,zz,20,6,hh,9,Y))
    cheek=cheek.cut(rounded(xx+t,yi-2,zz+t,20-2*t,8,hh-2*t,8,Y))
for xx,yy,length,z in [(1380,608+r["study"]["sheet"],556,578),
                      (2000,r["workshop"]["r_opening_width"]/2+r["study"]["sheet"],236,567)]:
    cheek=cheek.fuse(box(xx,yy,z,length,yi-yy,t))
    for pos in range(xx+26,xx+length-12,79):
        cheek=cheek.cut(cyl(pos,(yi+yy)/2,z-2,2.5,8))
cheek=cheek.fuse(box(1320,yi+t,321,t,65,289))
pair(tubs,"U15","Rear inner arch cheek and tie flanges",wid,"801-15/13, forward ports and aft return",cheek,"#588ba1")
# Door-striker shelf above the wheelhouse front region and slotted returns.
bridge=section([(1320,610),(1700,610),(1700,610+t),(1320+t,610+t),
                (1320+t,base),(1320,base)],yi,66)
bridge=bridge.fuse(box(1320+t,yi,base-t,379-t,66,t))
for xx in [1393,1500,1607]:
    bridge=bridge.cut(rounded(xx-36,yi+19,base-4,72,28,8,13))
pair(tubs,"U16","Sail base closing return",wid,"801-15/13, estimated wheelhouse to sail joint",bridge,"#7cabb8")
doc.recompute()
(TMP/"upper-mesh.json").write_text(json.dumps(meshes))
save(TMP/"upper-draft.json",manifest)
if "--mesh" in sys.argv:sys.exit()
modules=[]
for name,listing in [("front","front-manifest.json"),("center","manifest.json"),("rear","rear-manifest.json")]:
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
doc.saveAs(str(HERE/"upper.FCStd"))
export_checked(HERE/"upper.step",parts)
modules.append(("UpperModule",parts))
export_checked(HERE/"chassis.step",existing+parts)
full=App.newDocument("Open914")
full.Label="Open-914 | 1974 US | R05 | Unmeasured body study"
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
read=App.openDocument(str(HERE/"upper.FCStd"))
assert all(read.getObject(a["key"]).Shape.isValid() for a in manifest)
save(HERE/"upper-manifest.json",manifest)
save(HERE/"upper-checks.json",spans)
print("Upper complete",len(parts),len(existing+parts))
