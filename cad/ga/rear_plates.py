"""Dimensional review plates from OCCT wheel sections and CAD renders."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/ga'
cuts=json.loads((work/'wheel-cuts.json').read_text())
report=json.loads((here/'wheel-audit.json').read_text())
measure=json.loads((here/'rear-sections.json').read_text())
ink,teal,rust,muted='#152e3b','#067976','#bd4d2c','#436171'
paper='#f3f6f5'
def font(n,b):
    try:return ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',n)
    except OSError:return ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def text(x,y,t,n=29,c=ink,b=False):
    d.text((x,y),t,font=font(n,b),fill=c,anchor='lt')
def start(t,h):
    global im,d
    im=Image.new('RGB',(2100,h),paper)
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,2100,163),fill=ink)
    text(60,32,'OPEN 914     /     1974 US     /     REAR SUSPENSION     /     MILLIMETERS',27,'#99dcd4',True)
    text(57,78,t,55,'white',True)
def picture(name,x,y,w,h):
    pic=Image.open(work/(name+'.png')).convert('RGBA')
    pic=pic.crop(pic.getbbox())
    pic.thumbnail((w,h),Image.Resampling.LANCZOS)
    im.paste(pic,(x+(w-pic.width)//2,y+(h-pic.height)//2),pic)
def detail(x,y,w,h,ym,zm,s):
    sub=Image.new('RGB',(w*2,h*2),'#ffffff')
    q=ImageDraw.Draw(sub)
    def p(u,v):return (round(w+2*(u-ym)*s),round(h-2*(v-zm)*s))
    for z in range(0,501,10 if s>10 else 50):
        q.line([p(450,z),p(850,z)],fill='#e1e9eb',width=2)
    for key,col,size in [('rail',ink,3),('rim30',muted,2),('tire0',teal,3),('tire30',rust,3)]:
        for loop in cuts[key]:
            q.line([p(*v) for v in loop],fill=col,width=size*2,joint='curve')
    if s>10:
        q.line([p(601,400),p(615,400)],fill=ink,width=2)
        for u in (608,609,608+measure['rail_gap_at_z400']['30']):
            a,b=p(u,400)
            q.ellipse((a-8,b-8,a+8,b+8),fill=ink)
    im.paste(sub.resize((w,h),Image.Resampling.LANCZOS),(x,y))
start('Right rear wheel    /    Why the 1 mm gap disappears',1450)
text(60,211,'01   Axle section at X 1940',37,ink,True)
text(1110,211,'02   Rail wall at Z 400',37,ink,True)
detail(60,280,982,720,644,321,2.17)
detail(1110,280,920,394,609,400,60)
text(86,313,'Inner rail',26,ink,True)
text(873,320,'165 R15',27,rust,True)
text(88,941,'Inboard',26,muted)
text(871,941,'Outboard',26,muted)
text(1140,310,'Rail',26,ink,True)
text(1800,311,'Sidewall',26,muted,True)
text(1110,715,'Camber',28,muted,True)
text(1430,715,'Signed gap',28,muted,True)
text(1740,715,'At probe',28,muted,True)
for i,(m,value) in enumerate(measure['rail_gap_at_z400'].items()):
    y=774+i*59
    col=teal if value>0 else rust
    text(1110,y,'0°' if m=='0' else '−'+m+'′',32,col,True)
    text(1430,y,f'{value:+.2f} mm',32,col,True)
    text(1740,y,'Clear' if value>0 else 'Interference',30,col,True)
for x,col,t in [(60,teal,'Upright tire'),(405,rust,'Tire at −30′'),(761,ink,'Rear rail')]:
    d.line((x,1059,x+60,1059),fill=col,width=6)
    text(x+76,1046,t,28,col,True)
d.line((60,1120,2040,1120),fill='#b4c6cc',width=2)
text(60,1160,'The rim clears. The tire also intersects the outer console pad, tower and both side closures.',35,ink,True)
text(60,1237,'Hub fixed at Y 691.5, Z 150. Toe and tire deflection are zero. The numbers describe a single lateral probe.',31,muted)
text(60,1302,'The complete solid check covers both sides at 0° and −30′. Vehicle fit and suspension travel remain unverified.',31,muted)
im.save(here/'wheel-section.png')
start('Rear spring and upper damper mount    /    PET 502-00',1860)
picture('GAstrut',62,202,490,1340)
picture('GAstack',594,200,600,1340)
picture('GAhat',1230,210,779,668)
picture('GAcup',1230,925,779,528)
text(63,1570,'01   Ground spring',34,teal,True)
text(612,1570,'02   Upper mount',34,teal,True)
text(1235,1570,'03   Top hardware and lower seat',34,teal,True)
d.line((60,1650,2040,1650),fill='#b4c6cc',width=2)
text(60,1692,'471 free length    /    95 mean diameter    /    9.6 wire    /    11.5 turns, 10 active',35,ink,True)
text(60,1770,'Image reference CAD. One unloaded corner. The spring seat profiles, mount dimensions and fit need a survey.',31,muted)
im.save(here/'strut.png')
