"""Section cuts from saved hardware and the arm sleeve. No perspective projection."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/ga'
wires=json.loads((work/'hardware-sections.json').read_text())
report=json.loads((here/'hardware-check.json').read_text())['R']
ink,teal,gray,rust='#102c3f','#006d6d','#466474','#a74625'
paper='#f4f7f6'
im=Image.new('RGB',(2200,1440),paper)
d=ImageDraw.Draw(im)
def text(x,y,s,size=29,color=ink,b=False,anchor='lt'):
    try:f=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',size)
    except OSError:f=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
    d.text((x,y),s,font=f,fill=color,anchor=anchor)
def plot(clip,transform,items):
    x,y,w,h=clip
    tile=Image.new('RGB',(w,h),'white')
    g=ImageDraw.Draw(tile)
    for key,col,thick in items:
        for path in wires[key]:
            pts=[transform(*p) for p in path]
            if thick:g.line(pts,col,thick,joint='curve')
            else:g.polygon(pts,fill=col,outline=ink,width=2)
    im.paste(tile,(x,y))
blue='#7899ae'
ochre='#ddb26d'
sage='#95c8bd'
d.rectangle((0,0,2200,146),fill=ink)
text(54,25,'OPEN 914     /     1974 US     /     PET 502-00 + 501-00     /     mm',26,'#96dad5',True)
text(52,70,'Lower shock pin and trailing arm fasteners',50,'white',True)
text(54,182,'01    Lower shock pin through the arm sleeve',34,ink,True)
for x,col,title in [(1180,blue,'Pin'),(1340,ochre,'Nut'),(1490,sage,'Washer'),(1720,'#c6d0d4','Existing sleeve')]:
    d.rectangle((x,186,x+44,208),col)
    text(x+61,183,title,27,ink)
plot((54,245,2092,595),lambda z,y:(85+z*12.45,297-y*12.45),
     [('sleeve','#c6d0d4',0),('nut',ochre,0),('flat',sage,0),('pin',blue,0)])
for i in range(74,2128,36):d.line((i,542,i+17,542),ink,2)
def dim(x1,x2,y,caption):
    for x in (x1,x2):
        d.line((x,y-16,x,y+16),ink,2)
    d.line((x1,y,x2,y),ink,2)
    text((x1+x2)/2,y-14,caption,25,ink,True,'mb')
dim(139,139+124*12.45,902,'124   /   tip to flange face, photo estimate')
dim(139+37*12.45,139+121*12.45,387,'84   /   existing sleeve')
text(1864,854,'Ø19 ball',26,ink,True)
text(1864,891,'estimated',24,gray)
text(64,954,'Ø19.3 bore  ·  Ø18 journal  ·  0.65 radial gap in this fixture. The shock eye and split ring are omitted from this section.',29,teal,True)
text(54,1033,'02    M18 × 1.5 thread section',32,ink,True)
text(1130,1033,'03    M14 × 1.5 locking nut and A15 washer',32,ink,True)
plot((54,1090,1020,252),lambda z,y:(570+(z-11)*75,165-(y-8.5)*75),[('pin',blue,0),('nut',ochre,0)])
plot((1130,1090,1016,252),lambda z,y:(234+z*8.4,124-y*8.4),
     [('a15',sage,0),('insert','#397dae',0),('body',ochre,0)])
text(1590,1136,'Insert by analogy',25,ink,True)
text(1590,1195,'14 high  ·  22 across flats',24,gray)
text(1590,1240,'Check against original nut',24,gray)
text(54,1376,'IMAGE REFERENCE CAD     /     Static sections for comparison only. No thread fit, load rating or installed length verified.',27,rust,True)
im.save(here/'hardware.png')
