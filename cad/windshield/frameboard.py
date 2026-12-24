"""Compare the same corner and draw a section of the exported assembly."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
here=Path(__file__).resolve().parent
build=here.parents[1]/'build'
paper='#f6f7f5'
img=Image.new('RGB',(2160,1810),paper)
pen=ImageDraw.Draw(img)
ink='#122f41'
teal='#036868'
gray='#496070'
def label(x,y,s,sz=29,font='segoeui',color=ink,align='lt'):
    f=ImageFont.truetype('C:/Windows/Fonts/'+font+'.ttf',sz)
    pen.text((x,y),s,font=f,fill=color,anchor=align)
def tag(x,y,s):label(x,y,s,26,'consolab',teal)
def line(y):pen.line((64,y,2096,y),fill='#c3cfcf',width=2)
def pic(name,x,y,w,h,trim=False):
    a=Image.open(build/('glass-'+name+'.png')).convert('RGBA')
    if trim:a=a.crop(a.getbbox())
    a.thumbnail((w,h),Image.Resampling.LANCZOS)
    img.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2),a)

tag(64,47,'OPEN 914    /    1974 US    914-4                                   BODY    /    811-00')
label(61,95,'Windshield surround',59,'segoeuib')
label(2096,121,'Image reference CAD    /    Fit unverified',32,'segoeui',gray,'rt')
line(190)
for i,(name,title) in enumerate([('PostOld','01   PREVIOUS CORNER'),('PostNew','02   REVISED CORNER')]):
    x=64+i*1040
    tag(x,226,title)
    pic(name,x,284,992,660)
label(64,978,'The rubber now turns around the painted header. The bright moulding follows the inner edge of the frame.',33,'segoeui',gray)
line(1060)
tag(64,1105,'03   FRAME AND GLAZING')
tag(1104,1105,'04   RIGHT POST SECTION    /    U = 390 mm')
pic('Surround',64,1175,986,490,True)
cuts=json.loads((build/'surround-section.json').read_text())
palette={'U03':'#bb3c2d','U04':'#bb3c2d','G01':'#3d94b2','G02':'#202b32','G03R':'#757d81','PostRailR':'#bb6c18','G45R':'#202b32'}
panel=Image.new('RGB',(1984,928),'#ebefee')
p=ImageDraw.Draw(panel)
def xy(pt):
    y,z=pt
    return round(15.5*(y-601)),round(15.5*(15-z))
for key,paths in cuts.items():
    for path in paths:
        p.line([xy(pt) for pt in path],fill=palette[key],width=6,joint='curve')
p.line((60,826,370,826),fill=ink,width=5)
for x in [60,370]:p.line((x,813,x,839),fill=ink,width=5)
img.paste(panel.resize((992,464),Image.Resampling.LANCZOS),(1104,1178))
label(1308,1573,'20 mm',26,'segoeui',gray)
for x,k,s in [(1104,'U03','Frame'),(1274,'G01','Glass'),(1430,'G03R','Reveal'),(1607,'PostRailR','Rail'),(1741,'G45R','Rubber and butyl')]:
    pen.rectangle((x,1664,x+22,1686),fill=palette[k])
    label(x+34,1662,s,27)
line(1726)
label(64,1751,'Section cut from the CAD model. Opening references and estimated section dimensions are documented separately.',28,'segoeui',gray)
img.save(here/'surround.png')
