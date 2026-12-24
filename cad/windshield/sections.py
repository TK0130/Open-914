from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2160,1776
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
from PIL import ImageChops
from math import dist
cuts=json.loads(Path('build/scuttle-sections.json').read_text())
red='#bc4234';seal='#cf731b';steel='#72838c';blue='#609baa'
caption(64,45,'OPEN 914   /   1974 US    914-4                                  U01   U02   U04   G02')
text(61,101,'Cowl and windshield seat','segoeuib',58)
text(2094,130,'Photo study    /    Fit unverified','segoeui',31,gray,'rt')
rule(64,193,2096,193)
pic('Cowl',56,221,1285,622)
pic('Intake',1390,247,690,534)
caption(67,844,'01   CROWNED COWL AND HOOD GUTTER')
caption(1390,844,'02   WIPER DISHES AND AIR INTAKE')
rule(64,918,2096,918)
def panel(x,prior):
    img=Image.new('RGB',(994,552),'#edf1ef')
    def xy(pt):return (round(172+pt[0]*6.6),round(514-(pt[1]-613)*6.6))
    def draw_part(key,c):
        segments=cuts[key].copy()
        mask=Image.new('1',img.size)
        while segments:
            pts=segments.pop().copy()
            while segments and dist(pts[0],pts[-1])>.002:
                def gap(s):return min(dist(s[0],pts[-1]),dist(s[-1],pts[-1]))
                p=min(segments,key=gap)
                if gap(p)>.002:
                    pts.reverse();p=min(segments,key=gap)
                    if gap(p)>.002:break
                segments.remove(p)
                pts+=p if dist(p[0],pts[-1])<.002 else p[::-1]
            loop=Image.new('1',img.size)
            ImageDraw.Draw(loop).polygon([xy(q) for q in pts],fill=1)
            mask=ImageChops.logical_xor(mask,loop)
        img.paste(c,(0,0,*img.size),mask)
    draw_part('oldU03' if prior else 'U03',steel if prior else red)
    draw_part('oldU01' if prior else 'U01',red)
    draw_part('oldU04' if prior else 'U04',teal)
    draw_part('G04',ink)
    draw_part('G01',blue)
    if not prior:draw_part('G02',seal)
    pen=ImageDraw.Draw(img)
    start=xy((45.39,680.08))
    end=xy((66.14,649.27) if prior else (48.86,674.93))
    mark=ink if prior else seal
    if prior:pen.line([start,end],fill=mark,width=4)
    for pt in [start,end]:
        a,b=pt;pen.ellipse((a-5,b-5,a+5,b+5),fill=mark)
    x0,y0=((start[0]+end[0])//2,(start[1]+end[1])//2)
    pen.line([(x0,y0),(x0+97,y0+64),(x0+180,y0+64)],fill=mark,width=3)
    o.paste(img,(x,1061))
    text(x+x0+192,1061+y0+41,'37.1 mm' if prior else '6.2 mm','segoeuib',35,mark)
caption(64,980,'03   PREVIOUS CENTRE SECTION    /    FLAT LEDGE')
caption(1102,980,'04   REVISED CENTRE SECTION    /    FORMED LEDGE')
panel(64,True);panel(1102,False)
for x,label,col in [(64,'Cowl',red),(292,'Frame',steel),(548,'Glass seat',teal),(870,'Butyl',seal),(1090,'Glass',blue),(1317,'Trim',ink)]:
    d.rectangle((x,1652,x+28,1680),fill=col);text(x+43,1651,label,'segoeui',29)
text(2095,1651,'Both cuts at the same scale','segoeui',29,gray,'rt')
text(64,1710,'Distances run from steel to glass along the frame normal. The installed seal depth is an estimate.','segoeui',30,gray)
o.save(folder/'cowl.png')
