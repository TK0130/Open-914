from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2360,1760
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/check-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)
caption(72,52,'OPEN / 914     +     1974 US     /     CHASSIS REVIEW')
text(66,100,'Underbody comparison','segoeuib',73)
text(2284,66,'58 SHARED CAD KEYS','consolab',32,ink,'rt')
text(2284,125,'Same viewing angle    /    Each view fits its frame','segoeui',26,gray,'rt')
rule(70,212,2290,212)
for x,n,tag in [(70,'Earlier','01    EARLIER LAYOUT'),(1210,'Underbody','02    CURRENT REVIEW')]:
 caption(x,253,tag)
 pic(n,x,313,1070,558)
rule(1170,239,1170,867)
rule(70,918,2290,918)
caption(70,963,'03    CURRENT REVIEW     /     FROM BELOW')
pic('Reverse',70,1045,1260,575)
rule(1378,958,1378,1609)
caption(1420,963,'04    REAR LONGITUDINAL AND MOUNTS')
pic('RailR',1420,1015,860,249)
rule(1420,1282,2290,1282)
for x,n,tag in [(1420,'Ear','05    INNER PIVOT'),(1870,'Pad','06    OUTER PAD')]:
 caption(x,1312,tag);pic(n,x,1365,398,245)
rule(70,1650,2290,1650)
text(70,1689,'The current assembly adds one provisional nut. The mounting positions and floor support layers still need measurement.','segoeui',27,orange)
o.save('cad/review/chassis/comparison.png');o.thumbnail((1160,940));o.save('build/compare-mini.png')
