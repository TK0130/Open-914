"""Section cuts from the saved right-hand solids. No perspective projection."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
here=Path(__file__).resolve().parent
work=here.parents[1]/'build/ga'
wires=json.loads((work/'sway-sections.json').read_text())
report=json.loads((here/'sway-check.json').read_text())['R']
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
blue='#689ab1'
gold='#e4ae62'
sage='#8dc8bb'
steel='#bdcad0'
d.rectangle((0,0,2200,146),fill=ink)
text(54,24,'OPEN 914     /     1974 US     /     PET 502-00     /     RIGHT SIDE     /     mm',26,'#96dad5',True)
text(52,69,'Rear stabilizer    /    Joint and bracket sections',50,'white',True)
text(54,185,'01    Drop link and opposed studs',34,ink,True)
text(873,185,'02    Early mounting assembly',34,ink,True)
joint=[('Bar',blue,0),('Link',gold,0),('Top',sage,0),('Foot',sage,0),('Pin',steel,0)]
plot((54,250,760,1050),lambda y,z:(332+(y-423)*8,156-z*8),joint)
for y in (406,1126):
    for x in range(88,759,34):d.line((x,y,x+15,y),gray,2)
d.line((116,406,116,1126),gray,2)
for y in (406,1126):
    d.line((104,y+11,128,y-11),gray,3)
d.rectangle((68,730,169,796),fill='white')
text(116,747,'90',37,ink,True,'mt')
text(549,304,'Bar end',27,ink,True)
text(549,349,'Ø19 ball',25,gray)
text(474,704,'Eye centers',26,ink,True)
text(474,751,'Estimated from',25,gray)
text(474,788,'link photos',25,gray)
text(585,1225,'Lower shock pin',25,ink,True)
support=[('Support'+k,c,0) for k,c in [('Block','#485866'),('Bar',blue),('Base',steel),('Bow',gold),
         ('Patch',sage),('Lock1',rust),('Lock2',rust),('Bolt1','#c8a880'),('Bolt2','#c8a880')]]
plot((870,250,1276,636),lambda x,z:(482+x*9.85,444-z*9.85),support)
text(910,299,'1 mm floor allowance',25,teal,True)
text(910,341,'No floor skin in this fixture',24,gray)
text(1627,744,'Ø16 bar',27,ink,True)
text(1627,788,'Split rubber support',25,gray)
text(1627,830,'54 bolt pitch, estimated',25,gray)
text(873,935,'03    Upper socket and captured lips',34,ink,True)
plot((870,1000,636,300),lambda y,z:(345+(y-423)*21,340-z*21),joint)
for j,(name,color) in enumerate([('Steel drop link',gold),('Polymer socket',sage),('Ball end',blue)]):
    y=1009+j*53
    d.rectangle((1553,y,1593,y+25),color)
    text(1616,y-1,name,26,ink)
text(1552,1192,'%.2f mm nominal radial gap'%report['gaps_mm']['Bar Top'],29,teal,True)
text(1552,1248,'Snap fit and wear remain untested.',25,gray)
text(54,1368,'IMAGE REFERENCE CAD     /     Sections from saved solids. Check dimensions on original parts before use. No installed geometry.',27,rust,True)
im.save(here/'sway.png')
