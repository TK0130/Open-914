from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
W,H=2160,1990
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
text(61,96,'Front axle and steering','segoeuib',59)
text(2094,113,'Photo study    /    Fit unverified','segoeui',33,gray,'rt')
rule(64,185,2096,185)
caption(64,222,'01   FRONT SUSPENSION AND DISCS')
caption(1480,222,'02   STEERING WHEEL')
pic('Frame',70,287,1310,644)
pic('Wheel',1480,300,590,600)
rule(64,970,2096,970)
caption(64,1009,'03   COLUMN AND FLEXIBLE COUPLING')
caption(918,1009,'04   UNIVERSAL JOINT')
caption(1640,1009,'05   STUB AXLE')
pic('Post',64,1070,778,450)
pic('Cross',907,1070,635,450)
pic('Stub',1610,1070,460,450)
rule(64,1555,2096,1555)
caption(64,1594,'06   STEERING RACK AND TIE RODS')
caption(1480,1594,'07   WISHBONE AND TORSION BAR')
pic('Rack',64,1662,1320,274)
pic('Arm',1475,1655,612,300)
o.save(folder/'review.png',optimize=True)
