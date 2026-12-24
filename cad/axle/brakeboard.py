from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2160,1640
o=Image.new('RGB',(W,H),'#f6f7f5'); d=ImageDraw.Draw(o)
ink='#122f41';teal='#036868';gray='#496070';orange='#9a481c';line='#c8d3d4'
def text(x,y,s,f,size,color=ink,align='lt'):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 d.text((x,y),s,font=font,fill=color,anchor=align)
def caption(x,y,s):text(x,y,s,'consolab',25,teal)
def rule(x,y,x1,y1):d.line((x,y,x1,y1),fill=line,width=2)
def pic(n,x,y,w,h):
 im=Image.open('build/axleview-%s.png'%n).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((w,h),Image.Resampling.LANCZOS);o.paste(im,(int(x+(w-im.width)*.5),int(y+(h-im.height)*.5)),im)
folder=Path(__file__).resolve().parent
caption(64,45,'OPEN 914   /   1974 US    914-4')
text(61,96,'Front brakes and wishbone bushings','segoeuib',57)
text(2094,113,'Fit unverified','segoeui',32,gray,'rt')
rule(64,185,2096,185)
caption(64,226,'01   HUB, DISC AND FIXED CALIPER')
caption(887,226,'02   CALIPER')
caption(1425,226,'03   SPLASH PLATE')
pic('Disc',54,312,779,647)
pic('Caliper',884,321,455,606)
pic('Guard',1428,326,654,603)
rule(64,998,2096,998)
caption(64,1042,'04   OPPOSED PISTONS AND PADS')
caption(1232,1042,'05   FRONT AND REAR PIVOT BUSHINGS')
pic('Spread',57,1110,1114,467)
pic('Pivots',1230,1100,869,475)
o.save(folder/'brakes.png',optimize=True)
