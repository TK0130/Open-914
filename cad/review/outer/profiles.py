"""Orthographic section comparisons, from the triangulated display solids, in image pixels."""
import csv,json
from traces import *
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
here=Path(__file__).resolve().parent
build=here.parents[2]/'build'
def load_mesh(group):
    return json.loads((build/(group+'-review.json')).read_text())
def envelope(data):
    # Rasterize only the near side. The wheel opening is the bottommost projected metal.
    out={}
    for key,_,_,vs,faces,_ in data:
        if key not in ('E01R','E02R','E03R'):continue
        p=np.array(vs)[:,[0,2]]
        xmin=np.floor(p[:,0].min())
        px=np.rint((p-[xmin,0])*2).astype(int)
        canvas=Image.new('L',(px[:,0].max()+1,1450))
        draw=ImageDraw.Draw(canvas)
        for t in px[np.array(faces)].reshape(-1,6).tolist():draw.polygon(t,fill=1)
        mask=np.asarray(canvas)
        x=np.where(mask.any(0))[0]
        out[key]=(np.c_[x/2+xmin,mask[:,x].argmax(0)/2],np.c_[x/2+xmin,(1449-mask[::-1,x].argmax(0))/2],canvas,xmin)
    return out
current=envelope(load_mesh('Outer'))
previous=envelope([load_mesh(k)[0] for k in ['FenderR','DoorR','QuarterR']])
def error(points,curve):
    # Shortest distance to a line segment in the lower envelope.
    a=curve[:-1];b=curve[1:];v=b-a
    return np.array([np.min(np.linalg.norm(p-a-v*np.clip(np.sum((p-a)*v,axis=1)/np.sum(v*v,axis=1),0,1)[:,None],axis=1)) for p in points])
secondary=[other(OTHER_FRONT),other(OTHER_REAR)]
primary=[rectify(FRONT),rectify(REAR)]
results=[]
with (here/'profile-errors.csv').open('w',newline='') as f:
    writer=csv.writer(f);writer.writerow(['view','panel','u_px','v_px','prior_px','revised_px'])
    for j,key in enumerate(['E01R','E02R']):
        picks=[OTHER_FRONT,OTHER_REAR][j]
        # Approximate the painted sill line using independent door-bottom picks
        # (313,419) and (558,412), with no arch landmarks used for the alignment.
        rocker=secondary[j].copy()
        rocker[:,1]+=(419-7*(picks[:,0]-313)/245-(412-6*(picks[:,0]-190)/584))*2450/584
        for name,pts,source,scale in [('construction',primary[j],[FRONT,REAR][j],876/2450),('second',secondary[j],picks,584/2450),('second_sill',rocker,picks,584/2450)]:
            e1,e2=[error(pts,q[key][0])*scale for q in (previous,current)]
            print(key,name,'mean px',e1.mean(),e2.mean(),'max px',e1.max(),e2.max())
            if name!='construction':results.append((e1.mean(),e2.mean(),e2.max()))
            for (u,v),a,b in zip(source,e1,e2):writer.writerow([name,key,u,v,round(a,3),round(b,3)])

from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2280,1500
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/outer-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)

caption(80,54,'OPEN 914    /    1974 US                                           BODY SURFACES     02')
text(78,105,'How the curves changed','segoeuib',64)
text(80,198,'Right-side CAD silhouettes, aligned on the same axle stations. Both views use the same scale.','segoeui',30,gray)
def shape(env,x0,y0,s,col):
    for k,(_,__,mask,xmin) in env.items():
        w,h=[round(a*s/2) for a in mask.size]
        shape=mask.point([0]+[255]*255).transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((w,h),Image.Resampling.LANCZOS)
        o.paste(col,(round(x0+s*xmin),y0-h,round(x0+s*xmin)+w,y0),shape)
for i,(data,name,tint) in enumerate([(previous,'PRIOR','#63778a'),(current,'REVISED','#ae3526')]):
    y=589+296*i
    caption(80,y-261,name)
    for x in [-510,1940]:
        u=804+x*.485
        d.line((u,y-337,u,y-43),fill=line,width=2)
        d.line((u-12,y-78,u+12,y-78),fill=gray,width=3)
    shape(data,804,y,.485,tint)
rule(80,856,2190,856)
text(80,890,'Wheel openings against a second photograph','segoeuib',40)
for x,col,label in [(1322,'#63778a','Prior'),(1540,'#ae3526','Revised'),(1800,teal,'Photo picks')]:
    if col==teal:d.ellipse((x,905,x+17,922),fill=teal)
    else:d.line((x-12,914,x+29,914),fill=col,width=6)
    text(x+44,897,label,'segoeui',27,gray)
for j,(key,hub) in enumerate([('E01R',-510),('E02R',1940)]):
    x=580+1110*j
    a,b,m=results[2*j];c,e,_=results[2*j+1]
    caption(x-494,981,('FRONT' if not j else 'REAR')+'    /    '+str(len(secondary[j]))+' PHOTO POINTS')
    def pos(p):return (round(x+(p[0]-hub)*.84),round(1319-(p[1]-120)*.84))
    for z in (160,310,460):rule(x-445,pos([0,z])[1],x+445,pos([0,z])[1])
    for env,col in [(previous,'#63778a'),(current,'#ae3526')]:
        arr=env[key][0]
        d.line([pos(p) for p in arr[abs(arr[:,0]-hub)<447]],fill=col,width=6)
    for point in secondary[j]:
        u,v=pos(point)
        d.ellipse((u-9,v-9,u+9,v+9),fill=teal,outline='white',width=2)
    text(x,1336,'Mean image error     %.1f px   →   %.1f px'%(a,b),'segoeuib',30,ink,'mt')
    text(x,1383,'With the sill as the height reference     %.1f px   →   %.1f px'%(c,e),'segoeui',25,gray,'mt')
text(1140,1452,'Dots use wheel-center alignment. Perspective, ride height and manual tracing affect these distances. They do not establish a manufacturing tolerance.','segoeui',24,gray,'mt')
o.save(here/'comparison.png')

