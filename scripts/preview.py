"""Rasterize FreeCAD tessellations for README. Requires Pillow and numpy."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np, math,json,os,sys
ROOT=Path(__file__).resolve().parents[1]
mode=sys.argv[1] if len(sys.argv)>1 else "center"
assert mode in ("center","front","underbody","chassis","rear","consoles","seat","upper","cowl","targa","arches","structure","exterior","door","roof","lids","open")
geo=[]
assembly=mode in ("chassis","structure","open")
if assembly or mode in ("center","seat"):geo+=json.loads((ROOT/"build/mesh.json").read_text())
if assembly or mode in ("front","underbody"):geo+=json.loads((ROOT/"build/front-mesh.json").read_text())
if assembly or mode in ("rear","consoles"):geo+=json.loads((ROOT/"build/rear-mesh.json").read_text())
if assembly or mode in ("upper","cowl","targa","arches"):
    upper=json.loads((ROOT/"build/upper-mesh.json").read_text())
    limits={"cowl":(1,6),"targa":(7,13),"arches":(14,16)}
    low,high=limits.get(mode,(1,99))
    geo+=[a for a in upper if low<=int(a[0][1:3])<=high or (mode,a[0][:3]) in (("cowl","U18"),("targa","U17"))]
r06=mode in ("chassis","exterior","roof","door","lids","open")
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
    "underbody":[-.6,.67,-1.65],"chassis":[-1.05,1.86,.95],"structure":[-.91,1.67,1.16],"open":[1.1,1.7,1.24],
    "exterior":[-1.25,1.92,1.48],"door":[-.92,1.55,.63],"roof":[-.8,1.05,-1.46],"lids":[-.37,.66,-1.8],"upper":[-.78,1.6,.96],"cowl":[-1.85,1.1,1.3],"targa":[1.25,1.65,.97],"arches":[-.7,1.35,.9],"rear":[1.28,1,2.28],"consoles":[-.76,-1.7,-.9]}[mode]))
right=unit(np.cross([0,0,1],normal))
right=-right
down=np.cross(right,normal)
if down[2]*normal[2]>0:down=-down
proj=np.array([right,down,normal])
pts=np.array([p for a in geo for p in a[3]])@proj.T
mid=(pts.min(axis=0)+pts.max(axis=0))*.5
scale=min(2160/np.ptp(pts[:,0]),1420/np.ptp(pts[:,1]))
def project(v):return (v@proj.T-mid)*scale+[1200,1013,0]
light=unit(np.array([-.45,-.25,-1 if mode in ("underbody","consoles","roof","lids") else 1]))
for key,name,col,verts,faces in geo:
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
label(83,95,{"seat":"Seat hinge  /  exploded view","center":"Center body structure","front":"Front trunk and wheelhouses","underbody":"Front suspension supports","structure":"Chassis and upper body","chassis":"Body and removable roof","exterior":"Exterior panel set",
    "door":"Left door  /  inner and outer panels","roof":"Targa roof  /  exploded underside","lids":"Luggage lids  /  underside","open":"Body with closures removed","cowl":"Windshield frame and cowl","upper":"Upper body and rear wheelhouses","targa":"Targa bar and rear window","arches":"Rear wheelhouses","rear":"Rear trunk and engine bay","consoles":"Right rear suspension console"}[mode],78,"segoeuib")
label(2450,90,("R06" if r06 else "R05" if mode in ("structure","upper","targa","arches","cowl") else "R04")+f"    /    {len(geo)} SOLIDS",34,"consolab")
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
for i,(c,tx) in enumerate(legend):
    y=496+78*i
    d.rectangle((2496,y+9,2528,y+41),fill=c)
    label(2550,y,tx,36)
guide={"seat":("LEFT   /   INBOARD","S03 + S04","Exploded spacing","for visibility only"),"center":("BODY   /   u","1,228 mm","Between inner walls","of the longitudinals"),
       "front":("BODY   /   b","776 mm","Between headlamp","pocket references"),
       "underbody":("UNDERBODY   /   h","726 mm","Cross-tube seat","center spacing"),
       "chassis":("SCOPE   /   R06","5 modules","Body panels in","closed position"),
       "door":("PET   /   804-00","E03 + E04","Exploded spacing","for visibility only"),
       "exterior":("SCOPE   /   R06","5 sets","Wings, doors, lids,","covers and roof"),
       "roof":("PET   /   811-00","Late roof","Exploded spacing","for visibility only"),
       "lids":("PET   /   803","Front + rear","Moved together","for comparison"),
       "open":("SCOPE   /   R06","Cutaway","Doors, roof and","lids hidden"),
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
label(90,1828,{"targa":"REAR  /  LOWER RIGHT","open":"REAR  /  LOWER RIGHT","door":"CABIN SIDE  /  DRIVER DOOR","roof":"UNDERSIDE  /  ROOF","lids":"UNDERSIDE  /  LIDS","seat":"DETAIL   /   SEAT MOUNT","rear":"REAR  /  LOWER RIGHT","consoles":"INBOARD VIEW  /  RIGHT SIDE"}.get(mode,"FRONT  /  LOWER LEFT"),32,"consolab")
label(1670,1828,"ESTIMATED GEOMETRY    /    NOT FOR FABRICATION OR LIFTING",32,"consolab","#924531")
im.resize((1500,960),Image.Resampling.LANCZOS).save(ROOT/"docs"/(mode+".png"))
