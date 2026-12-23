from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2160,1614
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/glass-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)
folder=Path(__file__).resolve().parent
import json
profile=json.loads((folder/'profile.json').read_text())
caption(64,43,'OPEN 914   /   1974 US    914-4                                      G01    /    914 541 101 10')
text(61,97,'Windshield curvature','segoeuib',60)
text(2090,124,'Photo study    /    Fit unverified','segoeui',32,gray,'rt')
rule(64,194,2096,194)
for i,(name,title) in enumerate([('Before','01   PREVIOUS    /    CYLINDRICAL'),('After','02   REVISED    /    COMPOUND CURVE')]):
    x=64+i*1040
    caption(x,237,title)
    pic(name,x,300,992,539)
text(64,873,'Same view and lighting. The reflection bends as the glass wraps toward each pillar.','segoeui',35,gray)
rule(64,958,2096,958)
caption(64,1008,'03   LOWER EDGE    /    VIEW FROM ABOVE')
caption(1188,1008,'04   INSTALLED    /    COWL TO ROOF')
pic('Installed',1158,1060,912,472)
text(64,1076,'Sweep back from the centre at 600 mm either side','segoeui',33)
def curve(tag,color,lab,x):
    p=profile[tag]
    a=[row[2] for row in p['lower_edge_at_25mm'][:25]]
    d.line([(555+19*i,1386-(a[abs(i)]-a[0])*3.1) for i in range(-24,25)],fill=color,width=8,joint='curve')
    d.line((x,1459,x+59,1459),fill=color,width=8)
    text(x+82,1442,lab+'  '+format(p['lower_sweep_to_600_mm'],'.1f')+' mm','segoeuib',31,color)
for x in (99,555,1011):rule(x,1160,x,1405)
rule(78,1386,1030,1386)
curve('before',orange,'Previous',93)
curve('after',teal,'Revised',596)
text(64,1541,'Each curve starts at its own centre. Depth shown at 4.1× scale.','segoeui',28,gray)
text(1188,1541,'Opaque shading for inspection. Glass is clear in the car view.','segoeui',28,gray)
o.save(folder/'review.png')
