"""Create an inspection drawing from the saved CAD wires and measured points."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/ga'
report=json.loads((here/'shim-check.json').read_text())
ink,teal,gray,rust='#122d40','#006d6b','#476372','#a94826'
paper='#f3f6f5'
im=Image.new('RGB',(2080,1370),paper)
d=ImageDraw.Draw(im)
def text(x,y,s,size=29,color=ink,b=False,anchor='lt'):
    try:f=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',size)
    except OSError:f=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
    d.text((x,y),s,font=f,fill=color,anchor=anchor)
def segment(a,b,c=gray,w=2):d.line((a,b),fill=c,width=w)
def draw(name,x,y,scale,fill):
    for i,wire in enumerate(json.loads((work/(name+'-outline.json')).read_text())):
        pts=[(round(x+a*scale),round(y-b*scale)) for a,b in wire]
        d.polygon(pts,fill=fill if not i else paper,outline=ink,width=3 if not i or name=='shim' else 1)
def dim(a,b,y,label):
    segment((a,y),(b,y),teal,3)
    for x in [a,b]:segment((x-8,y+9),(x+8,y-9),teal,3)
    text((a+b)//2,y-44,label,29,teal,True,'mt')
d.rectangle((0,0,2080,155),fill=ink)
text(54,26,'OPEN 914     /     US 1974     /     PET 501-00     /     BENCH STUDY     /     mm',26,'#96dad5',True)
text(52,73,'Rear camber shims and outer mounting hardware',52,'white',True)
text(54,208,'01   Shared cutting profile',34,ink,True)
text(54,267,'Stock thicknesses',28,gray)
for i,(a,pn) in enumerate([(2,'03'),(3,'04'),(4,'05')]):
    text(54,320+i*56,str(a)+' mm',31,teal,True)
    text(184,320+i*56,'914 331 533 '+pn,31)
draw('shim',812,904,7.7,'#a4c8c9')
for k,l in zip(['toe','top','large','small'],'ABCD'):
    a,b,_=report['features_xy_diameter'][k]
    x,y=round(812+a*7.7),round(904-b*7.7)
    segment((x-17,y),(x+17,y),teal,2)
    segment((x,y-17),(x,y+17),teal,2)
    text(x,y-28,l,23,teal,True,'mm')
dim(109,926,1062,'≈ 106 overall')
text(54,1116,'Both slot roots and both round holes are shown.',29,gray)
text(54,1170,'Their positions and diameters come from the kit photo.',29,gray)
segment((1002,200),(1002,1212),'#bdcccf',2)
text(1060,208,'02   Bolt section',34,ink,True)
text(1060,268,'900 074 192 01     /     M10 × 55     /     6 per car',30,gray)
draw('bolt',1202,510,13.4,'#d6b16c')
for x in range(1055,2000,30):segment((x,510),(x+17,510),gray)
for x in [1202,1939]:segment((x,599),(x,756),gray)
dim(1202,1939,744,'55 under head')
text(1060,796,'1.50 pitch at the measured section in FreeCAD and STEP.',28,teal,True)
text(1060,882,'03   Associated parts',34,ink,True)
for i,(key,name) in enumerate([('N 015 375 1','M10 split lock washer'),('PCG 331 520 00','Stopper plug')]):
    text(1060,951+64*i,key,30,teal,True)
    text(1380,951+64*i,name,30)
text(1060,1116,'Three sets per side. The washer is shown uncompressed.',28,gray)
text(1060,1170,'The plug retention lip still needs a measured section.',28,gray)
segment((54,1240),(2024,1240),'#bdcccf')
text(54,1280,'For comparison only. Verify the bolt pattern and plate contour against an original part before fabrication.',31,rust,True)
im.save(here/'shimkit.png')
