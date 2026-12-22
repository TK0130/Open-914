"""Rasterize FreeCAD tessellations for README. Requires Pillow and numpy."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np, math,json,os,sys
ROOT=Path(__file__).resolve().parents[1]
mode=sys.argv[1] if len(sys.argv)>1 else "center"
assert mode in ("center","front","underbody","chassis","rear","consoles","seat","upper","cowl","targa","arches","structure","exterior","door","roof","lids","open","tail","bumpers","engine","rockers","windshield","regulator","door-glass","backlight","raised","lift","headlamp","signals","tail-lamp","mirror")
geo=[]
r08=mode in ("windshield","regulator","door-glass","backlight","chassis","tail","open","raised")
if r08:
    for a in json.loads((ROOT/"build/glazing-mesh.json").read_text()):
        key=a[0]
        n=int(key[1:3])
        if mode=="windshield":
            if n>6:continue
            distance=0 if n==2 else 75 if n==1 else 185 if n<=4 else 232
            a[3]=np.asarray(a[3])+distance*np.array([-.559,0,.829])
        if mode=="regulator" and (n not in range(21,35) or not key.endswith("R")):continue
        if mode=="door-glass" and (n not in range(10,37) or not key.endswith("R")):continue
        if mode=="open" and 10<=n<=36:continue
        if mode=="backlight" and n not in (7,8,9,37,39,40,41,42,43,44):continue
        geo.append(a)
    if mode=="door-glass":
        for a in json.loads((ROOT/"build/exterior-mesh.json").read_text()):
            if a[0]=="E04R":
                a[3]=np.asarray(a[3])+[1085,-250,65]
                geo.append(a)
    if mode=="backlight":
        for a in json.loads((ROOT/"build/upper-mesh.json").read_text()):
            if a[0][:3] in ("U07","U08","U09","U10","U12","U13"):geo.append(a)
assembly=mode in ("chassis","structure","open","tail","raised")
if assembly or mode in ("center","seat"):geo+=json.loads((ROOT/"build/mesh.json").read_text())
if assembly or mode in ("front","underbody"):geo+=json.loads((ROOT/"build/front-mesh.json").read_text())
if assembly or mode in ("rear","consoles"):geo+=json.loads((ROOT/"build/rear-mesh.json").read_text())
if assembly or mode in ("upper","cowl","targa","arches"):
    upper=json.loads((ROOT/"build/upper-mesh.json").read_text())
    limits={"cowl":(1,6),"targa":(7,13),"arches":(14,16)}
    low,high=limits.get(mode,(1,99))
    geo+=[a for a in upper if low<=int(a[0][1:3])<=high or (mode,a[0][:3]) in (("cowl","U18"),("targa","U17"))]
r07=mode in ("chassis","tail","open","raised","bumpers","engine","rockers")
if r07:
    for a in json.loads((ROOT/"build/trim-mesh.json").read_text()):
        n=int(a[0][1:3])
        if mode=="open" and n>=13 and n not in (16,17,18):continue
        if mode=="bumpers":
            if n>10:continue
            if n in (5,6,7,8,10):a[3]=np.asarray(a[3])*[-1,-1,1]+[1525,0,-615]
        if mode=="rockers":
            if n not in (11,12) or not a[0].endswith("R"):continue
            if n==12:a[3]=np.asarray(a[3])+[0,145,0]
        if mode=="engine":
            if n<13:continue
            dz=155 if n in (14,15,17,18) else -195 if n in (19,20) else -75 if n==21 else 0
            a[3]=np.asarray(a[3])+[0,0,dz]
        geo.append(a)
if mode=="rockers":
    for a in json.loads((ROOT/"build/mesh.json").read_text()):
        if a[0] in ("C07R","C08R","C09R","C10R"):
            a[3]=np.asarray(a[3])+[0,-325,0]
            geo.append(a)
r06=mode in ("chassis","raised","exterior","roof","door","lids","open","tail")
if r06:
    for a in json.loads((ROOT/"build/exterior-mesh.json").read_text()):
        n=int(a[0][1:3])
        if mode=="door" and a[0] not in ("E03L","E04L"):continue
        if mode=="roof" and n<10:continue
        if mode=="lids" and n not in (5,6,8,9):continue
        if mode=="open" and n not in (1,2,7):continue
        if mode=="lids" and n in (8,9):a[3]=np.asarray(a[3])+[-1820,0,0]
        if mode=="door" and n==3:a[3]=np.asarray(a[3])+[0,-365,0]
        if mode=="roof" and n in (11,12,13):
            a[3]=np.asarray(a[3])+[0,0,{11:-124,12:-90,13:-165}[n]]
        geo.append(a)
r09=mode in ("chassis","open","tail","raised","lift","headlamp","signals","tail-lamp","mirror")
if r09:
    lights=json.loads((ROOT/"build/lighting-mesh.json").read_text())
    if mode in ("raised","lift","headlamp"):
        up=json.loads((ROOT/"build/raised-mesh.json").read_text())
        keys={a[0] for a in up}
        geo=[a for a in geo if a[0] not in keys]
        lights=[a for a in lights if a[0] not in keys]+up
    for a in lights:
        k=a[0]
        n=int(k[1:3])
        if mode=="open" and n>=22:continue
        if mode=="lift" and (not k.endswith("R") or k[0]!="L" or n>13):continue
        if mode=="headlamp":
            if not k.endswith("R") or k[0]=="F" or (k[0]=="L" and n>5):continue
            a[3]=np.asarray(a[3])+([0,0,98] if k[0]=="E" else [{1:-118,2:-203,3:0,4:-268,5:48}[n],0,0])
        if mode=="signals":
            if not k.endswith("R") or not 14<=n<=18:continue
            a[3]=np.asarray(a[3])+{14:[0,0,-38],15:[-16,0,62],16:[0,0,0],17:[0,0,0],18:[0,47,0]}[n]
        if mode=="tail-lamp":
            if not k.endswith("R") or not 19<=n<=21:continue
            if n!=19:a[3]=np.asarray(a[3])+[156,0,13]
        if mode=="mirror":
            if not k.endswith("R") or n<22:continue
            a[3]=np.asarray(a[3])+{22:[0,-14,-15],23:[0,0,0],24:[0,0,0],25:[44,-8,0],26:[92,-18,0]}[n]
        geo.append(a)
if mode=="consoles":geo=[q for q in geo if q[0] in ("R06R","R07R","R08R","R09R","R10R","R11R")]
if mode=="seat":
    offsets={"C14LI":[0,0,-40],"C15LI":[0,0,0],"C16LI":[-43,0,27],"C17LI":[0,-76,0]}
    geo=[q for q in geo if q[0] in offsets]
    for q in geo:q[3]=np.asarray(q[3])+offsets[q[0]]
W,H=3000,1920
buf=np.full((H,W),-1e6,dtype=np.float32)
rgb=np.full((H,W,3),[245,247,247],dtype=np.uint8)
def unit(a):return a/np.linalg.norm(a)
normal=unit(np.array({"seat":[-.8,-1.1,.96],"center":[-.9,1.28,1.25],"front":[-1.05,.72,1.88],
    "underbody":[-.6,.67,-1.65],"windshield":[-2.6,-.83,.48],"backlight":[1.91,1.35,.87],"regulator":[-.34,-1.95,.67],"door-glass":[-.46,-1.92,.53],"raised":[-1.84,-1.57,.81],"lift":[.76,-2.1,.66],"headlamp":[-1.04,2.1,2.04],"signals":[-1.32,1.73,1.36],"tail-lamp":[1.76,1.43,1.29],"mirror":[1.68,-1.22,.88],"chassis":[-1.28,-1.86,.91],"tail":[1.41,1.74,1.23],"bumpers":[-1.85,.53,.58],"engine":[1.65,.57,1.37],"rockers":[.92,1.69,1.25],"structure":[-.91,1.67,1.16],"open":[1.1,1.7,1.24],
    "exterior":[-1.25,1.92,1.48],"door":[-.92,1.55,.63],"roof":[-.8,1.05,-1.46],"lids":[-.37,.66,-1.8],"upper":[-.78,1.6,.96],"cowl":[-1.85,1.1,1.3],"targa":[1.25,1.65,.97],"arches":[-.7,1.35,.9],"rear":[1.28,1,2.28],"consoles":[-.76,-1.7,-.9]}[mode]))
right=unit(np.cross([0,0,1],normal))
if not (r07 or r08 or r09):right=-right  # Preserve the framing of archived module plates.
down=np.cross(right,normal)
if down[2]*normal[2]>0:down=-down
proj=np.array([right,down,normal])
pts=np.array([p for a in geo for p in a[3]])@proj.T
mid=(pts.min(axis=0)+pts.max(axis=0))*.5
scale=min(2160/np.ptp(pts[:,0]),1420/np.ptp(pts[:,1]))
def project(v):return (v@proj.T-mid)*scale+[1200,1013,0]
light=unit(np.array([-.45,-.25,-1 if mode in ("underbody","consoles","roof","lids") else 1]))
# Draw transparent members last and blend only the nearest glass surface.
def is_glass(key):
    return key[:3] in ("G01","G07","G10","G11")
opaque=None
for key,name,col,verts,faces in sorted(geo,key=lambda a:is_glass(a[0])):
    if is_glass(key) and opaque is None:
        opaque=rgb.copy()
        pane_pixels=np.zeros(buf.shape,dtype=bool)
    verts=np.array(verts)
    tri=np.array(faces)
    pa,pb,pc=verts[tri].transpose(1,0,2)
    ns=np.cross(pb-pa,pc-pa)
    ns/=np.maximum(1.e-9,np.linalg.norm(ns,axis=1))[:,None]
    pos=project(verts)
    base=np.array([int(col[i:i+2],16) for i in [1,3,5]])
    colors=np.clip(base*(.55+.55*np.maximum(0,ns@light)[:,None]+.12*abs(ns@normal)[:,None]),0,255)
    for (a,b,c),shade in zip(pos[tri],colors):
        x0=max(0,math.ceil(min(a[0],b[0],c[0])))
        x1=min(W,math.floor(max(a[0],b[0],c[0]))+1)
        y0=max(0,math.ceil(min(a[1],b[1],c[1])))
        y1=min(H,math.floor(max(a[1],b[1],c[1]))+1)
        if x0>=x1 or y0>=y1:continue
        u,v=b-a,c-a
        det=u[0]*v[1]-u[1]*v[0]
        if abs(det)<1.e-7:continue
        x=np.arange(x0,x1)[None,:]-a[0]
        y=np.arange(y0,y1)[:,None]-a[1]
        s=(x*v[1]-y*v[0])/det
        t=(y*u[0]-x*u[1])/det
        z=a[2]+s*u[2]+t*v[2]
        target=buf[y0:y1,x0:x1]
        mask=(s>=-1.e-6)&(t>=-1.e-6)&(s+t<=1.000001)&(z>target)
        target[mask]=z[mask]
        rgb[y0:y1,x0:x1][mask]=shade
        if is_glass(key):pane_pixels[y0:y1,x0:x1][mask]=True
if opaque is not None:
    rgb[pane_pixels]=.58*rgb[pane_pixels]+.42*opaque[pane_pixels]
occupied=buf>-1e5
shade=np.zeros_like(buf)
for step in [2,5,12,24]:
    for x,y in [(0,step),(step,0),(0,-step),(-step,0)]:
        shade+=np.clip((np.roll(buf,(x,y),(0,1))-buf-1.6*step)/(5*step),0,1)
rgb[occupied]=(rgb[occupied]*np.clip(1-shade[occupied,None]*.038,.47,1)).astype('uint8')
outline=(np.abs(np.diff(buf,axis=1,prepend=-1e6))>15)|(np.abs(np.diff(buf,axis=0,prepend=-1e6))>15)
rgb[outline & occupied]=(rgb[outline & occupied]*.55).astype('uint8')
im=Image.fromarray(rgb)
shadow=Image.fromarray(occupied.astype('uint8')*56).filter(ImageFilter.GaussianBlur(24))
sh=Image.new('L',im.size);sh.paste(shadow,(2,25))
sh.paste(0,mask=Image.fromarray(occupied))
im.paste((16,49,66),(0,0,W,H),sh)
d=ImageDraw.Draw(im)
ink='#153148'
def label(x,y,s,size,font="segoeui",fill=ink):
    name=Path(os.getenv("WINDIR","C:/Windows"))/"Fonts"/(font+".ttf")
    if not name.exists():name="DejaVuSans.ttf" if font!="segoeuib" else "DejaVuSans-Bold.ttf"
    d.text((x,y),s,font=ImageFont.truetype(str(name),size),fill=fill)
print(np.where(occupied)[1].min(),np.where(occupied)[1].max(),np.where(occupied)[0].min(),np.where(occupied)[0].max())
label(90,53,"OPEN  /  914     +     TYPE  914-4     /     MY 1974    US",33,"consolab","#186373")
label(83,95,{"seat":"Seat hinge  /  exploded view","center":"Center body structure","front":"Front trunk and wheelhouses","underbody":"Front suspension supports","structure":"Chassis and upper body","chassis":"Body  /  headlamps closed","raised":"Body  /  headlamps raised","headlamp":"Sealed beam and hinged carrier","lift":"Right headlamp drive  /  raised","mirror":"Optional right mirror  /  exploded","signals":"Front indicator and side marker","tail-lamp":"Rear lamp housing and lens","windshield":"Windshield and reveal  /  exploded","regulator":"Right window regulator and sash","door-glass":"Door glass, lift and inner pressing","backlight":"Rear glass and targa mouldings","tail":"Rear body and engine cover","bumpers":"US bumpers and valances","engine":"Engine lid and grilles  /  exploded view","rockers":"Right rocker and jack access","exterior":"Exterior panel set",
    "door":"Left door  /  inner and outer panels","roof":"Targa roof  /  exploded underside","lids":"Luggage lids  /  underside","open":"Body with closures removed","cowl":"Windshield frame and cowl","upper":"Upper body and rear wheelhouses","targa":"Targa bar and rear window","arches":"Rear wheelhouses","rear":"Rear trunk and engine bay","consoles":"Right rear suspension console"}[mode],78,"segoeuib")
label(2450,90,("R09" if r09 else "R08" if r08 else "R07" if r07 else "R06" if r06 else "R05" if mode in ("structure","upper","targa","arches","cowl") else "R04")+f"    /    {len(geo)} SOLIDS",34,"consolab")
d.line((90,225,2910,225),fill="#c9d3d6",width=3)
label(2495,410,"ASSEMBLY",33,"consolab","#3b6e77")
legend=[("#89a6b7","Cabin floor halves"),("#e6a051","Center tunnel"),("#cf8034","Seat crossmember"),("#598b93","Lower firewall"),("#296278","Inner longitudinals"),("#457d8f","Sill closures"),("#9b5736","Jack tubes"),("#e3a354","Jack supports")]
if mode!="center":
    legend=[("#94b5c6","Spare wheel pan"),("#518397","Front panel"),("#497e88","Strut bulkhead"),("#618eaa","Wheelhouses"),("#6a9eac","Lamp pockets"),("#d88a3b","Upper strut seats"),("#c77b32","A-arm supports"),("#e4b35c","Cross-tube seats")]
if mode=="chassis":
    legend=[("#94b5c6","Floor pans"),("#518397","Front panel"),("#618eaa","Wheelhouses"),("#497e88","Bulkheads"),("#d88a3b","Strut seats"),("#296278","Longitudinals"),("#e6a051","Tunnel and brace"),("#9b5736","Jack receivers")]
if mode=="rear":
    legend=[("#9bbbc8","Luggage floor"),("#527e91","Rear panel"),("#58839a","Side gutters"),("#db944b","Shock towers"),("#497f8d","Upper firewall"),("#74a7a8","Engine shelves"),("#30667c","Longitudinals"),("#a7bfc6","Battery tray")]
if mode=="consoles":
    legend=[("#30667c","Box section"),("#d69046","Inner ear"),("#c27237","Outer pad"),("#e8ac62","Engine carrier"),("#74a7a8","Engine shelf"),("#284f60","Seal channel")]
if mode=="seat":
    legend=[("#447d8d","C14   Saddle"),("#aa643d","C15   Fixed fork"),("#efb55b","C16   Moving leaf"),("#385469","C17   Pin")]
if mode=="center":
    legend[-2:]=[("#7cb2b1","Door sills"),("#efb55b","Seat hinges")]
if mode=="underbody":legend[1]=("#dca25e","Towing lug")
if mode in ("upper","structure","cowl","targa","arches"):
    legend=[("#65a1ae","Cowl"),("#477585","Intake trough"),("#417885","Windshield frame"),("#d79b53","Glass flange"),
            ("#4a8095","Hinge pillars"),("#79a4b1","Corner ties"),("#54899b","Targa crown"),("#84b4ba","Inner cap"),
            ("#4e7d8b","Window frame"),("#d39c55","Rear glass seat"),("#568497","Lock pillars"),("#71a1b3","Sail panels"),
            ("#507584","Reinforcements"),("#8db2c5","Rear arches"),("#588ba1","Arch cheeks"),("#7cabb8","Sail bases")]
    if mode=="cowl":legend=legend[:6]+[("#5b8594","Bulkhead")]
    elif mode=="targa":legend=legend[6:13]+[("#d9a463","Corner ties")]
    elif mode=="arches":legend=legend[13:]
    else:legend=[legend[i] for i in (0,2,3,4,6,11,13,14)]
if r06:
    legend=[("#c67642","Front fenders"),("#bd6c40","Rear quarters"),("#d78b4e","Door skins"),("#739ba6","Door pressings"),
            ("#dfa160","Front lid"),("#e2a562","Rear lid"),("#c98847","Lamp covers"),("#3f5360","Targa roof")]
    if mode=="door":legend=legend[2:4]
    if mode=="open":legend=legend[:2]+[legend[6],("#65a1ae","Cowl"),("#71a1b3","Sail panels"),("#89a6b7","Cabin floor")]
    if mode=="lids":legend=legend[4:6]+[("#819eaa","Inner frames")]
    if mode=="roof":legend=legend[-1:]+[("#90a3a7","Lining"),("#96b8c2","Side channels"),("#233849","Window seals")]
if r07:
    ends=[("#b2c9d2","Bumper shells"),("#273945","Rubber trim"),("#4a606f","Valances")]
    if mode in ("chassis","tail","open"):legend=legend[:2]+ends[:2]+[("#4a606f","Lower panels"),("#c57745","Engine covers"),("#344d59","Engine grilles")]+([] if mode=="open" else [legend[-1]])
    if mode=="engine":legend=[("#c57745","Lid and sides"),("#344d59","Grilles"),("#273945","Edge strips"),("#dfbb80","Hinge leaves"),("#7896a1","Rain tray"),("#273945","Drain funnels")]
    if mode=="bumpers":legend=ends+[("#dfbb80","Horn grilles")]
    if mode=="rockers":legend=[("#4a606f","Rocker cover"),("#273945","Jack cap"),("#457d8f","Sill closure"),("#7cb2b1","Door sill"),("#9b5736","Jack tube"),("#e3a354","Jack support")]
if r08:
    panes=[("#87c4d1","Clear glass"),("#d1dade","Brightwork"),("#263d49","Weatherstrips")]
    lift=[("#d08c49","Sector and arm"),("#7197a6","Bracket and rail"),("#efc77b","Pivot and rollers")]
    if mode in ("chassis","tail","open"):legend=legend[:2]+legend[2:3]+panes+[("#344d59","Engine grilles")]+([] if mode=="open" else [("#3f5360","Targa roof")])
    if mode=="windshield":legend=panes+[("#7197a6","Joint covers")]
    if mode=="backlight":legend=panes+[("#4e7d8b","Window seat"),("#54899b","Targa crown")]
    if mode=="regulator":legend=lift+[("#263d49","Hand crank"),("#d1dade","Fixed track")]
    if mode=="door-glass":legend=panes+lift+[("#739ba6","Door pressing")]
if r09:
    lighting=[("#cee5e6","Sealed beam"),("#bfced4","Retainer"),("#283944","Surround"),("#65869a","Carrier")]
    if mode in ("raised","tail","open","chassis"):
        legend=[("#c67642","Front fenders"),("#bd6c40","Rear quarters"),("#87c4d1","Glazing"),("#f19a28","US front lights"),("#b93032","US rear lenses")]
        if mode!="open":legend+=[("#91b5c0","Mirror glass")]
        legend+=[("#c98847","Lamp lids"),("#283944","Rubber trim")]
    if mode=="headlamp":legend=lighting+[("#c98847","Cover")]
    if mode=="lift":legend=[("#d8a050","Crank and bushes"),("#bfced4","Push rod"),("#65869a","Motor and mount"),("#283944","Surround")]
    if mode=="signals":legend=[("#f19a28","Amber lenses"),("#65869a","Signal housing"),("#283944","Base seal"),("#bfced4","Marker base")]
    if mode=="mirror":legend=[("#91b5c0","Convex glass"),("#283944","Seal and pad"),("#bfced4","Shell and stem")]
    if mode=="tail-lamp":legend=[("#283944","Housing"),("#b93032","Red lens"),("#cee5e6","Reverse insert")]
for i,(c,tx) in enumerate(legend):
    y=496+78*i
    d.rectangle((2496,y+9,2528,y+41),fill=c)
    label(2550,y,tx,36)
guide={"seat":("LEFT   /   INBOARD","S03 + S04","Exploded spacing","for visibility only"),"center":("BODY   /   u","1,228 mm","Between inner walls","of the longitudinals"),
       "front":("BODY   /   b","776 mm","Between headlamp","pocket references"),
       "underbody":("UNDERBODY   /   h","726 mm","Cross-tube seat","center spacing"),
       "windshield":("PET   /   805-00","Laminate","Exploded spacing","for visibility only"),
       "regulator":("PET   /   804-05","Late lift","Static study with","window raised"),
       "door-glass":("PET   /   804-10","RH guides","Inner panel offset","for visibility only"),
       "backlight":("PET   /   810-00","Targa trim","Clear glass with","no heater grid"),
       "raised":("LIFT STUDY","60 deg","Estimated open","position"),
       "headlamp":("PET   /   905-00","178 mm","Nominal envelope","Exploded view"),
       "lift":("PET   /   905-00","9 poses","Crank and rod","lengths estimated"),
       "mirror":("PET   /   809-00","RH option","Estimated glass","curvature"),
       "signals":("PET   /   905-05","US lenses","Exploded spacing","for visibility only"),
       "tail-lamp":("PET   /   905-05","US lens","Lens offset","for visibility"),
       "tail":("SCOPE   /   R09","8 modules","Rear view with","lid in place"),
       "bumpers":("PET   /   802-00","MY 1974","Front above rear","for comparison"),
       "engine":("PET   /   803-05","3 screens","Coarse openings","for CAD review"),
       "rockers":("PET   /   801-20","B11 + B12","Exploded spacing","for visibility only"),
       "chassis":("SCOPE   /   R09","8 modules","Body panels in","closed position"),
       "door":("PET   /   804-00","E03 + E04","Exploded spacing","for visibility only"),
       "exterior":("SCOPE   /   R06","5 sets","Wings, doors, lids,","covers and roof"),
       "roof":("PET   /   811-00","Late roof","Exploded spacing","for visibility only"),
       "lids":("PET   /   803","Front + rear","Moved together","for comparison"),
       "open":("SCOPE   /   R09","Cutaway","Doors, roof and","lids hidden"),
       "structure":("SCOPE   /   R05","4 modules","Exterior panels","still incomplete"),
       "upper":("BODY   /   f","638 mm","Roof gap between","reference planes"),
       "cowl":("BODY   /   l","689 mm","Center span along","inclined opening"),
       "targa":("BODY   /   p","243 mm","Rear window","center opening"),
       "arches":("ASSEMBLY","U14 - U16","Wheel clearance","not measured"),
       "rear":("BODY   /   r","1,359 mm","Rear opening","width reference"),
       "consoles":("DETAIL   /   RH","R07 + R08","Pivot position","not measured")}[mode]
label(2495,1220,guide[0],31,"consolab","#3b6e77")
label(2490,1270,guide[1],61,"segoeuib")
label(2495,1364,guide[2],35)
label(2495,1412,guide[3],35)
d.line((90,1800,2910,1800),fill="#c9d3d6",width=3)
label(90,1828,{"tail-lamp":"REAR  /  RIGHT SIDE","mirror":"REAR  /  RIGHT SIDE","lift":"INBOARD  /  RIGHT POD","headlamp":"FRONT  /  RIGHT POD","signals":"FRONT  /  RIGHT SIDE","raised":"FRONT  /  LEFT SIDE","backlight":"REAR  /  RIGHT SIDE","regulator":"CABIN SIDE  /  RIGHT DOOR","door-glass":"CABIN SIDE  /  RIGHT DOOR","windshield":"FRONT  /  LEFT SIDE","chassis":"FRONT  /  LEFT SIDE","engine":"REAR  /  UPPER RIGHT","bumpers":"FRONT AND REAR  /  OUTSIDE FACES","rockers":"EXTERIOR  /  RIGHT SIDE","tail":"REAR  /  RIGHT SIDE","targa":"REAR  /  LOWER RIGHT","open":"REAR  /  LOWER RIGHT","door":"CABIN SIDE  /  DRIVER DOOR","roof":"UNDERSIDE  /  ROOF","lids":"UNDERSIDE  /  LIDS","seat":"DETAIL   /   SEAT MOUNT","rear":"REAR  /  LOWER RIGHT","consoles":"INBOARD VIEW  /  RIGHT SIDE"}.get(mode,"FRONT  /  LOWER LEFT"),32,"consolab")
label(1670,1828,"ESTIMATED GEOMETRY    /    NOT FOR FABRICATION OR LIFTING",32,"consolab","#924531")
im.resize((1500,960),Image.Resampling.LANCZOS).save(ROOT/"docs"/(mode+".png"))
