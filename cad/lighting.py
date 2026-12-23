"""R09 US lighting, lifts and mirrors. Run last in FreeCAD Python."""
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

d=load("lighting-dimensions.json")
p=d["study"]
rear=load("rear-dimensions.json")["study"]
doc=App.newDocument("Lighting")
doc.Label="Open-914 | R09 | US lighting, lifts and mirrors"
def group(name):
    return doc.addObject("App::DocumentObjectGroup",name)
pods,drive,signals,tails,mirrors=map(group,["LampPods","LampDrives","FrontSignals","RearLights","DoorMirrors"])
parts,manifest,meshes=[],[],[]
def put(group,key,name,row,ref,obj,col):
    obj=obj.removeSplitter()
    assert obj.isValid() and len(obj.Solids)==1 and obj.Volume>0,(key,len(obj.Solids),obj.isValid())
    a=doc.addObject("Part::Feature",key)
    a.Label=key+"  "+name
    a.Shape=obj.Solids[0]
    for field,value in dict(Tracker=row,Reference=ref,Maturity="Unmeasured study",Revision="R09",SourceFile="cad/lighting.py").items():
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


s=d["J571d_figure_1"]
dark,glass,bright,steel,ochre,amber,red="#283944","#cee5e6","#bfced4","#65869a","#d8a050","#f19a28","#b93032"
seat=p["seat_x"]
height=p["seat_z"]
yc=p["lamp_y"]
angle=p["lift_deg"]
P=v(p["axle_x"],0,p["axle_z"])
M=v(p["crank_x"],0,p["crank_z"])
C=P+v(p["rocker_dx"],0,p["rocker_dz"])
def rotate(q,degrees,origin=P):
    a=q.copy()
    a.rotate(origin,Y,degrees)
    return a
def spin(point,degrees,origin=P):
    return origin+App.Rotation(Y,degrees).multVec(point-origin)
def local(q):
    a=q.copy()
    a.translate(v(seat,yc,height))
    return rotate(a,-angle)
def lathe(points):
    return Part.Face(poly([(x,0,r) for x,r in points])).revolve(v(),X,360)
def tube(x,y,z,r,h,bore,axis=X):
    return Part.makeCylinder(r,h,v(x,y,z),axis).cut(Part.makeCylinder(bore,h+2,v(x,y,z)-axis,axis))
def arm(a,b,y,w,t):
    delta=b-a
    blank=rounded(-w/2,y,-w/2,delta.Length+w,t,w,w/2-.02,Y)
    return along(blank,a,Y,-math.degrees(math.atan2(delta.z,delta.x)))
def translate(q,offset):
    q=q.copy()
    q.translate(offset)
    return q
def around(q,angle):
    a=q.copy()
    a.rotate(v(),X,angle)
    return a
# Reference the flange at X=0 in the deployed lamp's local system.
# J571d figure 1 defines the envelope. The reflector contour is provisional.
A,D,E,R=p["lamp_diameter"],p["lens_root"],s["E"],s["T"]
assert s["A_min"]<=A<=s["A_max"] and s["D_min"]<=D<=s["D_max"]
r=D/2
sag=R-math.sqrt(R**2-r**2)
def lens_x(z):
    return -E-sag+R-math.sqrt(R**2-z**2)
rim=[(-E,r),(-E,A/2-1.5),(-E+1.5,A/2),(-1.5,A/2),(0,A/2-1.5),
     (0,81),(15,72),(32,59),(46,43),(54,29),(56,22),(59,22),(59,0),(-E-sag,0)]
edges=[Part.Arc(v(lens_x(0),0,0),v(lens_x(r/2),0,r/2),v(-E,0,r)).toShape()]
edges+=list(Part.makePolygon([v(x,0,z) for x,z in rim]).Edges)
beam=Part.Face(Part.Wire(edges)).revolve(v(),X,360)
for y,z in [(-12,0),(12,0),(0,15)]:
    tab=box(59,y-s["Z"]/2,z-s["Y"]/2,16,s["Z"],s["Y"]) if y else box(59,-s["Y"]/2,z-s["Z"]/2,16,s["Y"],s["Z"])
    tab=tab.cut(cyl(70,y-2,z,1.4,4,Y) if y else cyl(70,0,z-2,1.4,4))
    beam=beam.fuse(tab)
assert beam.BoundBox.XMax<=s["F_max"]
pair(pods,"L01","US sealed beam",["P444-58"]*2,"905-00/12, 60/50 W. J571d Fig 1 envelope",local(beam),glass)
# Return lip and three drilled ears accommodate the removable retainer.
band=lathe([(-11,84.5),(-11,90.5),(1,90.5),(1,89.3),(-9.6,89.3),(-9.6,84.5)])
for deg in [0,120,240]:
    lug=rounded(-1,-6,90,2,12,10,4,X).cut(cyl(-3,0,95,2.2,7,X))
    band=band.fuse(around(lug,deg))
pair(pods,"L02","Sealed beam retaining ring",["P445-13"]*2,"905-00/16, through MY74",local(band),bright)
# Drawn, open-backed bucket. Pierced radial flange and three cooling windows.
cup=lathe([(1,82),(1,103),(3,103),(3,85),(28,78),(50,66),(62,46),
           (62,34),(60,34),(60,45),(48,64.5),(27,76),(2,82)])
for deg in [0,120,240]:
    cup=cup.cut(around(cyl(-2,0,95,2.2,8,X),deg))
    cup=cup.cut(around(box(21,-13,43,25,26,55),deg+60))
for deg in [46,315]:
    cup=cup.cut(around(cyl(0,0,94,3.2,7,X),deg))
pair(pods,"L03","Pierced aiming bucket",["P444-16","P444-18"],"905-00/2",local(cup),steel)
# Eyelid surround. Roll a short return around the circular opening.
mask=rounded(-15,-104,-101,3,208,202,35,X).cut(cyl(-18,0,0,92,10,X))
mask=mask.fuse(tube(-12,0,0,94,5,92))
for y,z in [(-81,-75),(81,-75),(0,97)]:
    mask=mask.cut(cyl(-16,y,z,2,6,X))
# Formed cheeks extend behind the bezel to shield the sides of the carrier.
for y in [-104,103]:
    cheek=section([(-12,-65),(-12,64),(18,63),(119,0),(139,-15),
                   (139,-43),(87,-57),(11,-65)],y,1)
    for xx,zz in [(12,-24),(99,-26)]:
        cheek=cheek.cut(cyl(xx,y-1,zz,2,4,Y))
    mask=mask.fuse(cheek)
pair(pods,"L04","Headlamp surround",["P445-19","P445-20"],"905-00/18, black",local(mask),dark)
# The cross tube and folded side webs share the same physical hinge axis.
pivot=v(P.x-seat,0,P.z-height)
ymin,ymax=417,630
body=tube(pivot.x,ymin-yc,pivot.z,7,ymax-ymin,4.2,Y)
for sign in [-1,1]:
    yy=99 if sign==1 else -102
    web=section([(3,-15),(3,15),(27,20),(pivot.x+2,pivot.z+6),
                 (pivot.x+2,pivot.z-6),(45,-10)],yy,3)
    web=web.cut(cyl(pivot.x,yy-1,pivot.z,4.2,6,Y))
    web=web.cut(rounded(25,yy-1,-4,33,6,10,4,Y))
    flange=box(3,yy if sign<0 else yy-8,-15,2,11,30)
    body=body.fuse(web).fuse(flange)
# Inner bellcrank takes the fork end of the connecting rod.
A0=spin(C,angle)-v(seat,0,height)
lever=arm(pivot,A0,412-yc,19,5).cut(cyl(pivot.x,411-yc,pivot.z,4.2,7,Y))
lever=lever.cut(cyl(A0.x,411-yc,A0.z,4.2,7,Y))
lever=lever.fuse(cyl(A0.x,417-yc,A0.z,6.3,1,Y)).fuse(cyl(A0.x,400-yc,A0.z,3.95,17.9,Y))
body=body.fuse(lever)
pair(pods,"L05","Hinged carrier and cross tube",["P444-24","P444-26"],"905-00/3, folded webs",local(body),steel)

# Rigid links are sized from the two dead centres. In X,Z a positive
# FreeCAD Y rotation reduces the polar angle.
c1=spin(C,angle)
r0,r1=(C-M).Length,(c1-M).Length
throw=(r1-r0)/2
rod=(r0+r1)/2
def bearing(a):
    return math.degrees(math.atan2(a.z,a.x))
phase=bearing(C-M)+180
travel=phase-bearing(c1-M)
def solve(f):
    B=spin(M+X*throw,-phase+travel*f,M)
    axis=B-P
    dist=axis.Length
    unit=axis/dist
    h=((C-P).Length**2-rod**2+dist**2)/(2*dist)
    rise=math.sqrt(max(0,(C-P).Length**2-h**2))
    joint=P+unit*h+v(unit.z,0,-unit.x)*rise
    delta=(bearing(C-P)-bearing(joint-P)+180)%360-180
    assert abs((joint-B).Length-rod)<1e-6 and abs((joint-P).Length-(C-P).Length)<1e-6
    return B,joint,delta
B0,c0,closed=solve(0)
assert (c0-C).Length<1e-5 and (solve(1)[1]-c1).Length<1e-5
def link(a,b,y,width,t,r):
    return arm(a,b,y,width,t).cut(cyl(a.x,y-1,a.z,r,t+2,Y)).cut(cyl(b.x,y-1,b.z,r,t+2,Y))
crank=link(M,B0,394,18,5,4.2)
crank=crank.fuse(cyl(B0.x,392,B0.z,6.3,2,Y)).fuse(cyl(B0.x,393,B0.z,3.95,16,Y))
pair(drive,"L06","Output crank",["P445-47"]*2,"905-00/30",crank,ochre)
pair(drive,"L07","Headlight push rod",["P445-32"]*2,"905-00/25",link(B0,C,403,17,5,5.5),bright)
for i,a in enumerate([B0,C]):
    bush=tube(a.x,403,a.z,5.45,5,4,Y).fuse(tube(a.x,401.5,a.z,7,1.5,4,Y))
    pair(drive,"L0"+str(8+i),"Rod sleeve "+("upper" if i else "lower"),["P445-33"]*2,"905-00/26",bush,ochre)
# Stamped inner and outer pivot brackets with bored journals and adjustment slots.
for i,y in enumerate([402,632]):
    low=332 if i else 361.2
    wall=rounded(P.x-21,y,low,42,3,P.z-low+8,7,Y)
    wall=wall.cut(section([(P.x-25,P.z),(P.x+1,P.z+7),(P.x+26,P.z+7),
                           (P.x+26,P.z+14),(P.x-25,P.z+14)],y-1,6))
    wall=wall.cut(section([(P.x+5.4,P.z+15),(P.x+5.4,P.z-7),(P.x+24,P.z-28),
                           (P.x+24,P.z+15)],y-1,6))
    wall=wall.cut(cyl(P.x,y-1,P.z,4.2,5,Y))
    for x in [P.x-11,P.x+11]:
        wall=wall.cut(rounded(x-3.5,y-2,low+9,7,7,17,3,Y))
    if i:
        wall=wall.fuse(box(P.x-21,y+3,low,42,3.5,64))
        wall=wall.cut(box(P.x-18,y+3,low+3,36,5,58))
    else:
        wall=wall.fuse(box(P.x-21,389,low,42,y-389,3))
        wall=wall.cut(cyl(P.x-7,395,low-1,2.7,6))
    wall=wall.fuse(cyl(P.x,630 if i else 405,P.z,6,2 if i else 6,Y))
    wall=wall.fuse(cyl(P.x,619 if i else 405,P.z,4,15 if i else 19,Y))
    pair(drive,"L"+str(10+i),("Outer" if i else "Inner")+" hinge bracket",
         ["P444-34" if i else "P444-38"]*2,"905-00/6-7, post-1970",wall,steel)

# Gear case, three matching motor slots and vertical motor can.
gear=cyl(M.x,324,M.z,35,59,Y)
for deg in [0,120,240]:
    lug=rounded(M.x+24,379,M.z-10,27,9,20,8,Y)
    lug=lug.cut(cyl(M.x+p["motor_mount_pitch_radius"],377,M.z,3.3,14,Y))
    gear=gear.fuse(rotate(lug,deg,M))
gear=gear.fuse(cyl(M.x,383,M.z,14,9,Y)).fuse(cyl(M.x,392,M.z,4,8,Y))
# Flat die-cast saddle under the can, with a planar parting face.
gear=gear.fuse(box(M.x-25,324,M.z+19,50,50,17))
gear=gear.fuse(cyl(M.x,348,M.z+36,27,63)).fuse(cyl(M.x,348,M.z+96,28,5))
gear=gear.fuse(cyl(M.x,348,M.z+101,8,5))
pair(drive,"L12","Lift motor and gearbox",["P445-44","P445-41"],"905-00/29, exterior envelope",gear,steel)
knob=cyl(M.x,348,M.z+106,15,12)
for i in range(12):
    t=math.pi*i/6
    knob=knob.cut(cyl(M.x+16*math.cos(t),348+16*math.sin(t),M.z+105,2,15))
pair(drive,"L13","Manual lift knob",["P445-53"]*2,"905-00/33",knob,dark)

# Body b establishes the headlamp pockets. The turn signals instead
# register on the tangent to E01's longitudinal sweep at the aperture.
e0=load("exterior-dimensions.json")["study"]
center_x=load("upper-dimensions.json")["study"]["hinge_face_x"]
rad=e0["front_radius"]
xx,yy=p["signal_x"],p["signal_y"]
theta=math.asin((center_x-xx)/rad)
deck=v(xx,yy,e0["belt_z"]-rad+rad*math.cos(theta))
def on_wing(q):
    return along(q,deck,Y,-math.degrees(theta))
def oval(rx,ry,z,offset=0):
    return poly([(offset+rx*math.cos(math.tau*i/56),ry*math.sin(math.tau*i/56),z) for i in range(56)])
def shell(rows):
    return Part.makeLoft([oval(*row) for row in rows],True,True)
l,w=p["signal_length"]/2,p["signal_width"]/2
bowl=shell([(39,15,-43,8),(65,20,-17),(70,21,-1),(70,21,2)])
bowl=bowl.fuse(shell([(l-1,w-1,2),(l-1,w-1,5)]))
bowl=bowl.cut(shell([(37,13,-41,8),(63,18,-16),(68,19,3),(68,19,7)]))
bowl=bowl.fuse(cyl(15,0,-55,12,13)).cut(cyl(15,0,-56,10,19))
gasket=shell([(l,w,0),(l,w,2)]).cut(shell([(72,22,-1),(72,22,3)]))
cover=shell([(l,w,5),(l-2,w-2,10),(l-8,w-6,13),(l-16,w-9,14)])
cover=cover.cut(shell([(l-4,w-4,4),(l-6,w-6,9),(l-16,w-11,11)]))
# Fine longitudinal prisms terminate before the two recessed screws.
for i in range(-6,7):
    y=i*3.15
    limit=68*math.sqrt(1-(y/22)**2)
    cover=cover.fuse(prism([(-limit,y-1,14),(-limit,y,15.1),(-limit,y+1,14)],X*(2*limit)))
cover=cover.fuse(box(-34,-19,14,1.6,38,1.5))
for x in [-l+11,l-11]:
    bowl=bowl.cut(cyl(x,0,1,2.1,7))
    gasket=gasket.cut(cyl(x,0,-1,2.6,6))
    cover=cover.fuse(cyl(x,0,5,5,6)).cut(cyl(x,0,4,2.3,16)).cut(cyl(x,0,10,4.1,10))
pair(signals,"L14","Turn signal reflector pan",["P450-02"]*2,"905-05/1, two-screw flange",on_wing(bowl),steel)
pair(signals,"L15","Amber turn signal lens",["P450-03"]*2,"905-05/2, US",on_wing(cover),amber)
pair(signals,"L16","Signal base gasket",["P450-04"]*2,"905-05/3",on_wing(gasket),dark)

# Round marker. Horizontal holes locate the body. The lens fixings are vertical.
def on_flank(q):
    return along(q,v(p["marker_x"],e0["outer_y"],p["marker_z"]),Z,90)
r=p["marker_radius"]
marker=lathe([(-14,11),(-14,15),(0,15),(0,r),(6,r),(6,r-3),(3,r-3),(3,11)])
for side in [-1,1]:
    marker=marker.cut(cyl(-1,side*p["marker_half_pitch"],0,2.3,7,X))
    marker=marker.fuse(cyl(3,0,side*26,5,3,X)).cut(cyl(-1,0,side*26,1.9,9,X))
lens=lathe([(6,r-1),(17,r-1),(20,r-3),(21,r-7),(21,0),(18,0),(18,r-6),(16,r-4),(6,r-4)])
for i in range(-10,11):
    y=i*2.65
    high=math.sqrt((r-8)**2-y*y)
    lens=lens.fuse(prism([(21,y-1,-high),(22,y,-high),(21,y+1,-high)],Z*2*high))
for z in [26,-26]:
    lens=lens.fuse(cyl(6,0,z,5.8,14,X))
    lens=lens.cut(cyl(4,0,z,2.2,22,X)).cut(cyl(16,0,z,4.5,10,X))
pair(signals,"L17","Side marker base",["P450-20","P450-21"],"905-05/11",on_flank(marker),bright)
pair(signals,"L18","Amber side marker lens",["P450-22","P450-23"],"905-05/12",on_flank(lens),amber)

# The gridded rear lamp photo gives a roughly 16 by 4.25 inch
# projection. Keep the four optical zones and the outboard bend separate.
ty,tz,H,yt,R=[p[k] for k in ("tail_start","tail_z","tail_height","tail_tangent_y","tail_bend_radius")]
tx=rear["tail_x"]+14
bottom=tz-H/2
def wrap(profile,y):
    pts=[(tx+x,y,tz+z) for x,z in profile]
    wall=prism(pts,Y*(yt-y))
    elbow=Part.Face(poly([(x,yt,z) for x,_,z in pts])).revolve(v(tx-R,yt,0),Z,90)
    return wall.fuse(elbow)
case=rounded(tx-65,ty+3,bottom+4,65,228,H-8,9,X)
case=case.cut(rounded(tx-62,ty+6,bottom+7,68,222,H-14,6,X))
# External gasket seat and bent lip meet a separate side-facing reflector well.
border=rounded(tx-11,ty-20,bottom,11,yt-ty+20,H,8,X)
border=border.cut(rounded(tx-14,ty+6,bottom+7,18,222,H-14,6,X))
border=border.cut(rounded(tx-8,ty+232,bottom+7,11,yt-ty-240,H-14,6,X))
case=case.fuse(border)
for sign in [-1,1]:
    case=case.fuse(wrap([(-3,sign*54),(0,sign*54),(0,sign*47),(-3,sign*47)],ty))
case=case.fuse(box(tx-11,yt-8,bottom+5,11,8,H-10))
case=case.fuse(box(tx-R,yt+R-3.1,bottom,3,2.9,H))
# Socket bores and the dividers between reverse, reflector, stop and turn.
for y,z,r in [(461,526,13),(551,536,7),(609,532,13)]:
    case=case.cut(cyl(tx-70,y,z,r,13,X))
for y in [494,566]:
    case=case.fuse(box(tx-62,y,bottom+7,62,2,H-14))
for y in [412,671]:
    for z in [498,571]:
        case=case.fuse(cyl(tx-29,y,z,3,19,X))
        case=case.fuse(cyl(tx-12.8,y,z,6,1.8,X))
# The return sits inside the cutout at the end of E02, beyond the trunk wall.
well=box(tx-71,yt-20,tz-40,65,83,80)
well=well.cut(box(tx-68,yt-17,tz-37,65,84,74))
well=well.cut(cyl(tx-75,yt+22,tz,13,12,X))
well=well.fuse(box(tx-12,yt-20,tz-40,9,3,80))
case=case.fuse(well.common(cyl(tx-R,yt,bottom-2,R-3,H+4)))
# Return the upper and lower walls around the side-facing chamber.
# A short vertical rib closes the end behind the curved lens.
for sign in [-1,1]:
    ledge=Part.Face(poly([(tx-R+r,yt,tz+sign*z) for r,z in
                          [(9,37),(R-3,37),(R-3,40),(9,40)]])).revolve(v(tx-R,yt,0),Z,90)
    case=case.fuse(ledge)
case=case.fuse(box(tx-R,yt+R-16,tz-40,3,14,80))
pair(tails,"L19","Rear lamp housing and dividers",["P450-31","P450-32"],"905-05/17, four studs",case,dark)
# The clear insert and red moulding are zones of the same lens record.
ids=["P450-33","P450-34"]
white=rounded(tx,ty,bottom+1,11,70,H-2,6,X)
white=white.cut(rounded(tx-1,ty+3,bottom+4,9,64,H-8,4,X))
for i in range(15):
    yy=ty+7+4*i
    white=white.fuse(prism([(tx+11,yy-1.3,tz-45),(tx+12.4,yy,tz-45),(tx+11,yy+1.3,tz-45)],90*Z))
pair(tails,"L20","Reverse lens zone",ids,"905-05/18, clear inboard section",white,glass)
profile=[(0,-53),(8,-53),(11,-50),(11,50),(8,53),(0,53),
         (0,50),(6,50),(8,48),(8,-48),(6,-50),(0,-50)]
color=wrap(profile,ty+70)
color=color.fuse(box(tx,ty+70,tz-50,8,3,100))
color=color.fuse(box(tx-R,yt+R+.1,tz-50,3,8,100))
for y in [ty+140,ty+p["turn_break"]]:
    color=color.fuse(box(tx+11,y-1.4,tz-49,1.5,2.8,98))
# Ribs on the stop and turn sections continue around the outboard corner.
for i in range(-7,8):
    z=6*i
    color=color.fuse(wrap([(11,z-1.1),(12,z),(11,z+1.1)],ty+p["turn_break"]+5))
    color=color.fuse(section([(tx+11,tz+z-1),(tx+12,tz+z),(tx+11,tz+z+1)],ty+145,p["turn_break"]-150))
pair(tails,"L21","US wraparound red lens",ids,"905-05/18, red outboard section",color,red)

# Both base holes are radial to the door shoulder's tangent plane. The
# saddle underside follows the E03 fillet. The mirror head pivots at the stem.
ids=["P358-34","P358-35"]
mx=p["mirror_x"]
sr=e0["shoulder_radius"]
origin=v(mx,e0["outer_y"]-sr,e0["belt_z"]-sr)
def mount(q):
    return along(q,origin,X,-p["mirror_angle"])
pad=rounded(-34,-14,sr-4,68,28,6,4)
pad=pad.cut(cyl(-39,0,0,sr,78,X))
base=rounded(-33,-13,sr+2,66,26,4,4)
for x in [-p["mirror_pitch"]/2,p["mirror_pitch"]/2]:
    pad=pad.cut(cyl(x,0,sr-8,3.5,16))
    base=base.cut(cyl(x,0,sr,3.5,10)).cut(Part.makeCone(3.5,6,2.5,v(x,0,sr+3.5)))
pair(mirrors,"L22","Mirror base pad",["P358-37"]*2,"809-00/8, second pad for optional RH mirror",mount(pad),dark)
# Integral pedestal and angled, radiused elbow. Its end is the yaw pivot.
base=base.fuse(Part.makeCone(12,9,17,v(0,0,sr+6)))
base=base.fuse(cyl(0,0,sr+23,8,18))
base=mount(base)
pin=origin+App.Rotation(X,-p["mirror_angle"]).multVec(v(0,0,sr+41))
# A circular section swept through a tangent 45 degree bend. The mitre at
# the head shares a plane with the pressed housing's yawed inner boss.
bend=18
axis=pin+v(0,bend/math.sqrt(2),-bend/math.sqrt(2))
joint=axis+Z*bend
section_wire=Part.Wire([Part.makeCircle(8,pin,v(0,1,1))])
elbow=Part.Face(section_wire).revolve(axis,-X,45)
base=base.fuse(elbow).fuse(Part.makeCylinder(8,28,joint,Y))
base=base.cut(along(box(-20,0,-18,40,15,36),joint+v(0,25,0),Z,-11))
# Reject a partial boolean result even if the surviving stub is valid.
assert base.BoundBox.XLength>=65.99 and base.BoundBox.YMin<origin.y+30
assert base.BoundBox.YMax>joint.y+24 and base.BoundBox.ZMax>joint.z+7
pair(mirrors,"L23","Mirror foot and pivot arm",ids,"809-00/7, late stem",base,bright)
w,h=p["mirror_glass_width"],p["mirror_glass_height"]
def head(q):
    return along(q,joint+v(0,25,0),Z,-11)
def outline(x,dy,dz,r):
    # Rounded rectangular shoulder sections, narrowing toward the back.
    q=rounded(x,5-dy,-h/2-dz,1,w+2*dy,h+2*dz,r,X)
    return min(q.Faces,key=lambda f:f.CenterOfMass.x).OuterWire
cover=Part.makeLoft([outline(-24,-19,-26,11),outline(-17,-4,-10,18),
                     outline(-6,5,5,14),outline(8,5,5,14)],True,True)
cover=cover.cut(Part.makeLoft([outline(-22,-19,-26,10),outline(-15,-4,-10,17),
                     outline(-5,3,3,12),outline(10,3,3,12)],True,True))
# Flat inner boss for the pivot. Trim it to the transverse stem end.
cover=cover.fuse(cyl(0,0,0,9,2,Y)).cut(cyl(0,-1,0,4,5,Y))
cover=cover.cut(box(-30,-8,-60,50,8,120))
pair(mirrors,"L24","Pressed mirror housing",ids,"809-00/7, ruled shoulder sections",head(cover),bright)
rim=rounded(1,2,-h/2-3,8,w+6,h+6,12,X)
rim=rim.cut(rounded(0,5,-h/2,10,w,h,9,X))
pair(mirrors,"L25","Glass retaining lip",ids,"809-00/7, black insert",head(rim),dark)
flat=rounded(4,5,-h/2,3,w,h,9,X)
sag=p["convex_sag"]
# A shallow cylindrical proxy, with flat tangent cuts around the edge.
mid=5+w/2
convex=arc_panel([(4,5,-h/2),((4+sag,mid,-h/2),(4,5+w,-h/2)),(7,5+w,-h/2),
                  ((7+sag,mid,-h/2),(7,5,-h/2))],Z*h)
# Chordal corner trims avoid cylindrical intersection splines in STEP.
pts=[]
for i,(y,z) in enumerate([(w-4,h/2-9),(14,h/2-9),(14,9-h/2),(w-4,9-h/2)]):
    for j in range(9):
        a=(i+j/8)*math.pi/2
        pts.append((0,y+9*math.cos(a),z+9*math.sin(a)))
convex=convex.common(prism(pts,12*X))
put(mirrors,"L26L","Flat mirror glass L",ids[0],"809-00/7, driver",head(flat).mirror(v(),Y),"#91b5c0")
put(mirrors,"L26R","Convex mirror glass R",ids[1],"809-00/7, optional, radius unknown",head(convex),"#91b5c0")

doc.recompute()
(TMP/"lighting-mesh.json").write_text(json.dumps(meshes))
save(TMP/"lighting-draft.json",manifest)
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
g=App.openDocument(str(HERE/"glazing.FCStd"))
modules.extend((o.Name+"Module",o.Group) for o in [g.FixedGlass,g.DoorGlass,g.Regulators,g.Weatherstrips,g.Brightwork])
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

# Link closure is solved over an entire lift. At each sample, compare
# moving parts against the body, fixed hardware and other moving members.
def sample(f):
    B,j,delta=solve(f)
    yaw=bearing(C-B0)-bearing(j-B)
    state={}
    for a in parts+existing:
        k=a.Name[:3]
        if k in ("L01","L02","L03","L04","L05","L09","E07"):
            q=rotate(a.Shape,delta)
        elif k in ("L06","L08"):
            q=rotate(a.Shape,travel*f,M)
        elif k=="L07":
            q=translate(rotate(a.Shape,yaw,B0),B-B0)
        else:continue
        state[a.Name]=q
    return state,dict(fraction=f,crank_deg=round(travel*f,5),lid_deg=round(delta,5),
                      crank_end=[round(B.x,5),round(B.z,5)],rod_end=[round(j.x,5),round(j.z,5)])
report=[]
shapes={a.Name:a.Shape for a in parts+existing}
bounds={k:q.BoundBox for k,q in shapes.items()}
for i in range(9):
    state,record=sample(i/8)
    report.append(record)
    if i==0:continue
    for name,q in state.items():
        # The lift and pocket structures are mirror pairs. Check both ends
        # of travel on both sides, and intermediate stations on the right.
        if i!=8 and name.endswith("L"):continue
        ab=q.BoundBox
        for a in parts+existing:
            if a.Name in state and (a.Name>=name or a.Name[-1]!=name[-1]):continue
            # Rigid bodies keep their verified internal clearances.
            group={"L06":1,"L08":1,"L07":2}
            if a.Name in state and group.get(name[:3],0)==group.get(a.Name[:3],0):continue
            other=state.get(a.Name,shapes[a.Name])
            bb=other.BoundBox if a.Name in state else bounds[a.Name]
            if not ab.intersect(bb):continue
            if any(min(getattr(ab,k+"Max"),getattr(bb,k+"Max"))-max(getattr(ab,k+"Min"),getattr(bb,k+"Min"))<1e-6 for k in "XYZ"):continue
            overlap=q.common(other)
            if overlap.Volume>.01:
                hits.append([i,name,a.Name,round(overlap.Volume,3)])
                print("Lift contact",hits[-1],overlap.BoundBox,flush=True)
    print("Station",i,record["lid_deg"],flush=True)
assert not hits
assert all(a["lid_deg"]<b["lid_deg"] for a,b in zip(report,report[1:]))
save(TMP/"lift-report.json",report)
if "--check" in sys.argv:sys.exit()
save(HERE/"lift-checks.json",report)
# Both service files retain the chassis coordinates and the original IDs.
service=[a for a in parts+existing if a.Name[:3] in ("E07","F07") or a in pods.Group+drive.Group]
export_checked(HERE/"headlights-closed.step",service)
raised=App.newDocument("Raised")
lift_mesh=[]
for a in service:
    obj=raised.addObject("Part::Feature",a.Name)
    obj.Label=a.Label
    obj.Shape=state.get(a.Name,a.Shape).copy()
    vs,fs=obj.Shape.tessellate(.4)
    col=next((row[2] for row in meshes if row[0]==a.Name),"#c98847" if a.Name.startswith("E") else "#6a9eac")
    lift_mesh.append([a.Name,a.Label,col,[[round(k,3) for k in pt] for pt in vs],fs])
raised.recompute()
export_checked(HERE/"headlights-raised.step",raised.Objects)
(TMP/"raised-mesh.json").write_text(json.dumps(lift_mesh))
App.closeDocument(raised.Name)
doc.saveAs(str(HERE/"lighting.FCStd"))
export_checked(HERE/"lighting.step",parts)
modules.extend((g.Name+"Module",g.Group) for g in [pods,drive,signals,tails,mirrors])

export_checked(HERE/"chassis.step",existing+parts)
full=App.newDocument("Open914")
full.Label="Open-914 | 1974 US | R09 | Unmeasured body study"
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
read=App.openDocument(str(HERE/"lighting.FCStd"))
assert all(read.getObject(a["key"]).Shape.isValid() for a in manifest)
save(HERE/"lighting-manifest.json",manifest)

print("Lighting complete",len(parts),len(existing+parts))
