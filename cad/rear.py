"""Rear structure and full registered body study. Run inside FreeCAD's Python."""
import json, math, itertools, sys
from pathlib import Path
import FreeCAD as App
import Part, Import
from body_tools import *
HERE=Path(__file__).resolve().parent
TMP=HERE.parent/"build"
TMP.mkdir(exist_ok=True)
load=lambda file:json.loads((HERE/file).read_text(encoding="utf8"))
center=load("dimensions.json")
m=center["manual"]
C=center["estimated"]
join=math.sqrt(m["underbody_d_diagonal"]**2-((m["underbody_e_front_span"]+m["underbody_f_rear_span"])/2)**2)+C["rear_extension"]
d=load("rear-dimensions.json")
m,p=d["workshop"],d["study"]
tail=p["tail_x"]
wall=tail-m["q_floor_run"]
W=m["r_opening_width"]/2
lip=p["rear_lip_z"]
seal=tail-math.sqrt(m["s_opening_diagonal"]**2-(2*W)**2)
high,low=p["high_floor_z"],p["low_floor_z"]
s0,s1=p["slope_start_x"],p["slope_end_x"]
t,g,h=p["sheet"],p["longitudinal_gauge"],p["console_gauge"]
A,B=p["rail_inner_y"],p["arch_landing_y"]
px,pz=p["pivot_x"],p["pivot_z"]
tx,ty,th=p["tower_x"],p["tower_y"],p["tower_height"]
shelf=p["shelf_z"]
doc=App.newDocument("RearStructure")
doc.Label="Open-914 | rear module | provisional geometry"
def group(key,label):
    a=doc.addObject("App::DocumentObjectGroup",key)
    a.Label=label
    return a
rails=group("Rails","01   Rear longitudinals")
bay=group("EngineBay","02   Engine compartment")
mounts=group("Consoles","03   Suspension and engine supports")
trunk=group("Luggage","04   Rear trunk")
refs=group("Checks","05   Workshop references")
parts,manifest,meshes,spans=[],[],[],[]
def put(folder,key,name,row,ref,shape,col):
    shape=shape.removeSplitter()
    assert len(shape.Solids)==1 and shape.isValid() and shape.Volume>0,(key,len(shape.Solids),shape.isValid())
    shape=shape.Solids[0]
    obj=doc.addObject("Part::Feature",key)
    obj.Label=key+"  "+name
    obj.Shape=shape
    for field,val in dict(Tracker=row,Reference=ref,Maturity="Unmeasured study",SourceFile="cad/rear.py",Revision="R04").items():
        obj.addProperty("App::PropertyString",field,"Open914")
        setattr(obj,field,val)
    folder.addObject(obj)
    parts.append(obj)
    manifest.append(dict(key=key,name=name,row=row,reference=ref,volume_mm3=round(shape.Volume,2)))
    vs,fs=shape.tessellate(.45)
    meshes.append([key,name,col,[[round(k,3) for k in pt] for pt in vs],fs])
    print(key,name,flush=True)

def span(key,a,b,value):
    line=Part.makeLine(a,b)
    assert abs(line.Length-value)<1e-6
    ob=doc.addObject("Part::Feature",key)
    ob.Label=f"{key}   {value:g} mm"
    ob.Shape=line
    refs.addObject(ob)
    ob.Visibility=False
    spans.append(dict(key=key,start=list(a),end=list(b),mm=value))
def band(x,y,z,length,width,height,rad=7):
    return rounded(x,y,z,length,width,height,rad)
def ribs(sheet,z,fields):
    # Press up with a matching underside pocket, leaving a finite crown.
    if not fields:return sheet
    tops=[]; cores=[]
    for x,y,dx,dy,dz,r in fields:
        tops.append(band(x,y,z,dx,dy,dz,r))
        cores.append(band(x+t,y+t,z-2*t,dx-2*t,dy-2*t,dz+t,r-t))
    return sheet.fuse(tops).cut(cores)
def section(x,inside,outside,z0,z1,offset):
    a,b=inside+offset,outside-offset
    u,w=z0+offset,z1-offset
    c=9-offset*.55
    return poly([(x,y,z) for y,z in [(a,u+c),(a+c,u),(b-c,u),(b,u+c),
                  (b,w-c),(b-c,w),(a+c,w),(a,w-c)]])
# Closed box through the kick-up. The shell is hollow and open at both cut planes.
rail_stations=[(join,614,730,-1,158),(join+22,614,730,-1,158),
    (1490,A,B,111,275),(1690,A,B,111,275),(1890,A,B,300,high-t),
    (s0,A,B,300,high-t),(s1,A,B,211,low-t),(tail,A,B,211,low-t)]
def rail_loft(q):
    # Explicit planes keep the closed folded section analytic through STEP export.
    rings=[section(*a,q) for a in rail_stations]
    faces=[Part.Face(rings[0]),Part.Face(rings[-1])]
    for left,right in zip(rings,rings[1:]):
        for a,b in zip(left.Edges,right.Edges):
            u,v0=a.Vertexes
            w,z=b.Vertexes
            faces.append(Part.Face(Part.makePolygon([u.Point,v0.Point,z.Point,w.Point,u.Point])))
    shell=Part.makeShell(faces)
    shell.sewShape()
    shape=Part.makeSolid(shell)
    if shape.Volume<0:shape.reverse()
    assert shape.isValid()
    return shape
rail=rail_loft(0).cut(rail_loft(g))
for x,z,r in [(1520,217,16),(1810,305,20),(2020,372,24),(2150,366,16),(2420,256,16),(2610,256,16)]:
    rail=rail.cut(cyl(x,A-5,z,r,B-A+10,Y))
for x in [1714,1752,1844,1874]:
    z=123+(x-1690)*.90
    rail=rail.fuse(rounded(x-6,A-5,z+16,12,5,79,5,Y))
    rail=rail.cut(rounded(x-6+g,A-5+g,z+16+g,12-2*g,9,79-2*g,3,Y))
# The R01 rear wall ends at the front edge of the upper cabin back panel.
x0=join+18
fh=C["firewall_height"]
fire=prism([(x,-614,z) for x,z in [(x0-t,fh),(x0,fh),(x0,632),(x0+19,632),(x0+19,632+t),(x0-t,632+t)]],Y*1228)
for y in (-463,-155,155,463):
    fire=fire.fuse(rounded(x0,y-124,329,10,248,229,21,X))
    fire=fire.cut(rounded(x0-3,y-124+t,329+t,13-t,248-2*t,229-2*t,20,X))
for y,rad in [(-546,17),(-63,18),(63,18),(546,17)]:
    fire=fire.cut(cyl(x0-5,y,289,rad,12,X))
put(bay,"R01","Upper cabin back panel","P297-45","801-15/10",fire,"#497f8d")

# Full rear floor, including the high forward shelf, transverse step and lower luggage pan.
stations=[(wall,high),(s0,high),(s1,low),(tail,low)]
pan=prism([(x,-W,z) for x,z in stations]+[(x,-W,z-t) for x,z in reversed(stations)],2*W*Y)
fields=[]
for i in range(-4,5):
    fields.append((wall+22,i*99-11,166,22,7,9))
for i in [-6,-5,-3,-2,-1,0,1,2,3,5,6]:
    fields.append((s1+32,i*100-12,tail-s1-65,24,8,10))
pan=ribs(pan,high,fields[:9])
pan=ribs(pan,low,fields[9:])
for k in [-1,1]:
    pan=pan.cut(cyl(tx,k*ty,high-10,71,20))
    x,y=tail-172,k*399
    # Drawn annular lands around drain ports.
    pan=pan.fuse(Part.makeCone(69,60,8,v(x,y,low)))
    pan=pan.cut(Part.makeCone(68,59,8,v(x,y,low-t))).cut(cyl(x,y,low-6,43,22))
    pan=pan.cut(cyl(tail-58,k*647,low-4,8,9))
put(trunk,"R02","US rear luggage floor","P294-49","801-10/(10) US / PP335 region",pan,"#9bbbc8")
# Sloped trunk wall with a lip at the forward weatherstrip station.
delta=wall-seal
part=prism([(x,-W,z) for x,z in [(wall,high),(wall,lip-t),(seal,lip-t),(seal,lip),
                   (wall+t,lip),(wall+t,high)]],2*W*Y)
for j in range(-5,6):
    yy=j*103
    part=part.fuse(rounded(wall-8,yy-13,high+18,8,26,122,10,X))
    part=part.cut(rounded(wall-8+t,yy-13+t,high+18+t,12,26-2*t,122-2*t,9,X))
put(trunk,"R03","Forward trunk closing wall","P294-49","Raised trunk front and seal ledge",part,"#537f91")
# Rear lamp panel with formed return, lock barrel and bumper access holes.
face=prism([(x,-W-43,z) for x,z in [(tail,202),(tail+t,202),(tail+t,lip),
           (tail-17,lip),(tail-17,lip-t),(tail,lip-t)]],Y*(2*W+86))
for k in (-1,1):
    # Rear-facing lamp recess with a narrow return into the luggage compartment.
    rim=rounded(tail-7,k*542-118.2,480.8,7,236.4,107.4,9.2,X)
    face=face.fuse(rim).cut(rounded(tail-9,k*542-117,482,15,234,105,8,X))
    for y,z,rad in [(631,243,9),(631,343,9),(163,446,8),(412,534,4),(671,534,4)]:
        face=face.cut(cyl(tail-4,k*y,z,rad,12,X))
face=face.fuse(rounded(tail-3,-47,509,3,94,64,17,X))
face=face.cut(cyl(tail-6,0,541,17,12,X))
for yy in (-32,32):
    face=face.cut(cyl(tail-6,yy,541,3.5,12,X))
for z,wd,ht in [(264,1030,24),(411,1300,20)]:
    face=face.fuse(rounded(tail+t,-wd/2,z,8,wd,ht,8,X))
    face=face.cut(rounded(tail-2,-wd/2+t,z+t,10,wd-2*t,ht-2*t,6,X))
put(trunk,"R04","Rear cross panel and lamp apertures","P301-09","PP334 / 801-20/3",face,"#527e91")
# Shaped engine heat shield beneath the high trunk region.
shield=prism([(x,-437,z) for x,z in [(wall+11,364),(wall+60,409),(s0-10,409),(s1-13,278),
 (s1+88,278),(s1+88,278+t),(s1-13,278+t),(s0-10,409+t),(wall+60,409+t),(wall+11,364+t)]],Y*874)
for j in [-3,-2,-1,0,1,2,3]:
    shield=shield.fuse(rounded(wall+73,j*119-10,403,118,20,6,8))
    shield=shield.cut(rounded(wall+73+t,j*119-10+t,403+t,118-2*t,20-2*t,10,6))
put(bay,"R05","Underslung heat shield","P295-12","801-10/17",shield,"#89a4ab")
for hand,k in [("L",-1),("R",1)]:
    def pair(folder,key,name,ids,ref,shape,col):
        obj=shape if k==1 else shape.mirror(v(),Y)
        put(folder,key+hand,name+" "+hand,ids[0 if k<0 else 1],ref,obj,col)
    rid=["P294-03","P294-11"]
    cid=["P294-23","P294-19"]
    wid=["P297-60","P298-08"]
    pair(rails,"R06","Rising box section",rid,"801-10/1 rear continuation / PP351",rail,"#30667c")
    # Inner ear: drawn triangular cheek, bored pivot barrel and two gussets back to the rail.
    web=prism([(px+x,404,pz+z) for x,z in [(-71,180),(62,180),(58,82),(28,-6),
        (18,-21),(-13,-24),(-28,-12),(-39,30)]],Y*h)
    web=web.fuse(cyl(px,397,pz,21,24,Y))
    web=web.cut(cyl(px,390,pz,8,39,Y))
    web=web.cut(cyl(px+10,398,pz+108,17,12,Y))
    for startx in [px-38,px+30]:
        web=web.fuse(prism([(startx,y,z) for y,z in [(404+h,122),(404+h,251),(A,250),(A,134)]],X*h))
    web=web.fuse(box(px-70,A-h,131,131,h,128))
    web=web.fuse(box(px-70,404+h,251,131,A-404-2*h,h))
    for x in [-52,47]:
        web=web.cut(cyl(px+x,402,225,4,12,Y))
    for startx in [px-38,px+30]:
        web=web.cut(rounded(startx-1,431,155,h+2,43,72,17,X))
    for yy in (394,421):
        collar=cyl(px,yy,pz,15,3,Y).cut(cyl(px,yy-1,pz,8,5,Y))
        web=web.fuse(collar)
    pair(mounts,"R07","Inner trailing-arm console",cid,"PP318 form, mirror provisional",web,"#d69046")
    # Outer console has a three-hole mounting pad and folded ribs. No adjustable carrier fitted.
    outer=prism([(px+x,y,97) for x,y in [(-72,B),(68,B),(68,688),(40,723),(-48,723),(-72,695)]],Z*h)
    outer=outer.fuse(box(px-72,B,97+h,140,h,157))
    for xx in (px-70,px+62):
        outer=outer.fuse(prism([(xx,y,z) for y,z in [(B+h,97+h),(B+h,246),(692,126),(692,97+h)]],X*h))
    for xx,yy in [(-40,639),(38,639),(0,690)]:
        outer=outer.fuse(cyl(px+xx,yy,97+h,13,12))
        outer=outer.cut(cyl(px+xx,yy,94,5.5,24))
    for xx in [px-70,px+62]:
        outer=outer.cut(cyl(xx-1,B+27,146,14,h+2,X))
    outer=outer.cut(rounded(px-14,621,92,28,40,12,12))
    pair(mounts,"R08","Outer console mounting pad",cid,"Body-side three-hole support, PET 501-00/2 interface",outer,"#c27237")
    # Engine carrier seats forward of the suspension console.
    mount=box(1493,A-77,82,50,77,h).fuse(box(1493,A-h,82+h,50,h,109))
    for x in [1493,1543-h]:
        mount=mount.fuse(prism([(x,y,z) for y,z in [(A-77,82+h),(A-h,82+h),(A-h,186),(A-77,103)]],h*X))
    mount=mount.fuse(cyl(1518,A-44,82+h,19,9)).cut(cyl(1518,A-44,76,10,26))
    pair(mounts,"R09","Engine carrier seat",["P294-27","P294-30"],"801-10/3",mount,"#e8ac62")
    # Different engine shelf shapes on the battery and relay sides.
    edge=[(x0,380),(1464,383),(1534,398),(1633,402),(1690,413),(1790,422),(wall,422),
          (wall,500),(1890,500),(1882,493),(1690,493),(1670,608),(x0,608)]
    tray=prism([(x,y,shelf) for x,y in edge],Z*t)
    for xx,yy,rr in ([(1465,476,10),(1534,473,12),(1628,462,28)] if k>0 else [(1614,462,28),(1435,550,8)]):
        tray=tray.cut(cyl(xx,yy,shelf-3,rr,9))
    tray=tray.fuse(box(1420,608-t,shelf+t,200,t,14))
    tray=ribs(tray,shelf+t,[(1430,563,183,17,6,8)])
    pair(bay,"R10","Engine sealing shelf",rid,"RD PP319"+hand+" shape, PET side precedence",tray,"#74a7a8")
    strip=prism([(x,y,shelf) for x,y in edge[:7]]+[(x,y-14,shelf) for x,y in reversed(edge[:7])],Z*t)
    flange=prism([(x,y-14,shelf+t) for x,y in edge[:7]]+[(x,y-14+t,shelf+t) for x,y in reversed(edge[:7])],Z*11)
    pair(bay,"R11","Engine seal channel",["P294-42"]*2,"PP350",strip.fuse(flange),"#284f60")
    # Towers and high shelf. The annular platform keeps the central damper passage open.
    tower=Part.makeCone(94,62,th,v(tx,ty,high)).cut(Part.makeCone(94-h,62-h,th-h,v(tx,ty,high)))
    tower=tower.fuse(cyl(tx,ty,high+th,45,5)).cut(cyl(tx,ty,high+th-15,15,27))
    tower=tower.fuse(cyl(tx,ty,high,99,h).cut(cyl(tx,ty,high,93,h)))
    seat=Part.makeCone(32,26,4,v(tx,ty,high+th+5))
    tower=tower.fuse(seat.cut(cyl(tx,ty,high+th+4,18,8)))
    for deg in range(0,360,60):
        a=math.radians(deg)
        tower=tower.cut(cyl(tx+96*math.cos(a),ty+96*math.sin(a),high-1,1.8,h+2))
    pair(mounts,"R12","Upper shock tower",["P294-61","P295-01"],"801-10/15 tower and reinforcement study",tower,"#db944b")
    # Trunk side returns and vertical weatherstrip wall.
    side=prism([(x,W,z) for x,z in stations]+[(tail,W,lip),(wall,W,lip)],Y*t)
    side=side.fuse(box(wall,W+t,lip-t,tail-wall,22,t))
    side=side.fuse(box(wall,W+22,lip,tail-wall,t,10))
    side=side.cut(box(tail-17,W-2,lip-t,22,32,24))
    for xx,zz,rr in [(2460,411,23),(2600,410,10),(2660,410,10)]:
        side=side.cut(cyl(xx,W-3,zz,rr,8,Y))
    for xx in (2380,2530,2688):
        side=side.fuse(rounded(xx,W+t,354,22,8,196,8,Y))
        side=side.cut(rounded(xx+t,W-2,354+t,22-2*t,10,196-2*t,6,Y))
    for xx in [2012,2140,2280,2420,2560,2700]:
        side=side.cut(cyl(xx,W+12,lip-5,3,10))
    pair(trunk,"R13","Luggage side wall and gutter",wid,"801-15/13, aft return",side,"#58839a")
    # Hinge cup with drawn recess and a separate shouldered fit bolt.
    hx,hz=2246,536
    pad=rounded(hx-52,W-g,hz-38,104,g,76,13,Y)
    pad=pad.fuse(Part.makeCone(34,23,16,v(hx,W-g,hz),-Y))
    pad=pad.cut(Part.makeCone(33,22,16,v(hx,W,hz),-Y))
    pad=pad.cut(cyl(hx,W-25,hz,6.2,30,Y))
    for xx in [hx-42,hx+42]:
        for zz in [hz-24,hz+24]:
            pad=pad.cut(cyl(xx,W-4,zz,3,6,Y))
    pair(trunk,"R17","Rear lid hinge cup",["P298-29"]*2,"PP312 / PET 801-15 item 17, mapping tentative",pad,"#7ab3b2")
    y0=W-g-16
    bolt=cyl(hx,y0,hz,5.8,14,Y).fuse(cyl(hx,y0-16,hz,9,16,Y))
    bolt=bolt.fuse(cyl(hx,y0-18,hz,12,2,Y))
    bolt=bolt.fuse(prism([(hx+11*math.cos(i*math.pi/3),y0-25,hz+11*math.sin(i*math.pi/3))
                          for i in range(6)],7*Y))
    pair(trunk,"R18","Rear lid shoulder bolt",["P320-07"]*2,"PET 803-10 item 3, plain shank",bolt,"#dfaa63")
    # Side closure over each rising rail, with the upper trunk hinge region.
    pane=prism([(x,B,z) for x,z in [(x0,314),(1690,314),(1890,high),(wall,high),
                (wall,lip-t),(x0,lip-t)]],t*Y)
    pane=pane.fuse(box(x0,B+t,lip-2*t,wall-x0,36,t))
    for x,z,r in [(1451,403,24),(1507,405,13),(1844,526,31),(1905,551,11)]:
        pane=pane.cut(cyl(x,B-4,z,r,10,Y))
    for xx in [1551,1608,1665,1722,1779]:
        pane=pane.fuse(rounded(xx-10,B+t,420,20,7,145,9,Y))
        pane=pane.cut(rounded(xx-10+t,B-1,420+t,20-2*t,8,145-2*t,7,Y))
    pair(bay,"R14","Engine bay side closing panel",wid,"PP331 region / 801-15/13",pane,"#497889")

# Right battery stand, relieved side web and shallow press-formed tray.
stand=prism([(x,579,z) for x,z in [(1399,337),(1533,337),(1611,459),(1399,459)]],Y*g)
stand=stand.fuse(box(1399,579+g,337,134,B-579-g,g))
stand=stand.fuse(box(1399,407,459-g,212,172,g))
stand=stand.fuse(prism([(1399,y,z) for y,z in [(407,459-g),(579,459-g),(579,342),(527,342)]],g*X))
stand=stand.cut(cyl(1395,522,408,30,10,X))
put(bay,"R15","Battery pedestal","P298-55","PP317",stand,"#56838b")
tray=prism([(x,y,459) for x,y in [(1392,387),(1438,372),(1583,372),(1630,387),(1630,597),(1392,597)]],Z*t)
tray=tray.fuse(box(1392,597-t,459+t,238,t,22))
tray=tray.fuse(box(1392,409,459+t,t,188-t,28))
tray=tray.fuse(box(1630-t,409,459+t,t,188-t,15))
tray=ribs(tray,459+t,[(1437,418,152,130,5,11)])
for x,y,r in [(1511,484,5),(1511,388,5),(1413,565,4),(1609,565,4)]:
    tray=tray.cut(cyl(x,y,455,r,17))
put(bay,"R16","Battery tray","P298-54","PP316",tray,"#a7bfc6")

span("Floor_q",v(wall,0,lip),v(tail,0,lip),m["q_floor_run"])
span("Width_r",v(tail, -W,lip),v(tail,W,lip),2*W)
for k,label in [(-1,"L"),(1,"R")]:
    span("Diagonal_s_"+label,v(seal,k*W,lip),v(tail,-k*W,lip),m["s_opening_diagonal"])
doc.recompute()
save=lambda path,data:path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf8",newline="\n")
(TMP/"rear-mesh.json").write_text(json.dumps(meshes))
save(TMP/"rear-draft.json",manifest)
if "--mesh" in sys.argv:sys.exit(0)
c=App.openDocument(str(HERE/"center.FCStd"))
f=App.openDocument(str(HERE/"front.FCStd"))
existing=c.Panels.Group+f.Trunk.Group+f.Arches.Group+f.Mounts.Group
assert len(existing)==len(load("manifest.json"))+len(load("front-manifest.json"))
hits=[]
for i,a in enumerate(parts):
    for b in parts[i+1:]+existing:
        if not a.Shape.BoundBox.intersect(b.Shape.BoundBox):continue
        ab,bb=a.Shape.BoundBox,b.Shape.BoundBox
        if any(min(getattr(ab,k+"Max"),getattr(bb,k+"Max"))-max(getattr(ab,k+"Min"),getattr(bb,k+"Min"))<1e-6 for k in "XYZ"):continue
        volume=a.Shape.common(b.Shape).Volume
        if volume>.01:hits.append((a.Name,b.Name,round(volume,3)))
print("Intersections",hits,flush=True)
assert not hits
doc.saveAs(str(HERE/"rear.FCStd"))
export_checked(HERE/"rear.step",parts)
export_checked(HERE/"chassis.step",existing+parts)
# One self-contained native assembly, with no external links to resolve after download.
full=App.newDocument("Open914")
full.Label="Open-914 | 1974 US | R04 | Unmeasured body study"
for title,objects in [("FrontModule",f.Trunk.Group+f.Arches.Group+f.Mounts.Group),
                      ("CenterModule",c.Panels.Group),("RearModule",parts)]:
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
read=App.openDocument(str(HERE/"rear.FCStd"))
assert all(read.getObject(a["key"]).Shape.isValid() for a in manifest)
save(HERE/"rear-manifest.json",manifest)
save(HERE/"rear-checks.json",spans)
print("Rear complete",len(parts),len(existing+parts))
