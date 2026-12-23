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
 im=Image.open('build/outer-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)

here=Path(__file__).resolve().parent
caption(75,55,'OPEN 914    /    1974 US                                           BODY SURFACES     01')
text(74,103,'Exterior panel study','segoeuib',67)
text(2200,114,'16 SOLIDS    /    PHOTO RECONSTRUCTION','consolab',28,teal,'rt')
text(2200,162,'Original panel tolerances remain unverified','segoeui',27,gray,'rt')
rule(75,216,2205,216)
pic('Front',65,252,1350,715)
pic('Rear',1450,245,766,358)
pic('Plan',1464,655,736,330)
caption(80,1000,'01   /   FRONT THREE-QUARTER')
caption(1460,1000,'02   /   REAR AND PLAN')
rule(75,1060,2205,1060)
pic('Side',68,1088,2144,396)
caption(80,1513,'03   /   SIDE ELEVATION')
text(2200,1511,'The roof, glazing, bumpers, lamps and chassis are hidden for surface review.','segoeui',27,gray,'rt')
o.save(here/'review.png')

