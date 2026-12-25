"""Draw local sections cut by gutter_sections.py. Measurements are CAD gaps only."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
here=Path(__file__).resolve().parent
wires=json.loads((here.parents[1]/'build/ga/gutter-sections.json').read_text())
sections=json.loads((here/'gutter-check.json').read_text())['sections']
ink,seal,gray,steel='#122e40','#00716b','#4e6776','#bf492f'
im=Image.new('RGB',(2100,1190),'#f2f6f6')
d=ImageDraw.Draw(im)
def text(x,y,s,size=29,color=ink,b=False):
    try:f=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',size)
    except OSError:f=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
    d.text((x,y),s,font=f,fill=color,anchor='lt')
def plot(x,key,title,subtitle,run,cx,cz,scale,keys):
    w,h=638,638
    y=300
    tile=Image.new('RGB',(w,h),'white')
    g=ImageDraw.Draw(tile)
    def loc(a,z):return (round(w/2+(a-cx)*scale),round(h/2-(z-cz)*scale))
    for k,col in zip(keys,[gray,steel,seal]):
        for line in wires[run][k]:
            g.polygon([loc(*pt) for pt in line],fill=col)
    r=sections[key]
    u=r['y' if run=='side' else 'x']
    a,b=loc(u,max(r['seal']))
    c,e=loc(u,min(r['skin']))
    g.line((a,b,c,e),'#c5851d',5)
    for v in [b,e]:g.line((a-8,v,a+8,v),'#c5851d',4)
    length=5 if scale>10 else 10
    g.line((35,h-38,35+scale*length,h-38),ink,5)
    im.paste(tile,(x,y))
    text(x,199,title,36,ink,True)
    text(x,252,subtitle,25,gray)
    text(x+34,y+h-76,str(length)+' mm',22)
    text(x,974,f"{r['vertical_gap']:.2f} mm to outer skin",32,ink,True)
text(54,46,'914    /    Front trunk seal sections',54,ink,True)
text(55,128,'1974 US    •    Body station trial    /    Uncompressed profiles    /    Model dimensions only',29,gray)
plot(55,'SealSideR','01   Wheelhouse','X = −560 mm   /   right side','side',669,560,16,['FitE05','TroughSideR','SealSideR'])
plot(731,'SealCowl','02   Cowl','Y = 0   /   original U01 channel','rear',-245,634,19,['FitE05','U01','SealCowl'])
plot(1407,'TankDivider','03   Tank divider','Y = 0   /   F04 bulkhead','rear',-480,575,7,['FitE05','F04','TankDivider'])
for x,col,word in [(55,steel,'Steel return'),(380,seal,'Rubber'),(620,gray,'Outer lid'),(914,'#c5851d','Vertical probe')]:
    d.rectangle((x,1062,x+29,1091),fill=col)
    text(x+45,1060,word,28,ink,True)
text(55,1128,'Skin-only baseline. See the front hood closing sections for the revised inner pressing and seal clearances.',29,gray)
im.save(here/'gutter.png')
