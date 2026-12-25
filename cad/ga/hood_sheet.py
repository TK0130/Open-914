"""Render native hood sections exported by hood_check.py, without perspective."""
from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent
paths=json.loads((here.parents[1]/'build/ga/hood-sections.json').read_text())
report=json.loads((here/'hood-check.json').read_text())
ink='#122e40'
grays='#607482'
palette={'HoodWeb':'#bd4029','FitE05':ink,'Overlap':'#ffbe22',
         'SealCowl':'#00746c','SealSideR':'#00746c','TankDivider':'#00746c'}
im=Image.new('RGB',(2160,1200),'#f1f5f5')
d=ImageDraw.Draw(im)
def text(x,y,s,size=29,color=ink,b=False):
    try:f=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',size)
    except OSError:f=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
    d.text((x,y),s,font=f,fill=color,anchor='lt')
def section(i,run,title,plane,cx,cz,scale,key=None,u=None):
    x=55+i*694
    w,h=662,627
    tile=Image.new('RGB',(w,h),'white')
    g=ImageDraw.Draw(tile)
    def loc(a,z):return round(w/2+(a-cx)*scale),round(h/2-(z-cz)*scale)
    for k,outlines in paths[run].items():
        for poly in outlines:
            g.polygon([loc(*p) for p in poly],fill=palette.get(k,grays))
    if key:
        r=report['sections'][key]
        a,b=loc(u,r['underside'])
        _,e=loc(u,r['underside']-r['gap'])
        for v in (b,e):g.line((a-7,v,a+7,v),'#be7716',3)
        g.line((a,b,a,e),'#be7716',4)
        cap=f"{r['gap']:.2f} mm vertical gap"
    else:
        cap='Local overlap with free rubber'
    length=5 if scale>13 else 10
    g.line((28,h-36,28+scale*length,h-36),ink,5)
    im.paste(tile,(x,300))
    text(x,197,title,36,ink,True)
    text(x,250,plane,26,grays)
    text(x+27,300+h-77,str(length)+' mm',23)
    text(x,961,cap,33,ink,True)
text(55,45,'914    /    Front hood closing sections',56,ink,True)
text(55,127,'1974 US    •    Saved solid sections    /    Revised body coordinates    /    Trial geometry in millimetres',30,grays)
section(0,'side','01   Right channel','X = −560    /    probe at Y = 663',660,561,13,'SealSideR',663)
section(1,'middle','02   Tank divider','Y = 0    /    probe at X = −477',-477,574,7,'TankDivider',-477)
section(2,'cowl','03   Cowl contact','Y = 335    /    right of centre',-248,636,31)
for x,k,caption in [(55,'FitE05','Outer skin'),(393,'HoodWeb','Inner pressing'),(806,'U01','Body panel'),(1180,'TankDivider','Free seal'),(1500,'Overlap','Solid intersection')]:
    d.rectangle((x,1044,x+29,1073),fill=palette.get(k,grays))
    text(x+46,1042,caption,29,ink,True)
text(55,1118,'These sections establish model clearances only. Seal compression and watertightness require measurements on a car.',29,grays)
im.save(here/'hood.png')
