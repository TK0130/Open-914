from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2280,1610
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/check-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)
def layout(title,number,small):
 global o,d
 o=Image.new('RGB',(W,H),'#f6f7f5');d=ImageDraw.Draw(o)
 caption(68,44,'OPEN / 914     +     1974 US     /     BODY AND FITTINGS')
 text(63,93,title,'segoeuib',70)
 text(2210,58,'DESIGN REVIEW    /    '+number,'consolab',31,ink,'rt')
 text(2210,119,small,'segoeui',26,gray,'rt')
 rule(68,202,2212,202)
def save(name):
 rule(68,1514,2212,1514)
 text(67,1543,'Unmeasured study    /    Verify dimensions and attachment points on an original car before repair.','segoeui',27,orange)
 text(2210,1544,'OPEN 914     •     R15 FOLLOW-UP','consolab',24,teal,'rt')
 o.save('cad/review/chassis/'+name+'.png')
 o.thumbnail((1240,1030));o.save('build/'+('chassis-mini' if name=='review' else name+'-mini')+'.png')
layout('Body assembly','01','294 existing CAD entries    /    3 additional hardware details')
caption(68,238,'01    EXPLODED ASSEMBLY     /     297 SOLIDS')
pic('Parts',46,301,1390,825)
rule(1477,235,1477,1126)
caption(1518,238,'02    CLOSED POSITION')
pic('Vehicle',1509,293,710,382)
rule(1518,704,2210,704)
caption(1518,741,'03    CHASSIS AND UPPER STRUCTURE')
pic('Body',1509,800,710,318)
rule(68,1151,2212,1151)
for i,(s,n) in enumerate([('04    FRONT LID','Hood'),('05    DOOR PRESSING','DoorR'),('06    TARGA STRUCTURE','Targa'),('07    REAR LAMP','TailLampR')]):
 x=68+i*546
 if i:rule(x-25,1183,x-25,1481)
 caption(x,1185,s)
 pic(n,x,1230,486,250)
save('review')
layout('Selected components','02','FreeCAD geometry    /    Individual and exploded views')
for i,(s,n) in enumerate([('FRONT WHEELHOUSE','ArchR'),('BATTERY TRAY AND SUPPORT','Battery'),('TRAILING ARM CONSOLE','ConsoleR'),
        ('JACK RECEIVER','Jack'),('SEAT HINGE','Hinge'),('REAR PIVOT','Pivot'),
        ('HEADLAMP','PodR'),('MIRROR','MirrorR'),('WINDOW REGULATOR','RegulatorR')]):
 x=68+(i%3)*733;y=246+(i//3)*424
 if i%3:rule(x-42,y-1,x-42,y+372)
 if i%3==0 and i:rule(68,y-29,2210,y-29)
 caption(x,y,'%02d    '%(i+1)+s)
 pic(n,x,y+50,662,312)
save('details')
layout('Chassis and fittings','03','91 solids below the upper body    /    Selected exploded views')
caption(68,238,'01    LOWER CHASSIS')
pic('Frame',52,280,1440,724)
rule(1510,235,1510,988)
caption(1550,238,'02    ENGINE BAY AND REAR TRUNK')
pic('Bay',1538,293,665,330)
rule(1550,651,2210,651)
caption(1550,682,'03    FRONT COMPARTMENT')
pic('Front',1540,723,666,278)
rule(68,1028,2212,1028)
for i,(s,n) in enumerate([('04    COWL AND PLENUM','Cowl'),('05    REAR WHEELHOUSE','WheelhouseR'),('06    ENGINE LID','Hatch'),('07    RAIN TRAY','Rain')]):
 x=68+i*546
 if i:rule(x-25,1063,x-25,1478)
 caption(x,1065,s)
 pic(n,x,1124,486,355)
save('structure')
