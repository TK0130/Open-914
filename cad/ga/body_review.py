"""Scaled projection of the saved mesh positions and independent B-rep probes."""
from pathlib import Path
import json
import numpy as np
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
def read(name):return json.loads((here/(name+'.json')).read_text())
fit=read('body-fit')['R']
old=read('body-stations')['cad_x']
pose=read('body-pose')
probe=read('returns-joints')['sections']
ink,teal,rust,gray='#142f40','#087567','#aa4924','#486576'
im=Image.new('RGB',(2140,1460),'#f3f6f5')
d=ImageDraw.Draw(im)
def text(x,y,s,n=29,col=ink,b=False,anchor='lt'):
    try:f=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',n)
    except OSError:f=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
    d.text((x,y),s,fill=col,font=f,anchor=anchor)
def project(keys,color,ox,oz,scale):
    for k in keys.split():
        with np.load(build/('ga' if k.startswith('Fit') else 'master-mesh')/(k+'.npz')) as mesh:
            v,f=mesh['v'],mesh['f']
        pts=np.column_stack((ox+(v[:,0]+pose.get(k,0))*scale,oz-v[:,2]*scale)).round().astype(int)
        for a in pts[f].tolist():d.polygon([tuple(p) for p in a],fill=color)
d.rectangle((0,0,2140,144),fill=ink)
text(66,25,'OPEN 914     /     1974 US     /     BODY REGISTRATION     /     MILLIMETRES',25,'#9bdad2',True)
text(63,67,'Guard stations and rear wheel clearance',49,'white',True)
ox,oz,scale=742,697,.439
def x(v):return round(ox+scale*v)
for keys,color in [('G01 G11R G10R G07','#9ab7c2'),('E10 U03 U07 U12R B11R B01 B02 B05 B06 B09 B10','#385466'),
                   ('FitE05 FitE08 E07R FitE01R FitE02R','#6f99a9'),('E03R','#377283'),
                   ('L15R L18R','#ef962a'),('L21R','#a73421'),('B03R B07R',teal)]:
    project(keys,color,ox,oz,scale)
for station in [-510,1940]:
    a,b=x(station),round(oz-150*scale)
    for r,c in [(142,ink),(90,'#c8d5d8'),(79,gray),(35,'#e7edee')]:d.ellipse((a-r,b-r,a+r,b+r),fill=c)
    d.line((a-20,b,a+20,b),fill=ink,width=3)
    d.line((a,b-20,a,b+20),fill=ink,width=3)
    d.line((a,b+24,a,857),fill=teal,width=3)
for j in [0,5]:
    a=x(old[j])
    for yy in range(525,826,22):d.line((a,yy,a,yy+11),fill=rust,width=3)
    d.line((x(fit['x'][j]),630,x(fit['x'][j]),857),fill=teal,width=3)
for i,j,label in [(0,1,'827 est.'),(1,4,'2450 wheelbase'),(4,5,'818 est.')]:
    a,b=[x(fit['x'][k]) for k in [i,j]]
    d.line((a,840,b,840),fill=teal,width=3)
    text((a+b)//2,792,label,31,teal,True,'mt')
text(67,185,'4095 overall',38,teal,True)
text(67,241,'Dashed lines show the old guards',26,rust)
text(2062,185,'Door skin  X 0 – 1031',32,ink,True,'rt')
text(2062,233,'Pillar check  1039     /     hinge spacing  1503',26,gray,False,'rt')
d.line((65,902,2075,902),fill='#aebfc5',width=2)
text(66,945,'Right rear structure',32,ink,True)
project('FitR06R','#78929f',-424,1342,.445)
project('FitR12R FitR13R FitR14R','#4d7384',-424,1342,.445)
project('FitU14R',teal,-424,1342,.445)
project('FitR07R FitR08R',rust,-424,1342,.445)
text(66,1380,'Console station X 1540 is provisional',26,rust,True)
text(762,945,'Tire to rail at X 1940, Z 400',32,ink,True)
for i,m in enumerate(['0','10','30','50']):
    yy=1021+78*i
    text(766,yy,('−' if m!='0' else '')+m+'′',30,gray,True)
    d.rectangle((890,yy+3,890+int(32*probe[m]),yy+28),fill=teal)
    text(1300,yy,f"{probe[m]:.2f} mm",29,teal,True)
text(765,1380,'Section reading at a fixed hub and zero toe',25,gray)
text(1530,945,'Measurement limits',32,ink,True)
for i,t in enumerate(['Porsche specifies overall length','and wheelbase. The split uses','two side views. The pivot still','needs a body jig measurement.','','These static checks exclude','tire flex and suspension travel.']):
    if t:text(1530,1010+i*52,t,29,gray)
im.save(here/'body-fit.png')
