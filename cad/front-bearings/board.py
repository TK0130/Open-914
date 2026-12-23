from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2310,1780
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/axle-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)

import json
here=Path(__file__).resolve().parent
data=json.loads((here/'profiles.json').read_text())
text(72,48,'OPEN 914    /    1974 US     ·     FRONT AXLE                                      PET 402-00','consolab',27,teal)
text(68,101,'Front wheel bearings and grease seal','segoeuib',66)
text(73,197,'914-4    /    Individual CAD studies    /    Dimensions in mm','segoeui',30,gray)
rule(75,262,2235,262)
def section(k,cx,cy,scale,rc):
    def mapzr(z,r):return (round(cx+(z-(6.6 if k in ['Inner','Outer'] else 4.25))*scale),round(cy-(r-rc)*scale))
    colors={'Cup':'#8daab8','Cone':'#8daab8','Cage':'#bc935d','Roller01':'#e1e9ef','Case':'#92b0be','SpringEnvelope':'#c4d7e0','Body':'#465b69'}
    paths=data[k]['section']
    for part,faces in paths.items():
        for face in faces:
            for i,wire in enumerate(face):
                pts=[mapzr(*p) for p in wire]
                d.polygon(pts,fill=colors[part] if i==0 else '#f6f7f5',outline=ink,width=3)
    for part,z,r,error in data[k]['drawing_samples_z_r_error_mm']:
        u,v=mapzr(z,r)
        d.ellipse((u-5,v-5,u+5,v+5),fill='#006e68',outline='white',width=1)
for j,(k,part,ref,detail,sub,r0) in enumerate([
 ('Inner','01    INNER BEARING','311 405 625 D','L45449 / L45410    ·    21 rollers','Bore 28.999    /    OD 50.292    /    T 14.224',19.8),
 ('Outer','02    OUTER BEARING','311 405 645','LM11749 / LM11710    ·    14 rollers','Bore 17.463    /    OD 39.878    /    T 13.843',14.35),
 ('Seal40','03    GREASE SEAL','311 405 641 B','40 mm contact study shown','Land 52    /    Flange 58    /    Width 8.5',24.5)]):
    y=282+j*438
    caption(76,y+38,part)
    text(74,y+99,ref,'segoeuib',44)
    text(75,y+186,detail,'segoeui',31,ink)
    text(76,y+242,sub,'segoeui',26,gray)
    if j==2:
        text(75,y+302,'38 mm alternative also modeled','segoeuib',26,orange)
    else:
        text(76,y+302,'Cup width 10.668    /    Cone width '+('14.732' if j==0 else '14.605'),'segoeui',26,gray)
    pic(k+'_cut',719,y+1,740,397)
    section(k,1870,y+196,31 if j<2 else 35,r0)
    rule(75,y+418,2235,y+418)
text(72,1629,'Dots mark sampled locations from the supplier drawings. T is the bearing reference width. The gold color identifies the cage.','segoeui',28,gray)
text(72,1693,'Review only    /    Check the seal diameter on the spindle. The cage windows and seal internals remain estimates.','segoeuib',28,orange)
o.save(here/'review.png')
o=Image.new('RGB',(W,1130),'#f6f7f5');d=ImageDraw.Draw(o)
caption(75,61,'OPEN 914     /     1974 US     ·     914-4                                     PET 402-00')
text(70,117,'Tapered bearing construction','segoeuib',65)
rule(75,236,2235,236)
for j,(n,label) in enumerate([('Inner','01    INNER    /    21 ROLLERS'),('Outer','02    OUTER    /    14 ROLLERS')]):
    x=75+j*1110
    caption(x,291,label)
    pic(n+'_exploded',x,358,1030,594)
rule(75,992,2235,992)
text(75,1037,'Left to right in each view     /     Cup     ·     Cage and tapered rollers     ·     Cone with guide ribs','segoeui',32,gray)
o.save(here/'exploded.png')
