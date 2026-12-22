"""Rasterize FreeCAD tessellations for README. Requires Pillow and numpy."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np, math,json,os
ROOT=Path(__file__).resolve().parents[1]
geo=json.loads((ROOT/"build/mesh.json").read_text())
W,H=3000,1920
buf=np.full((H,W),-1e6,dtype=np.float32)
rgb=np.full((H,W,3),[245,247,247],dtype=np.uint8)
def unit(a):return a/np.linalg.norm(a)
normal=unit(np.array([-.9,1.28,1.25]))
right=unit(np.cross([0,0,1],normal))
right=-right
down=np.cross(right,normal)
if down[2]>0:down=-down
proj=np.array([right,down,normal])
def project(v):return (v-[550,0,66])@proj.T*1.025+[1150,1070,0]
light=unit(np.array([-.45,-.25,1]))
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
label(83,95,"Center body structure",78,"segoeuib")
label(2450,90,"R01    /    13 SOLIDS",34,"consolab")
d.line((90,225,2910,225),fill="#c9d3d6",width=3)
label(2495,410,"ASSEMBLY",33,"consolab","#3b6e77")
for i,(c,tx) in enumerate([("#89a6b7","Cabin floor halves"),("#e6a051","Center tunnel"),("#cf8034","Seat crossmember"),("#598b93","Lower firewall"),("#296278","Inner longitudinals"),("#457d8f","Sill closures"),("#9b5736","Jack tubes"),("#e3a354","Jack supports")]):
    y=496+78*i
    d.rectangle((2496,y+9,2528,y+41),fill=c)
    label(2550,y,tx,36)
label(2495,1220,"BODY CHECK   /   u",31,"consolab","#3b6e77")
label(2490,1270,"1,228 mm",61,"segoeuib")
label(2495,1364,"Between inner walls",35)
label(2495,1412,"of the longitudinals",35)
d.line((90,1800,2910,1800),fill="#c9d3d6",width=3)
label(90,1828,"FRONT  /  LOWER LEFT",32,"consolab")
label(1670,1828,"ESTIMATED GEOMETRY    /    NOT FOR FABRICATION OR LIFTING",32,"consolab","#924531")
im.resize((1500,960),Image.Resampling.LANCZOS).save(ROOT/"docs/center.png")
